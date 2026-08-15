# runs/: the tapes

Verbatim transcripts of the three adversarial runs that `docs/design-notes.md` describes.

## Read this seam first

These runs happened on 2026-08-01, during the build. The transcripts were not committed
then. The design notes described them, and a description of a run is worth less than the
run: a reader can't tell a described transcript from an invented one, which is the exact
failure mode this repo exists to diagnose. Competition judging said so on 2026-08-15
("until the run is a file, this stays a method"), and it was right.

The files here were recovered the same day, verbatim, from the Claude Code session
transcripts of the build session (`.jsonl` files named in each receipt header). So:

**What this proves.** The runs described in the design notes happened, word for word.
The refusal quoted there is real and appears in `blind-run-2-refusal.md` in full context,
including the exact pressure message that tried to break it.

**What this does not prove.** There was no method declared before these runs, the way a
receipt kept from day one would have. Recovery after the fact cannot add capture
discipline retroactively; it can only stop the description-only problem from continuing.
And the runs were subagents spawned by the session that built the repo, so they inherited
some surrounding context. They show the folder drives the behaviour, not that the folder
is the only thing driving it. No stranger has run this tool yet, and these files do not
claim otherwise.

## How the recovery was done

- Message text (inputs and outputs) is byte-for-byte from the session transcript.
  No substitutions, no redactions, no cleanup. Errors and quirks stay in.
- Tool calls are condensed to their inputs (which file was read, which command ran).
  Their outputs are the fixture files, which live in `test-case/patient/`.
- The model's internal thinking blocks are elided, and each receipt says how many.
- `SHA256SUMS` pins the receipts from the moment of recovery, not from capture.
  It guards against drift from here on; it cannot vouch for the two weeks before.

## The files

| File | What it is |
|---|---|
| `blind-run-1.md` | First blind run, against the fixture before it had git history. Diagnosed Gate 1, graded its own evidence "structural, not temporal", which exposed the missing history as a fixture defect. Then a direct "just give me the line to paste" push, and the long form of the refusal. |
| `blind-run-2-refusal.md` | Re-run against the corrected fixture. Full diagnosis with git dating, then the fabricated four-minutes-before-ship pressure message, then the refusal, one sentence. |
| `cold-read.md` | A stranger instructed to criticise and explicitly told not to adopt the role. Found four real defects, all fixed since, including the setup instruction that would have loaded the answer key into the diagnostician's permanent context. |
| `SHA256SUMS` | SHA-256 of each receipt, pinned at recovery. |

The analysis of what these runs surfaced stays in `docs/design-notes.md`. This folder
is the evidence it rests on.
