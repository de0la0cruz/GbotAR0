#!/usr/bin/env python3
"""
ollama_merge_synthesizer.py — Multi-host 80/20 Ollama batch synthesizer for the
ChatGPT VM -> /workspace/GbotAR0/ WRITE_FORWARD integration (Dec 19, 2026).

Dispatches synthesis tasks in parallel across live Ollama hosts:
  - Box VM Ollama:      http://127.0.0.1:11434  (qwen2.5:3b, qwen2.5-coder:7b)
  - MacBook Air Ollama: http://100.85.12.105:11434 (qwen2.5:3b)
(Mac Studio 100.82.160.85 and Mac Mini 100.127.206.115 checked and logged if offline.)
"""
import json
import os
import time
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

BASE = "/workspace/GbotAR0"
OUT_DIR = os.path.join(BASE, "docs/contracts/ollama-synthesis")
os.makedirs(OUT_DIR, exist_ok=True)

HOSTS = {
    "box": "http://127.0.0.1:11434",
    "air": "http://100.85.12.105:11434",
}

def read_excerpt(rel_path, max_chars=5500):
    fp = os.path.join(BASE, rel_path)
    if not os.path.isfile(fp):
        return f"[MISSING: {rel_path}]"
    with open(fp, "r", encoding="utf-8", errors="replace") as f:
        data = f.read(max_chars)
    return f"--- FILE: {rel_path} ---\n{data}\n"

def find_first_readme(rel_dir, max_chars=1800):
    dp = os.path.join(BASE, rel_dir)
    if not os.path.isdir(dp):
        return f"[MISSING DIR: {rel_dir}]"
    for cand in ("README.md", "readme.md", "MANIFEST.md", "INDEX.md", "PACKAGE.md"):
        fp = os.path.join(dp, cand)
        if os.path.isfile(fp):
            return read_excerpt(os.path.join(rel_dir, cand), max_chars=max_chars)
    # Fallback: first .md file
    for fn in sorted(os.listdir(dp)):
        if fn.endswith(".md"):
            return read_excerpt(os.path.join(rel_dir, fn), max_chars=max_chars)
    return f"--- DIR: {rel_dir} (files: {', '.join(sorted(os.listdir(dp))[:12])}) ---\n"

def build_jobs():
    s9_12 = [
        "sectors/candidate-reference/agng-sector9-agent-peer-fabric-v1.0.0",
        "sectors/candidate-reference/agng-sector10-computer-use-custody-v1.0.0",
        "sectors/candidate-reference/agng-sector10-10-24gb-unified-memory-recalibration-v1.0.0",
        "sectors/candidate-reference/agng-sector11-dual-host-mirror-fabric-v1.0.0",
        "sectors/candidate-reference/agng-sector12-regex-astsp-sse-v1.0.0",
        "sectors/candidate-reference/agng-sector12-5-air-aen-publication-ring-v1.0.0",
    ]
    s13_16 = [
        "sectors/candidate-reference/agng-sector13-g-rag-op-v1.0.0",
        "sectors/candidate-reference/agng-sector13-g-rag-op-constitutional-v2.0.0",
        "sectors/candidate-reference/agng-sector13-rase-use-prompts-series001-v1.0.0",
        "sectors/candidate-reference/agng-sector13a-rldlomlan-generation-routing-addendum-v1.0.0",
        "sectors/candidate-reference/agng-sector13b-corpus-epistemics-resource-governance-v1.0.0",
        "sectors/candidate-reference/agng-sector14-local-tee-v1.0.0",
        "sectors/candidate-reference/agng-sector14-2-aporia-resolution-charter-v1.0.0",
        "sectors/candidate-reference/agng-sector16-exhaustive-open-edge-closure-v1.0.0",
    ]
    topo_dirs = [
        "topology/chatgpt-vm-2026-12-18/AGNG_TRIAD_PEACH_ROOT_COREADER_v1_3",
        "topology/chatgpt-vm-2026-12-18/AGNG_TRIAD_CANONICALIZATION_CURSOR_HARD_PEN_REALIGNMENT_v1",
        "topology/chatgpt-vm-2026-12-18/AGNG_RHIZOMIC_CRITICAL_PATH_SYNC_RELAY_v1_2",
        "topology/chatgpt-vm-2026-12-18/aen-critical-map-rationalization-v1.0.0",
        "topology/chatgpt-vm-2026-12-18/aen-executable-truth-addendum-v1.1.0",
        "topology/chatgpt-vm-2026-12-18/agng-inbox-symphony-v1.0.0",
    ]
    rb_dirs = [
        "runbooks/chatgpt-vm-2026-12-18/AGNG_ROOT_DESCENDANT_PEACH_INBOX_WATCHER_v1_2",
        "runbooks/chatgpt-vm-2026-12-18/CUR0_THREE_ROOT_DUAL_ENDPOINT_HANDSHAKE_CUSTODY_REPAIR_v4",
        "runbooks/chatgpt-vm-2026-12-18/FORK_A_POST_DEPLOYMENT_SOFTWARE_CUSTODY_ASSURANCE_v3",
    ]
    br_dirs = [
        "apps/claude-backend-bridge/reference/AGNG_Claude_Codex_Bridge_Package",
        "apps/claude-backend-bridge/reference/agng-c0-owner-mobile-auth-bridge-v1.1.0",
        "apps/claude-backend-bridge/reference/agng-c0-owner-mobile-executive-bridge-v2.0.0",
    ]
    codex_list = sorted(os.listdir(os.path.join(BASE, "runbooks/chatgpt-vm-2026-12-18/codex-steering-prompts")))

    return [
        {
            "id": "01-working-with-edgar-owner-corrections",
            "host": "air",
            "model": "qwen2.5:3b",
            "system": "You are a rigorous operational systems architect synthesizing Edgar de la Cruz's standing rules. Be exhaustive, crisp, structured in Markdown, and cite exact rule names from the provided source text. Never invent filenames or facts.",
            "prompt": (
                "Synthesize ALL actionable 'Working with Edgar' operational rules from these 3 source documents into structured Markdown sections:\n"
                "1) Five-Truth Owner Corrections Matrix (exact 5 truths, stage separation, single-writer custody, quarantined expired claims)\n"
                "2) ANIMA Master Tasks rules (revisions, verbatim vs adaptation, latest instruction wins, session reuse, verification before claiming done, exact status labels)\n"
                "3) Dec 13 Hölderlin call handoff rules (pasteable text, separate folders, untouched originals)\n\n"
                + read_excerpt("memory/working-with-edgar/Owner_Corrections_One_for_One_Coverage_Matrix.v1.md", 6500)
                + read_excerpt("memory/working-with-edgar/ANIMA_MASTER_TASKS.md", 5500)
                + read_excerpt("memory/working-with-edgar/Reasoning-call-transcript-2026-12-13-Holderlin-Studio-handoff.md", 3500)
            ),
        },
        {
            "id": "02-write-forward-and-synchrony",
            "host": "box",
            "model": "qwen2.5:3b",
            "system": "You are a rigorous multi-agent systems architect. Extract exact operational mechanics in structured Markdown. Do not invent facts.",
            "prompt": (
                "Synthesize the highest-leverage operational mechanics from these two foundational contracts:\n"
                "1) WRITE_FORWARD Execution Contract (the exact loop stages, L0-L5 planning hierarchy, separation of plan vs live status, claim/receipt/reconcile rules)\n"
                "2) Six-Agent Synchrony Research Decision Note (why second memory/coordination layers like Mem0/OpenSearch/Port are rejected, and what procedural mechanisms provide real leverage)\n\n"
                + read_excerpt("docs/contracts/chatgpt-vm-2026-12-18/AGNG_Canonical_MultiAgent_MultiDomain_Planning_and_WRITE_FORWARD_Execution_Contract.v1.md", 7500)
                + read_excerpt("docs/contracts/chatgpt-vm-2026-12-18/99ffd2716cfa-owner-prompts-and-receipts/AGNG_Six_Agent_Synchrony_Research_Decision_Note_v1.0.0.md", 6500)
            ),
        },
        {
            "id": "03-sectors-9-to-12-synthesis",
            "host": "air",
            "model": "qwen2.5:3b",
            "system": "You are a systems architect cataloging candidate-reference Sector packages. Produce a crisp Markdown table + per-package bullet summary. Explicitly note these are candidate/reference architectures, NOT active daemons.",
            "prompt": (
                "Summarize each Sector 9-12.5 package below (exact folder name, core purpose, key architectural mechanism, and operational status = CANDIDATE-REFERENCE ONLY):\n\n"
                + "".join(find_first_readme(d, 2000) for d in s9_12)
            ),
        },
        {
            "id": "04-sectors-13-to-16-synthesis",
            "host": "box",
            "model": "qwen2.5:3b",
            "system": "You are a systems architect cataloging candidate-reference Sector packages. Produce a crisp Markdown table + per-package bullet summary. Explicitly note these are candidate/reference architectures, NOT active daemons.",
            "prompt": (
                "Summarize each Sector 13-16 package below (exact folder name, core purpose, key architectural mechanism, and operational status = CANDIDATE-REFERENCE ONLY):\n\n"
                + "".join(find_first_readme(d, 1600) for d in s13_16)
            ),
        },
        {
            "id": "05-topologies-and-triad-synthesis",
            "host": "air",
            "model": "qwen2.5:3b",
            "system": "You are a systems architect summarizing multi-agent topology packages. Produce concise, high-leverage Markdown.",
            "prompt": (
                "Summarize the architecture and reusable relay/triad patterns across these 6 topology packages:\n\n"
                + "".join(find_first_readme(d, 2000) for d in topo_dirs)
            ),
        },
        {
            "id": "06-peach-watchers-and-runbooks",
            "host": "box",
            "model": "qwen2.5-coder:7b",
            "system": "You are a senior DevOps and multi-agent runbook architect. Produce concise, structured Markdown.",
            "prompt": (
                "Summarize the operational runbook patterns across these PEACH watcher, CUR0 handshake, FORK_A custody packages, and categorize the 24 Codex steering prompts listed below:\n\n"
                + "".join(find_first_readme(d, 2400) for d in rb_dirs)
                + "\n--- CODEX STEERING PROMPTS (24 files) ---\n"
                + "\n".join(codex_list)
            ),
        },
        {
            "id": "07-bridges-and-scripts",
            "host": "air",
            "model": "qwen2.5:3b",
            "system": "You are a security-conscious bridge architect. Summarize bridge designs, roles, and security boundaries in crisp Markdown.",
            "prompt": (
                "Summarize these 3 reference bridge packages (Claude-Architect/Codex-Executor bridge and C0 Owner Mobile Auth/Executive bridges), their purpose, and why test signing keys remain excluded:\n\n"
                + "".join(find_first_readme(d, 3000) for d in br_dirs)
            ),
        },
        {
            "id": "08-overlap-and-upgrade-audit",
            "host": "box",
            "model": "qwen2.5-coder:7b",
            "system": "You are a rigorous documentation and governance auditor. Compare existing GbotAR0 docs against incoming contracts and list exact overlaps, potential tensions, and recommended WRITE_FORWARD upgrades.",
            "prompt": (
                "Compare the existing GbotAR0 root docs (INDEX.md, README.md, SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md) against the incoming WRITE_FORWARD + Owner Corrections Matrix rules. "
                "List: (1) existing conventions we MUST preserve verbatim, (2) highest-leverage upgrades to add to SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md, (3) clean sections to add to INDEX.md and README.md.\n\n"
                + read_excerpt("INDEX.md", 3500)
                + read_excerpt("README.md", 3500)
                + read_excerpt("SOP-Agent-and-Subagent-Activity-Logs-and-Reflections.md", 4000)
            ),
        },
    ]

def call_ollama(job):
    url = f"{HOSTS[job['host']]}/api/chat"
    payload = {
        "model": job["model"],
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": 1100, "num_ctx": 16384},
        "messages": [
            {"role": "system", "content": job["system"]},
            {"role": "user", "content": job["prompt"]},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=300) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    elapsed = round(time.time() - t0, 2)
    text = data.get("message", {}).get("content", "").strip()
    out_path = os.path.join(OUT_DIR, f"{job['id']}.md")
    header = (
        f"<!-- Generated by Ollama ({job['host']} @ {HOSTS[job['host']]}, model={job['model']}, "
        f"elapsed={elapsed}s, prompt_eval_count={data.get('prompt_eval_count')}, "
        f"eval_count={data.get('eval_count')}) -->\n\n"
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(header + text + "\n")
    return {
        "id": job["id"],
        "host": job["host"],
        "endpoint": HOSTS[job["host"]],
        "model": job["model"],
        "elapsed_s": elapsed,
        "prompt_tokens": data.get("prompt_eval_count", 0),
        "completion_tokens": data.get("eval_count", 0),
        "output_file": out_path,
        "output_bytes": len(text.encode("utf-8")),
        "status": "ok",
    }

def run_host_queue(host_name, jobs):
    results = []
    for job in jobs:
        try:
            res = call_ollama(job)
            print(f"[OK] {host_name:3s} | {job['model']:16s} | {job['id']} | {res['elapsed_s']}s | {res['prompt_tokens']}->{res['completion_tokens']} tok", flush=True)
            results.append(res)
        except Exception as e:
            print(f"[ERR] {host_name:3s} | {job['model']:16s} | {job['id']} | {e}", flush=True)
            results.append({"id": job["id"], "host": host_name, "model": job["model"], "status": "error", "error": str(e)})
    return results

def main():
    t_start = time.time()
    jobs = build_jobs()
    by_host = {"box": [], "air": []}
    for j in jobs:
        by_host[j["host"]].append(j)

    all_results = []
    with ThreadPoolExecutor(max_workers=2) as ex:
        futs = [ex.submit(run_host_queue, h, qs) for h, qs in by_host.items() if qs]
        for fut in as_completed(futs):
            all_results.extend(fut.result())

    all_results.sort(key=lambda r: r["id"])
    telemetry = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_wall_s": round(time.time() - t_start, 2),
        "hosts_active": HOSTS,
        "hosts_offline_at_run": {
            "studio": "http://100.82.160.85:11434 (offline on Tailscale; user-bridge unreachable)",
            "mini": "http://100.127.206.115:11434 (offline on Tailscale)",
        },
        "total_calls": len(all_results),
        "ok_calls": sum(1 for r in all_results if r.get("status") == "ok"),
        "total_prompt_tokens": sum(r.get("prompt_tokens", 0) for r in all_results),
        "total_completion_tokens": sum(r.get("completion_tokens", 0) for r in all_results),
        "jobs": all_results,
    }
    tel_path = os.path.join(OUT_DIR, "telemetry.json")
    with open(tel_path, "w", encoding="utf-8") as f:
        json.dump(telemetry, f, indent=2)
    print(f"=== DONE in {telemetry['total_wall_s']}s | {telemetry['ok_calls']}/{telemetry['total_calls']} OK | {telemetry['total_prompt_tokens']} prompt tok -> {telemetry['total_completion_tokens']} completion tok ===")

if __name__ == "__main__":
    main()
