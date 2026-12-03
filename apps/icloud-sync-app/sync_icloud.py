#!/usr/bin/env python3
"""Backend delta-sync to iCloud Drive (write-forward, zero deletions, double-ledger)."""
import argparse, datetime, hashlib, json, os, subprocess, sys

HOME = os.path.expanduser("~")
ICLOUD = os.path.join(HOME, "Library/Mobile Documents/com~apple~CloudDocs")
APP_DIR = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(APP_DIR, "ledger/cosmos_chain.jsonl")

COMMON_EXCLUDES = [
    ".git", ".git/*", "node_modules", "__pycache__", ".venv", "venv",
    ".DS_Store", "*.tmp", ".env", "*.key", "*.pem", "PENDING-JOB-QUIZZES*"
]

def targets():
    t = [
        ("GbotAR0", os.path.join(HOME, "Desktop/GbotAR0"),
         os.path.join(ICLOUD, "04 Workbench/Projects and Apps/GbotAR0"), ["--max-size=25m"]),
        ("Chaucer", os.path.join(HOME, "Desktop/Chaucer"),
         os.path.join(ICLOUD, "Chaucer"), ["--max-size=25m"]),
        ("AGNG2-control-and-apps", os.path.join(HOME, "Desktop/openai-codex-execution-prompt-ag-ng-2"),
         os.path.join(ICLOUD, "AGNG2"),
         ["--max-size=10m", "--exclude=var/", "--exclude=archive/", "--exclude=dist/", "--exclude=build/",
          "--include=run.exe", "--include=docs/***", "--include=config/***", "--include=realtime/***",
          "--include=apps/***", "--exclude=*"]),
    ]
    bot_root = os.path.join(HOME, "Desktop/bot-repos")
    if os.path.isdir(bot_root):
        for name in sorted(os.listdir(bot_root)):
            src = os.path.join(bot_root, name)
            if os.path.isdir(src):
                t.append((f"bot-repo/{name}", src,
                          os.path.join(ICLOUD, "04 Workbench/Projects and Apps/bot-repos", name), ["--max-size=25m"]))
    for name in ("AGNG-Posting", "AGNG Mistral", "Mistral-AGNG2", "gbotar0-status-tracker"):
        src = os.path.join(HOME, "Desktop", name)
        if os.path.isdir(src):
            t.append((f"desktop/{name}", src,
                      os.path.join(ICLOUD, "04 Workbench/Projects and Apps/Desktop-Apps-Backup", name), ["--max-size=25m"]))
    return t

def verify_ledger():
    if not os.path.isfile(LEDGER):
        return True, 0, "0"*64
    prev = "0"*64
    count = 0
    with open(LEDGER) as f:
        for line in f:
            if not line.strip(): continue
            b = json.loads(line)
            h = b.pop("hash")
            if b.get("prev_hash") != prev:
                return False, count, prev
            calc = hashlib.sha256(json.dumps(b, sort_keys=True).encode()).hexdigest()
            if calc != h:
                return False, count, prev
            prev = h
            count += 1
    return True, count, prev

def append_double_ledger(changed_names, total_files):
    ok, count, prev = verify_ledger()
    if not ok:
        raise RuntimeError("Ledger integrity check failed before append")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    action_id = f"act-icloud-sync-{now.replace(':','').replace('-','')}"
    b0 = {
        "height": count, "chain_id": "icloud-sync-ledger-1", "timestamp": now,
        "actionId": action_id, "entry_type": "action", "actor": "icloud-sync-app",
        "action": "icloud_backend_delta_sync", "targets": changed_names,
        "files_transferred": total_files, "prev_hash": prev,
    }
    b0["hash"] = hashlib.sha256(json.dumps(b0, sort_keys=True).encode()).hexdigest()
    b1 = {
        "height": count + 1, "chain_id": "icloud-sync-ledger-1", "timestamp": now,
        "actionId": action_id, "entry_type": "summary", "actor": "icloud-sync-app",
        "summary": f"On {now[:10]}, backend delta-synced {total_files} updated files across {len(changed_names)} app target(s) ({', '.join(changed_names[:6])}) to iCloud Drive with zero deletions.",
        "prev_hash": b0["hash"],
    }
    b1["hash"] = hashlib.sha256(json.dumps(b1, sort_keys=True).encode()).hexdigest()
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "a") as f:
        f.write(json.dumps(b0, sort_keys=True) + "\n")
        f.write(json.dumps(b1, sort_keys=True) + "\n")
    return count + 1, b1["hash"]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()

    if args.verify:
        ok, count, tip = verify_ledger()
        print(f"LEDGER {'VALID' if ok else 'INVALID'} blocks={count} tip={tip[:12]}")
        sys.exit(0 if ok else 1)

    if not os.path.isdir(ICLOUD):
        print(f"iCloud Drive not mounted at {ICLOUD} (run on Mac Studio)", file=sys.stderr)
        sys.exit(2)

    dry = args.dry_run or not args.apply
    changed, total_files = [], 0
    for name, src, dst, extra in targets():
        if not os.path.isdir(src):
            continue
        if not dry:
            os.makedirs(dst, exist_ok=True)
        cmd = ["rsync", "-a", "--update", "--itemize-changes"]
        if dry:
            cmd.append("--dry-run")
        for ex in COMMON_EXCLUDES:
            cmd.append(f"--exclude={ex}")
        cmd.extend(extra)
        cmd.extend([src.rstrip("/") + "/", dst.rstrip("/") + "/"])
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        transferred = [l for l in res.stdout.splitlines() if l.startswith(">f") or l.startswith("cL")]
        if transferred:
            changed.append(name)
            total_files += len(transferred)
        print(f"{'DRY' if dry else 'SYNC'} {name}: {len(transferred)} files")
    if not dry and (total_files > 0 or not os.path.isfile(LEDGER)):
        h, tip = append_double_ledger(changed or ["initial-verify"], total_files)
        print(f"LEDGER VALID height={h} tip={tip[:12]}")

if __name__ == "__main__":
    main()
