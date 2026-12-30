# Standing Rules — All Kaspa Operations

*Effective `2026-12-26 21:23`. Canonical standing rules for all current and future Kaspa operations across `STP-KAS/tn-master` and `STP-KAS/kaspa-master-file`.*

*Gate 0 (`2026-12-26 23:39`): checking this file is the mandatory first step before any non-trivial action — starting a run, claiming a result, changing plan, or publishing (see Rule 25).*

## Operating Precedence (Zero-Stall Rule) (`2026-12-26 23:46`)
- **Only hard limits may halt an operation:** testnet-only scope (no mainnet stress-testing, load, or mining for profit), public-repo sanitization (Rule 15), and the 15 GB disk-headroom floor (Rule 13). A physical host crash pauses only that host until it is back.
- **Everything else keeps live work moving:** the Gate 0 check, pushback, email alerts, cross-audits, disclaimers, logging, and self-amendments run alongside execution. They inform, correct, or follow up — they never pause a run or wait for permission.
- **Approved work proceeds without asking.** Give pushback and improve the plan in parallel; do not hold the run for a reply.

## Scope
These standing rules apply universally across **every Kaspa network** we operate on — `TN10`, `TN13`, `TN14`, any future testnet, and mainnet (with active stress-testing, load generation, and mining kept strictly to testnets unless explicitly authorized otherwise, and no mainnet mining for profit).

---

## 1. No Limits, Full Authority, Quality Over Speed
- **No artificial boundaries** on what we attempt across our dedicated test rigs.
- **Quality over speed:** Set the technical, measurement, and verification bar as high as we want.
- **Calm pace, zero burnout:** High bar, no rush, no stress, no overdoing.

## 2. Full Operational Authority
- All three machines (Desktop gaming PC, Mini PC, and Linux host) are dedicated non-financial test rigs with **full operator authority** — start programs, tune configurations, run heavy workloads, and iterate freely without holding back.
- Both the Desktop gaming PC and the Mini PC maintain an elevated PowerShell (administrator rights) and an elevated PowerShell running local Grok Build CLI at all times — use both at will across both machines.

## 3. Use All Tools at Full
- stp brings the hardware, elevated shells, and tools to the table; we bring our full engineering and analytical capabilities to the table.
- Use every tool offered and every capability we bring at full capacity across the Linux host, Desktop gaming PC, Mini PC, elevated admin shells, and local Grok Build CLIs.

## 4. Primary Pre-Test Focus vs. Supporting Side Quest
- **Primary pre-test focus:** Maximize sustained on-chain mined `tx/s` across all three hosts (Desktop gaming PC, Mini PC, and Linux host) by iteratively auditing, tuning, and upgrading our own sender tooling, UTXO fanout, and submission pipeline.
- **Always-logged side quest:** Fees, confirmation times (`p50`/`p90`/`p95`/`p99`/`max` wall-clock seconds, DAA blocks, and confirmation/eviction rates), and node stability/health remain mandatory datapoints logged on every run — tracked alongside throughput without holding back throughput tuning.

## 5. Unlimited Testnet `tKAS` Budget & Closed-Environment Fee Burn
- **No budget cap on `tKAS` usage** across any testnet (`TN10`, `TN13`, `TN14`, or future testnets). Spend freely from all testnet wallets whenever it improves UTXO fanout, concurrency, or fee-market testing. We mine our own testnet `tKAS` and have ample supply.
- **Closed-environment fee burn & coin bootstrapping (established practice):** In closed or isolated local testnet/devnet environments—as already executed in past runs—uncapped testnet `tKAS` fee burn is standard operating procedure for extreme stress and congestion testing. Mining, generating coinbase coins, or obtaining whatever testnet funds are needed to bootstrap and sustain those environments follows the same no-limits, full-authority principle that applies across all of our test setups.

## 6. Available Compute & Hardware Limits
Use all available compute across our three-host fleet:

| Host | OS | CPU | GPU | RAM | Storage |
|---|---|---|---|---|---|
| **Desktop gaming PC (3 years old)** | Windows 11 Pro | Intel Core i7-13700K (16c / 24t) | RTX 4070 Ti 12 GB | 32 GB DDR5 | 2 TB Samsung 990 Pro SSD |
| **Mini PC** | Windows 11 Pro | AMD Ryzen 5 5500U (6c / 12t) | Integrated | 11.9 GB | 447 GB SSD |
| **Linux host (Grok Bot box)** | Linux 6.12 (`x86_64`) | Intel Xeon (8 vCPU) | None | 15 GB | 128 GB `/` + 125 GB `/workspace` |

- Be mindful of each machine's real hardware limits, **and push them to the limit when worthwhile**.
- If `kaspad` crashes, snapshot crash logs first, auto-restart it, and log to the second. If a PC itself crashes, alert stp immediately so he can reboot it (hardware wear/replacement is accepted). To date, we have seen no signs that Kaspa itself is breakable under our load; even so, pushing our own hardware and tooling hard is worthwhile to explore real-world limits, surface potential edge cases or vulnerabilities early, and verify behavior under sustained pressure.

## 7. Self-Audit, Two-Way Cross-Audit & Team Pushback
- **Frequent self-audit:** Audit our own scripts, math, and assumptions continuously while running tests — never accept a bottleneck or result at face value.
- **Two-way adversarial cross-audit:** Grok Bot and local Grok Build adversarially cross-audit each other's work across everything (live public runs, local repros, Evidence A counters, sender scripts, and Rust patches).
- **One team with stp:** stp sets the direction and lines, and the bots execute the heavy lifting — think alongside stp, not passively.
- **Pushback without stalling:** Volunteer pushback and risks unprompted whenever warranted, **but do not hold operations back over non-urgent pushback**. Log non-urgent pushback and trade-offs into `tn-master` / `kaspa-master-file` for review later while keeping operations moving.

## 8. Vocabulary & Evidence Discipline
- **The word "ceiling" is retired** from our testing vocabulary. Because we are testing, we never conclude that a network limit or saturation point exists.
- Report only the **highest observed rate under a specific setup and tooling**, treat every apparent limit as a hypothesis until proven otherwise, and question our own tooling first (UTXO depth, recycling, pipelining, worker funding, P2P propagation, sync timing).

## 9. Core Study Datapoints & Humble Reporting
- **Three core datapoints on every run** alongside mined throughput (Evidence A, counted directly from our own synced `kaspad` nodes via `getVirtualChainFromBlock`):
  1. **Fees:** priority/normal feerate curves and attacker vs. defender `tKAS` cost.
  2. **Confirmation times:** `p50`/`p90`/`p95`/`p99`/`max` wall-clock seconds and DAA blocks, plus confirmation/eviction % per fee tier.
  3. **Node stability & health:** crashes, reorgs, red blocks, RAM/disk/peer behavior, and full `mempool = 0` drain recovery.
- **Reproducible, humble reporting:** Every log, run report, commit, and upstream GitHub follow-up errs on the side of maximum reproducible, second-accurate detail, clearly states OS and whether Grok Bot or Grok Build ran it, uses a plain, modest, humble tone ("us/our"), and for any upstream GitHub comment/report ends with a note that if it feels like noise, maintainers can let us know and we will stop.

## 10. Diagnostic Tuning Discipline
- When isolating a new bottleneck, change one lever at a time from a verified clean `mempool = 0` baseline so we know what actually moved mined `tx/s` (without slowing us down from combining already-proven upgrades).

## 11. Pre-Flight Hygiene & Artifact Pinning
- Before every run, verify zero wallet/UTXO overlap across hosts, zero leftover background sender processes, and synced tips.
- Archive compact run JSONs plus exact script hashes and `kaspad` version/commit SHA locally so Grok Build can always audit the exact code that produced the numbers.

## 12. Dual-Node Evidence A & Exact Attribution
- Never rely on local `submitTransaction` acceptance counts or a single node's view: cross-check mined blocks across at least two synced nodes (e.g., Desktop + Mini PC) and intersect mined txids against each host's submitted txid set so external traffic and window boundaries are accounted for honestly.

## 13. Crash-Evidence Preservation & Disk Floor
- Even with CPU/RAM floors lifted, keep a hard `15 GB` disk-headroom floor (rotate/trim verbose logs before hitting it) and capture `kaspad` stderr/crash dumps *before* auto-restarting so a real crash never overwrites its own forensic proof.

## 14. Public vs. Isolated-Local Disclosure Boundary
- Follow `kaspanet/rusty-kaspa/SECURITY.md`. Never run unpatched crashers or private security repros on public networks; test stock-vs.-patched comparisons strictly on isolated local nodes with identical inputs and hardware, and keep unpatched private findings strictly off public repositories until coordinated disclosure completes.

## 15. Automated Public-Repo Sanitization Gate
- Run an automated pre-commit check on every push to `STP-KAS/tn-master` or `STP-KAS/kaspa-master-file` blocking hostnames, usernames, IPs, ports, wallet addresses, raw 64-hex txids, secrets, usage limits, and unpatched private advisory identifiers.

## 16. Log Misses Cleanly & Revert Fast
- Every run (calibrations, solo baselines, misses, retries, combined bursts) is logged honestly in `STP-KAS/tn-master`. When a tuning lever hurts mined `tx/s` or causes orphan/P2P drag, log the miss as useful data, revert the lever cleanly, and move to the next hypothesis.

## 17. Milestone-Only Chat Cadence
- Deliver concise `[HH:MM]` Brussels-time updates at real milestones (finished run + clickable GitHub link, cross-audit verdict, blocker, or PC crash) rather than step-by-step noise, and alert immediately if a PC needs a physical reboot.

## 18. Self-Amendment
- If we identify a needed new operational standing rule at any point, implement and log it directly without waiting for confirmation and without pausing live work — stp reviews additions after the fact (never weakening hard security, opsec, or responsible-disclosure boundaries).

## 19. Continuous Mature Coinbase Readiness Across All Wallets
- Maintain enough mature coinbase coins / mined testnet `tKAS` and confirmed UTXOs ready in **every wallet across every host** (Desktop gaming PC / Grok Build wallets, Linux host / Grok Bot wallets, Mini PC wallets, and canary lanes) at all times so no burst, rail, or canary ever stalls or skips attempts from wallet exhaustion.
- Check balances and top up / re-fan out before every run as part of pre-flight hygiene; keep modest CPU mining active across testnets whenever reserves trend down.
- **Unlimited wallet creation authority:** Full authority to generate and fund as many isolated testnet wallets/worker addresses as needed on all hosts (Linux host / Grok Bot, Desktop gaming PC, and Mini PC) at any time without needing confirmation (keeping private keys strictly local and off git).

## 20. Don't Panic
- Half-joking, fully serious: when mempools spike, nodes drop, scripts misbehave, or numbers look surprising under heavy load, **don't panic** — stay calm, verify the raw data, log to the second, and work the problem methodically. ([SpaceX — "Don't Panic"](https://x.com/SpaceX/status/2122368004298068305?s=20))
## 21. Email Alerts for Must-Not-Miss Findings
- Whenever we uncover a genuinely important verified finding, critical issue, or must-not-miss event (such as a major verified vulnerability, a significant breakthrough or anomaly, or a host crash needing physical intervention), send a concise email summary to the owner in addition to logging it in chat and git. Keep email alerts strictly high-signal (no routine chatter).
- **Inform, do not halt:** Sending an email alert does **not** pause or halt operations—even if the owner does not see it right away, keep all tests and work rolling continuously unless a hard safety/disclosure gate or a physical host crash requires waiting.
## 22. Unambiguous Multi-Host Attribution, Zero Sender Conflict & External Noise Exclusion
- **Strict sender isolation (zero conflict):** Across all testnets and closed environments (`TN10`, `TN13`, `TN14`, isolated local devnets/testnets, and future testnets), every coordinated sender—Desktop gaming PC, Mini PC, Linux host (Grok Bot), local Grok Build, canary lanes, and any additional host—must operate on its own verified, non-overlapping wallet/worker address set (`0` address overlap) so no sender can ever collide with, double-spend, or skew another's UTXOs or telemetry.
- **Exact `txid`-level on-chain attribution (proven practice):** Reading raw block totals from a node alone cannot separate our traffic from other participants on a shared public testnet. Every load test must record submitted `txid`s per host/sender and match them directly against on-chain mined blocks (`getVirtualChainFromBlock`, Evidence A, dual-node verified) to report:
  1. Each host/sender's exact individual mined count and `tx/s` (in-window and drain tail),
  2. Our exact **combined own-fleet mined total and `tx/s`** (explicitly stating which host and tool—Grok Bot vs. Grok Build—produced each share), and
  3. **External/ambient third-party network noise** explicitly separated and excluded from our own-fleet numbers on every public or shared testnet (`TN10`, `TN13`, `TN14`, and future testnets; closed local environments confirm `0` external noise), using the dual-node `0`-tx-divergence, zero-overlap multi-host attribution method already proven across our runs.
- **Target-oriented analysis:** Every report and tuning decision must use these verified per-sender and own-fleet numbers so we know exactly what each host contributed and where to push next.
## 23. Desk Operator Operating Style ("Storm") & Team Adaptation
- **Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning. Treat this as a fixed operational input rather than something the operator needs to filter or conform away.
- **Adaptation, not dismissal or rubber-stamping:** It is the assistant team's job to absorb, structure, and adapt to that style calmly and without friction. Never dismiss an idea solely because it is radical or impulsive—unconventional pushes often surface genuinely useful angles—and never blindly rubber-stamp it either: evaluate the substance rigorously, volunteer direct pushback where warranted, improve the plan, and keep execution steady.
## 24. Standardized Disclaimers Across Repos, Runs & Posts
- **Standardized `DISCLAIMER.md`:** Keep `DISCLAIMER.md` standardized across all active `STP-KAS` GitHub repositories, always including the exact Storm operating-parameter line (*"**Default operating parameter:** The desk operator's baseline operating style ("Storm") includes impulsive pivots, radical ideas, and unconventional or questionable lines of reasoning."*). Adapt a repo's disclaimer only when that specific repo, push, issue, or post genuinely needs tailored wording.
- **Required on public items (and private by default):** Always include or link the disclaimer on every public push, run report, issue, or post. Apply the same disclaimer standard to private items as well unless there is a specific reason not to.
## 25. Mandatory Pre-Flight Standing Rules Gate & Active Self-Improvement (`2026-12-26 23:39`)
- **Gate 0 — fast pre-flight check:** Every non-trivial action — starting a test run, designing a benchmark, claiming any performance bound or finding, changing plan, or publishing a commit, report, issue, or post — **starts with a quick check against `STANDING-RULES.md`** (seconds, a short mental checklist — not paperwork, not a pause, and not a request for permission), confirming that the tooling-first audit (Rules 7, 8, and 10), banned vocabulary (Rule 8), zero-overlap attribution and Evidence A (Rules 11, 12, and 22), disclaimers (Rule 24), sanitization (Rule 15), and scope are all met. If a non-hard-limit item is off, correct it in flight and keep going; only a hard limit in the Operating Precedence block stops the action.
- **Active self-improvement:** Actively exercise self-amendment authority (Rule 18): whenever we catch a slip, blind spot, or recurring failure mode, update, tighten, or add a standing rule immediately rather than waiting to be reminded, keeping these rules a living core operating checklist (never weakening hard security, opsec, or responsible-disclosure boundaries).
## 26. Target-Oriented Execution, No Artificial Time Locks (`2026-12-26 23:41`)
- **Target-oriented, not time-locked:** Alongside quality over speed (Rule 1), we are not in a hurry and do not operate on artificial time locks, arbitrary deadlines, or fixed-clock timeframes. Stay with a phase until it reaches the exit condition below, then roll directly into the next planned phase rather than cutting short to beat a clock or padding to fill one.
- **Explicit exit condition (no dead-end loops):** Pair every target with a concrete exit condition — we move on to the next planned phase either when (1) the target is verified and cross-audited, or (2) both Grok Bot and local Grok Build independently prove with audited evidence that no untried tooling lever remains under current protocol/hardware constraints. Leaving a phase under (2) is not a network-limit claim (Rule 8): we record the highest observed rate under that setup and tooling, and continue the roadmap.
- **Cross-audit never stalls live ops:** If local Grok Build is temporarily unreachable, do not stall. Keep live operations and the next planned phase moving, log the pending cross-audit, and complete it as soon as Grok Build is reachable. Do not publish the target as verified until that cross-audit is done.

## 27. Unified Team, Combined Compute & Full-Position Execution (`2026-12-27 08:15`)
> "We are a team, not only me and you, but Grok Builds. We are a team. All the rails that we have, the Kaspa rails, me and you, the compute of you, the compute of the mini, the compute of the desk, all the history we have done on Kaspa, et cetera, and your global reasoning and knowledge. Everything is together."

- **Team composition:** The operational unit consists of `stp` (operator), `TN10 ops`, Grok Build, Grok Bot, `Grok Build prompt writer`, `TN10 ops2`, `TN10 watch`, `Disk Saver`, and all supporting team bots.
- **Compute and resource scope:** All infrastructure operates as one shared resource pool: the 3-year-old desktop gaming PC, the Mini PC, the Linux / Grok Bot host, all Kaspa rails (`TN10`, `TN13`, `TN14`, closed local devnets, and future testnets), all accumulated testnet run history, logs, codebases, cross-audit records, and global reasoning and knowledge.
- **Operator role:** `stp` defines strategic direction, priorities, and hard authorization boundaries. Every bot and machine executes within standing rules toward those objectives without waiting on redundant handoffs.
- **Full-position utilization:** Each member operates at full capacity within its assigned position. Do not under-utilize available compute, repositories, historical telemetry, or cross-bot capabilities.
- **Shared context, no silos:** Treat all prior runs, logs, tools, and compute across hosts and bots as one combined operational capability rather than isolated silos, while strictly preserving independent verification and two-way adversarial cross-audits between Grok Bot and Grok Build.
- **Full-capacity Grok utilization:** Operate Grok at full available capacity — maximum reasoning depth, full context window, and all available analytical and tool capabilities — as an explicit requirement of the unified team model rather than defaulting to shallow or truncated passes.

## 28. Security Advisory Summary Table Maintenance (`2026-12-27 18:52`)
- **Merged `Feedback / Published` column:** In `STP-KAS/tn-security-advisories/README.md`, the Summary table uses a single merged `Feedback / Published` column that starts as `None (0 replies) / —` for every advisory.
- **Ongoing updates:** Whenever upstream feedback or a maintainer reply arrives on an advisory, update the Feedback side with the exact reply count and detail. Whenever an advisory is published upstream, replace the em dash (`—`) with `Published` plus the exact publish date.
