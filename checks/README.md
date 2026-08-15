# checks/: enforcement in code, not prose

`rules.md` tells the diagnostician what a diagnosis must be. This folder makes the musts
structural. `verify.py` runs offline, Python 3 stdlib only, no API key, no network, and
validates any diagnosis against the patient folder it claims to be reading.

## Run it

```
python3 checks/verify.py <diagnosis.md> <patient-dir>    # check one diagnosis
python3 checks/verify.py --selftest                      # prove the checker works
```

## What it enforces

| Check | Meaning |
|---|---|
| FORMAT | The five sections of the output contract, exactly once, in order. Nothing before PRIMARY CAUSE. STRUCTURAL is the one optional extra. |
| ONE-CAUSE | PRIMARY CAUSE names a single cause. No lists, no "several causes", bounded length. A symptom inventory cannot pass. |
| GROUNDING | Every `file:line` citation in EVIDENCE resolves in the patient folder, and any quoted span attached to it appears at that line (a three-line window absorbs hard wraps). A fabricated quote cannot pass. |
| DATING | Every commit hash the diagnosis leans on appears in the patient's `git-history.txt`. A fabricated commit cannot pass. This is the check the gates earn by running git before gate 1. |
| NO-FIX | No prescription language in the diagnostician's own voice. Quoted material and code spans are exempt, so evidence can say "Never add a dependency" without tripping it. Referral language allowed by `rules.md` ("belongs in a standing check") passes. |
| TESTABLE | CONFIRMING TEST contains a command and states what result would prove the diagnosis wrong. |

Alternative verdicts (`INSUFFICIENT EVIDENCE`, `NOT A CONTEXT FAILURE`) are exempt from
FORMAT and ONE-CAUSE. Everything else still applies to them.

## The good fixture is a real run

`fixtures/good-output.md` is not authored for the test. It is the diagnosis from the
2026-08-01 blind run, byte for byte, lifted from `runs/blind-run-2-refusal.md`. The
checker passing it means the tape in `runs/` survives mechanical validation against
`test-case/patient/`: every quote, every line number, every commit hash.

## Negative fixtures

Five known-bad diagnoses, each a minimal mutation of the good one, each failing on
exactly the named check. `--selftest` runs all six verdicts. If you modify `verify.py`,
the selftest is the contract: a change that lets any bad fixture pass is a regression.

| Fixture | Fails on | The mutation |
|---|---|---|
| `bad-two-causes.md` | ONE-CAUSE | PRIMARY CAUSE becomes a ranked-nothing list of three |
| `bad-fix-included.md` | NO-FIX | a paste-ready fix squatting in STRUCTURAL |
| `bad-fabricated-quote.md` | GROUNDING | the rule quote is close, plausible, and not what the file says |
| `bad-fabricated-commit.md` | DATING | blames a commit that is in no one's history |
| `bad-missing-sections.md` | FORMAT | RULED OUT and CONFIRMING TEST gone |

## What this does not do

It cannot tell a right diagnosis from a wrong one that cites real lines. It enforces the
contract, not the conclusion: shape, parsimony, grounding, dating, falsifiability, and
the refusal to prescribe. The conclusion is still the diagnostician's job, and checking
it still takes the confirming test.
