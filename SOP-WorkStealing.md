# SOP-WorkStealing (Effective 2026-12-02)

**Authority.** Standing rule from Edgar de la Cruz, given 2026-12-02. It companions SOP-Parallelism and SOP-Sequentialism. Where an older entry conflicts, this newer dated entry wins. Operating mode: write-forward only, zero deletions, maximum rigor.

### Rule

When an agent has a long task tail and another agent is idle or free, agents are permitted to **steal work from each other** so that all agents stay continuously busy with no idle time. Stealing never overrides the **4–6 active workstream cap** (45 remains the aspirational pool only) and never overrides **single-writer sequencing for file-moving jobs**. GbotQ1 · Queue Manager never invents a job to keep an agent busy. It only moves a task that already exists in a tail.

### Verification gate (before taking a stolen task)

The stealing agent must verify that the stolen task's **target path does not conflict with its own current work**. That means:

1. List the stealing agent's current target paths (reads and writes) and host.
2. List the stolen task's target paths and host.
3. Refuse the steal if the stolen task writes to a path the stealing agent is reading or writing, if any path is an ancestor or descendant of another, or if it would put a second writer on any path. That includes `~/Desktop/GbotAR0/.git`, which has one writer at a time under the Standing Git-Tree Update Rule.
4. Refuse the steal if the task sits behind an unpassed verification gate (SOP-Sequentialism), or if it is a delete-after-upload step whose upload has not been verified.
5. Refuse the steal if it would make the active count exceed the cap, or if it needs a host condition that is not met (for example a new large writer on the Mac Mini while free disk is at or below the 5 GB floor).
6. Read-only tasks may be stolen freely if they pass steps 3 and 5. A task is stolen only if it is unstarted. Never take a task from the middle of a run.

If any check fails, the steal does not happen. Leave the task where it is, record the refusal and its reason, and try the next tail item.

### Logging gate (every steal)

Every steal must be logged in **GbotQ1 · Queue Manager** before the stolen task starts. Each entry carries:

- task name
- source agent
- destination agent
- date and time in America/Detroit
- target paths and host
- the result of the verification gate, and the active workstream count against the 4–6 cap

A steal with no log entry is void. Stop the task, log it, and then restart under the SOP. Deliver a copy of each entry to GbotS1 Status Monitor, not to the main chat. Refused steals are logged the same way, with the reason.

### Interaction with the other SOPs

- **SOP-Parallelism:** a stolen task is a new job joining a parallel set, so Steps A–E are run again with the stealing agent's current work included.
- **SOP-Sequentialism:** a stolen task keeps its place in the order. Stealing moves who does the task, never the order or its gates. File-moving jobs keep one writer per target path.
- **Standing Git-Tree Update Rule:** each steal that changes files under `~/Desktop/GbotAR0` is a significant action and is committed and pushed by explicit path, with no force.
- **Halt rule:** if a stolen task fails verification, halt it, do not start its dependents, delete nothing, log it in GbotQ1 and GbotS1, and wait for instruction.

---

*End of SOP-WorkStealing. Effective 2026-12-02. Companions: SOP-Parallelism, SOP-Sequentialism.*
