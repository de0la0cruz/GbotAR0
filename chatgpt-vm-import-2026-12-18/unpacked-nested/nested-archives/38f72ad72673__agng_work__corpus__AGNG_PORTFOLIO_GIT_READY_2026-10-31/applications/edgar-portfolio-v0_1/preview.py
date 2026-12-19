#!/usr/bin/env python3
"""Serve only the packaged site preview on this computer's loopback interface."""
from __future__ import annotations
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import urllib.parse
import webbrowser

ROOT = Path(__file__).resolve().parent / 'preview'

class PreviewHandler(SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(403, 'Directory listing disabled')
        return None

    def do_GET(self):
        target = Path(self.translate_path(self.path)).resolve()
        if not target.is_relative_to(ROOT.resolve()):
            self.send_error(403, 'Outside preview root')
            return
        super().do_GET()

    def do_HEAD(self):
        target = Path(self.translate_path(self.path)).resolve()
        if not target.is_relative_to(ROOT.resolve()):
            self.send_error(403, 'Outside preview root')
            return
        super().do_HEAD()

    def end_headers(self):
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Robots-Tag', 'noindex, nofollow')
        self.send_header('Referrer-Policy', 'no-referrer')
        super().end_headers()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    if not ROOT.is_dir():
        raise SystemExit('Missing packaged preview directory.')
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(PreviewHandler, directory=str(ROOT)))
    url = f'http://127.0.0.1:{server.server_port}/index.html'
    print('EDGAR portfolio preview:', url, flush=True)
    print('Local preview only. No Shopify checkout, domain purchase, or publication. Ctrl-C stops it.', flush=True)
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
