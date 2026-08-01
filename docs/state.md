# State

**Project:** why-my-agent-ignored-me
**Type:** kit / portfolio artifact
**Status:** built, unpublished
**Created:** 2026-08-01

## What it is

A folder-based diagnostician for instruction-following failures in file-configured agent
setups. Built for Weekly Comp #10 (The Diagnostician), Matthew Creamer's community.
Submission deadline 2026-08-08 23:59 EST, winner announced 2026-08-15. Prize is a Lyceum
seat.

Doubles as a portfolio piece and a candidate NeoPioneer content asset. It is the
diagnostic counterpart to `/drift-check`, which is the standing sweep. The audit finds
classes, this finds a cause for one incident.

## Design decisions

- **Five gates, diagnosed shallowest-first.** Presence, Selection, Conflict, Referent,
  Force, plus a "not a context failure" exit. The ordering is what makes one-cause
  output structural rather than a stylistic request: gates 2 to 5 are unreachable once
  gate 1 fails, so there is nothing to pad a symptom list with.
- **Gate 4 (Referent) kept as its own rung** rather than folded into Conflict. It carries
  the two most concrete real failures (dead migration path, silent metrics logger) and
  its signature is distinct: silence rather than wrong output.
- **`constraints.md` is a sixth file, not folded into `rules.md`.** "How to diagnose" and
  "what you must never do" are two jobs, and the comp grades one-job-per-file.
- **Patient-folder-as-evidence is the headline safety protocol.** This diagnostician reads
  imperative text aimed at agents, unlike every other domain in the comp, which reads
  inert material. Injection found in the patient folder is a finding, usually the primary
  cause. Demonstrated in examples.md example 3.
- **Git history as a dating instrument** (Jim's call, mid-build). Turns "this contradicts
  that" into "this was committed the day before it broke", and catches the case where the
  rule postdates the failure, in which case there is nothing to diagnose.
- **No AGENTS.md / CLAUDE.md in this repo**, deviating from the workspace template unit.
  A repo about instruction files that ships its own instruction files reads as noise to a
  judge, and the six diagnostician files already carry the methodology.
- **Examples anonymised.** Failure shapes are real (drawn from the 2026-07 machine audit
  and post-mortems in the vault log), paths and names are generic. Constraint 6 forbids
  leaking the patient, and the instruction folders involved name real clients.

## Provenance of the failure shapes

| Example | Real source |
|---|---|
| 1, migration corpse | 2026-07-18 machine drift-fix, scheduled tasks on dead `~/Documents/AI project/` path |
| Gate 3, split registry | 2026-07-16 scheduled-task audit, registry and folder diverged |
| Gate 3, stale memory | 2026-07-21 memory audit, drift-check memory said "awaiting merge" after ship |
| Gate 4, silence property | metrics logger silent 2026-06-04 to 2026-07-19, no error |
| loading-mechanics | 2026-07-18 verification against both vendors' docs |

## Outstanding

- **Not pushed.** Needs a public GitHub repo. Jim authorises the push.
- **Not yet dogfooded end to end.** Wants a real run against a planted failure before
  submission, per the dogfood rule.
- Submission comment for the community thread not drafted.
- Not yet added to the Second Brain project register.
- Decide whether this becomes a NeoPioneer content piece after the comp closes.
