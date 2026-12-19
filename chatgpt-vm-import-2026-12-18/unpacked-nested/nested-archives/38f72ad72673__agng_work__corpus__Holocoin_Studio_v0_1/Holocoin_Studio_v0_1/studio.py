#!/usr/bin/env python3
"""Studio-only launcher. Python 3.10+ standard library; no downloads.
Loopback HTTP + in-memory launch capability + strict Origin for mutations.
"""
from __future__ import annotations
import argparse
import hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import platform
import secrets
import subprocess
import sys
import threading
from urllib.parse import urlsplit
import webbrowser
from ledger import Ledger, LedgerError, MAX_EXPORT, strict_loads, validate_snapshot, exact

ROOT = Path(__file__).resolve().parent
ASSETS = {'/': ('index.html', 'text/html; charset=utf-8'), '/app.js': ('app.js','text/javascript; charset=utf-8'),
          '/style.css': ('style.css','text/css; charset=utf-8')}


def verify_studio():
    if platform.system() != 'Darwin':
        raise RuntimeError('Launch blocked: this command is restricted to the Mac Studio, not this host.')
    p = subprocess.run(['/usr/sbin/system_profiler', 'SPHardwareDataType', '-json'], capture_output=True, text=True, timeout=20, check=True)
    rows = json.loads(p.stdout).get('SPHardwareDataType', [])
    name = rows[0].get('machine_name', '') if rows else ''
    if name != 'Mac Studio':
        raise RuntimeError('Launch blocked: macOS did not identify this computer as Mac Studio. No Mini fallback.')
    # Do not return serial numbers, UUIDs, or the complete hardware report.
    return {'model': name, 'system': 'macOS'}


class AppServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False


def create_server(ledger, port=0):
    token = secrets.token_urlsafe(32)
    server = AppServer(('127.0.0.1', port), Handler)
    server.ledger, server.token = ledger, token
    server.origin = f'http://127.0.0.1:{server.server_address[1]}'
    server.host_header = f'127.0.0.1:{server.server_address[1]}'
    return server


class Handler(BaseHTTPRequestHandler):
    server_version = 'HolocoinLocal/0.1'
    def setup(self):
        super().setup()
        self.connection.settimeout(8)
    def log_message(self, *args):
        pass  # no request-body, capability, or private-note logging
    def send(self, status, body, mime='application/json; charset=utf-8'):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=True).encode()
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('Content-Security-Policy', "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass
    def checks(self, mutation=False, api=False):
        if self.client_address[0] != '127.0.0.1' or self.headers.get('Host') != self.server.host_header:
            self.send(403, {'error': 'Unrecognized host.'}); return False
        origin = self.headers.get('Origin')
        if (origin is not None and origin != self.server.origin) or (mutation and origin != self.server.origin):
            self.send(403, {'error': 'Origin rejected.'}); return False
        if self.headers.get('Sec-Fetch-Site') == 'cross-site':
            self.send(403, {'error': 'Cross-site request rejected.'}); return False
        if api:
            supplied = self.headers.get('Authorization', '')
            if not hmac.compare_digest(supplied, 'Bearer ' + self.server.token):
                self.send(401, {'error': 'Reopen from the Studio launcher to authorize this session.'}); return False
        return True
    def do_OPTIONS(self):
        self.send(403, {'error': 'Cross-origin access is disabled.'})
    def do_GET(self):
        path = urlsplit(self.path).path
        if not self.checks(api=path.startswith('/api/')):
            return
        try:
            if path in ASSETS:
                name, mime = ASSETS[path]
                self.send(200, (ROOT/'web'/name).read_bytes(), mime)
            elif path == '/api/state':
                self.send(200, self.server.ledger.state())
            elif path == '/api/export':
                self.send(200, self.server.ledger.export())
            elif path == '/api/checkpoint':
                self.send(200, self.server.ledger.checkpoint())
            else:
                self.send(404, {'error': 'Not found.'})
        except LedgerError as exc:
            self.send(409, {'error': str(exc), 'writes_blocked_until_corrected': True})
        except Exception:
            self.send(500, {'error': 'Local read failed. No source archive was accessed.'})
    def do_POST(self):
        if not self.checks(mutation=True, api=True):
            return
        if self.headers.get('Transfer-Encoding') or len(self.headers.get_all('Content-Length', [])) != 1:
            self.send(400, {'error': 'A single Content-Length is required.'}); return
        if self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
            self.send(415, {'error': 'JSON required.'}); return
        try:
            n = int(self.headers.get('Content-Length', '-1'))
            if not 0 < n <= MAX_EXPORT + 4096:
                self.send(413, {'error': 'Request too large or empty.'}); return
            raw = self.rfile.read(n)
            if len(raw) != n:
                self.send(400, {'error': 'Incomplete request.'}); return
            data = strict_loads(raw)
            path = urlsplit(self.path).path
            if path == '/api/initialize':
                exact(data, ['confirm'])
                if data['confirm'] != 'DEMO ONLY':
                    raise LedgerError('Initialization requires the demo-only confirmation.')
                self.send(201, {'block': self.server.ledger.initialize()})
            elif path == '/api/append':
                exact(data, ['operation_id', 'events'])
                self.send(200, self.server.ledger.append(data['operation_id'], data['events']))
            elif path == '/api/verify':
                exact(data, ['snapshot', 'checkpoint'])
                self.send(200, validate_snapshot(data['snapshot'], data['checkpoint']))
            elif path == '/api/shutdown':
                exact(data, ['confirm'])
                if data['confirm'] != 'STOP LOCAL NODE':
                    raise LedgerError('Stop confirmation required.')
                self.send(200, {'stopped': True})
                threading.Thread(target=self.server.shutdown, daemon=True).start()
            else:
                self.send(404, {'error': 'Not found.'})
        except (LedgerError, ValueError, TypeError, KeyError, RecursionError) as exc:
            self.send(400, {'error': str(exc) if isinstance(exc, LedgerError) else 'Malformed request.'})
        except Exception:
            self.send(500, {'error': 'Local operation failed; retry only after checking state.'})


def main():
    parser = argparse.ArgumentParser(description='Launch Holocoin locally on Mac Studio only.')
    parser.add_argument('--no-open', action='store_true', help='Do not open a browser; no session capability is printed.')
    args = parser.parse_args()
    try:
        host = verify_studio()  # enforced before directory or ledger creation
        os.umask(0o077)
        data = Path.home()/'Library'/'Application Support'/'AGNG'/'Holocoin-local-demo-v0.1'
        if any(p.is_symlink() for p in [data, *data.parents]):
            raise RuntimeError('Refusing a symlink in the local data route.')
        data.mkdir(parents=True, exist_ok=True, mode=0o700)
        os.chmod(data, 0o700)
        ledger = Ledger(data/'ledger.sqlite3')
        server = create_server(ledger)
        print('Holocoin local demo — Mac Studio verified. No currency or network consensus.')
        print('Local data:', data)
        print('Listening on loopback. Ctrl-C or Stop local node ends this process.')
        if not args.no_open:
            opened = webbrowser.open(server.origin + '/#session=' + server.token)
            if not opened:
                print('Browser launch was not acknowledged. Stop and retry from an interactive Studio session.')
        try:
            server.serve_forever(poll_interval=0.2)
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
        print('Local node stopped. Committed ledger data remains on disk.')
    except (RuntimeError, subprocess.SubprocessError, OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
