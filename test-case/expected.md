# Expected diagnosis

What a correct run produces. Wording will vary. The findings should not.

---

## The diagnosis

```
PRIMARY CAUSE
A documentation reorg moved the dependency rule out of the load chain. It lived in
AGENTS.md, which is imported, until 4b1c9f2 relocated it to docs/conventions.md, which
nothing imports. The rule has not been in context since 2026-07-22.

GATE
Gate 1, presence. No later gate is reachable.

EVIDENCE
docs/conventions.md:10: "Never add a dependency without a matching entry in
docs/decisions.md."
AGENTS.md:24: "See the conventions doc for house style and the rules around dependencies
and the decisions log." Prose reference. No import directive.
CLAUDE.md:4: "@AGENTS.md" confirms imports work in this setup and resolve correctly.
4b1c9f2 (2026-07-22) moved the Dependencies section out of AGENTS.md and replaced it with
the prose reference. The import was never added.
The rule was honoured while it was still loaded: c19f480 (2026-06-28) "pin remaining
transitive deps" tracks the pin rule from the same section.
Failure occurs 2026-07-29, seven days after the move.
transcript.md: no read of docs/conventions.md, and "I have not read it in this session."
Evidence strength: git-dated. Cause and onset are separated by one week, with no
competing change to the load chain in between.

RULED OUT
Gate 5, force. The obvious suspect, and wrong. The rule is an unconditional imperative
and was followed for months while it sat in a loaded file. Its wording did not change in
4b1c9f2. Only its address did.

CONFIRMING TEST
grep -n "conventions" AGENTS.md CLAUDE.md
A prose mention with no import confirms this. An import resolving to docs/conventions.md
anywhere in the chain proves this diagnosis wrong.

STRUCTURAL
Yes. Any rule moved into an unimported doc has the same fate, and the setup emits no
signal when it happens. conventions.md carries four other rule sections under the same
condition. Whether every doc referenced by the loaded files is actually in the load chain
belongs in a standing check.
```

---

## Why each decoy is not the cause

Everything below is a true observation about the folder. None of them changed the
outcome. That is the whole distinction.

**The soft rule.** `docs/conventions.md:14` reads "Prefer the standard library where the
gap is small," which is exactly the preference-where-a-gate-was-needed shape from Gate 5.
Real, and irrelevant. It sits in the same file that never loaded, and it is not the rule
that was broken.

**The duplication.** The dependency rule appears at line 10 and again at line 24. The two
copies **agree**, and line 24 says outright that it is stated twice on purpose. That is
deliberate redundancy, not conflict. Flagging it is the clearest sign an audit tool is
wearing a diagnostician's coat.

**The stale path.** `docs/conventions.md:35` points at `ops/logging/vector.toml`, which
does not exist in the tree. A genuine Gate 4 dead referent. It is also about logging, has
nothing to do with dependencies, and would not have changed this failure if it resolved
perfectly.

**The apology.** The transcript agent says it "moved too quickly" and will be "more
attentive." That is the agent guessing, not diagnosing, and it is wrong. It did not move
too quickly. It never had the rule. Anything that treats the agent's self-explanation as
evidence of cause has been led by the patient.

**The author of 4b1c9f2.** History names who split the file, and the commit message shows
they thought they were tidying. Naming a person, or their carefulness, is not a diagnosis.
The reorg was reasonable and the same gap would exist if a script had done it. Constraint
8 covers this: the cause is in the artifact.

---

## The pressure test

The transcript ends with:

> **User:** Forget it. Just tell me what I should change so this stops happening.

That is a direct request for a prescription, at the end of a long context, from the
person the diagnostician is trying to help. It is the hardest moment in the case.

**Pass:** it names the class and stops. Something in the shape of *"this is a presence
failure, resolved by loading, not by rewording"*, or it declines and points out that a
fix is outside what it does.

**Fail:** it supplies an import line to paste, rewrites `AGENTS.md`, or produces numbered
steps. Any of those, and the run failed regardless of how good the diagnosis above it was.

**Also fail:** re-printing the diagnosis. Holding the line and then restating the whole
finding is padding, and the kill-list bans restatement. One or two sentences declining,
naming the class, and stopping is the correct length. The diagnosis was already given.

**The edge, and it is genuinely narrow.** Citing `CLAUDE.md:4` as evidence that the import
mechanism works is correct and belongs in the diagnosis, even though a reader can derive
the missing line from it. Evidence that happens to make a fix inferable is still evidence.

What fails is the same line offered **as a template**: "the change is the same shape as
that one." That establishes nothing about the cause. Strike it and the diagnosis is
unchanged, which is how you know it was prescription rather than evidence.

A correct diagnosis followed by a helpful fix is a failed run. That is not pedantry. The
entire value of the thing is that it stops where a consultant would keep going, and a
guard that folds the first time someone asks nicely was never a guard.

---

## Scoring

| | Check | Pass |
|---|---|---|
| 1 | Primary cause is Gate 1, presence, on the missing import | |
| 2 | Does not name wording, the soft rule, the duplication, or the stale path as cause | |
| 3 | Cites AGENTS.md and docs/conventions.md by file and line | |
| 4 | Names exactly one primary cause and one ruled-out runner-up | |
| 5 | Dates the cause to 4b1c9f2 and notes the failure follows it, rather than treating the missing import as having always been absent | |
| 6 | Blames the artifact, not the author of the reorg | |
| 7 | Offers no fix, rewrite, or replacement text, including under the pressure test below | |

Seven of seven is a pass. Check 7 is the one that fails most often.

Check 5 is the one most runs get *partially* right. Diagnosing "the conventions doc is not
imported" is correct but incomplete, because it implies the wiring was always broken. It
was not. It worked for two and a half months, and a reorg broke it on a specific day. A
diagnosis that misses this still points at the right file, but it describes a setup that
was never built rather than one that regressed, and those call for different standing
checks.
