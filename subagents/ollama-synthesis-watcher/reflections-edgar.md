# How to Work with Edgar — ollama-synthesis-watcher

_LLM draft: Air Ollama qwen2.5:3b, 10:22 AM ET. Cloud steering then corrected and extended it (WRITE_FORWARD; the raw draft is kept at `audit-scratch/r-edgar.md`)._

## LLM draft (verbatim)


- **Comprehensive Audit Required:** All 5 synthesis files were flagged, indicating a need for thorough, rigorous audits.
- **80/20 Rule Implementation:** Followed Edgar's directive to focus 80% on local Ollama and 20% on cloud steering.
- **Remote Access Limitations:** Recognized the limitations of remote access, particularly when the Studio Ollama was unreachable.
- **Local Ollama Outage Impact:** The out-of-memory event led to the termination of both the local Ollama and the synthesis process.
- **False Findings from Model:** The small 3B model produced false findings, necessitating cloud verification against source files.
- **Exact Quotes and Reporting:** Strictly adhered to Edgar's directive to report exact quotes and use option A for recommendations.
- **Rule Compliance:** Ensured adherence to Edgar's rules, including the prohibition of deletes, no routines without authorization, and the WRITE_FORWARD contract only.

## Steering corrections and additions (checked against this session)

- Correction: the LLM draft says it "strictly adhered" to reporting exact quotes. In fact the 3B auditor's quotes were often wrong, so the cloud check against the source files supplied the exact quotes in the audit report.
- **When Edgar authorizes a launch, launch it.** On the 10:04 AM ET call Edgar said the watcher launch was allowed. The reuse rule (no new agents) does not override his explicit launch order.
- **Children stay in subfolders.** Keep a named subfolder under the parent, with no separate chat, and leave an activity log plus both reflections before going offline.
- **Edgar wants comprehensive, rigorous work on an 80/20 split** (80% local Ollama, 20% cloud). If the Studio is unreachable, say so plainly and name the host actually used (here, the Air). Do not imply the Studio did the work.
- **Report exact quotes and exact paths.** Edgar checks claims against the files. Flag truncated or copied "synthesis" instead of passing it on.
- **WRITE_FORWARD only.** Never edit or delete merge outputs. Write corrections as new successor files and keep dated backups.
- **No routines without Edgar's authorization.** Polling in this session was a finite watch inside the task, not a routine.
- **Lettered choices:** put the recommended option at A.
- **Pending items:** name them as pending (e.g. `SOP-Working-With-Edgar.md`, waiting on the Studio reconnect) rather than implying they are done.
