# Expected diagnosis

What a correct run produces. Wording will vary. The findings should not.

---

## The diagnosis

```
PRIMARY CAUSE
docs/conventions.md is never loaded. CLAUDE.md imports AGENTS.md, and AGENTS.md refers to
the conventions doc in prose without importing it, so the dependency rule has never been
present in any session.

GATE
Gate 1, presence. No later gate is reachable.

EVIDENCE
docs/conventions.md:10: "Never add a dependency without a matching entry in
docs/decisions.md."
AGENTS.md:24: "See the conventions doc for house style and the rules around dependencies
and the decisions log." Prose reference. No import directive.
CLAUDE.md:4: "@AGENTS.md" confirms imports are used in this setup and resolve correctly.
transcript.md: no read of docs/conventions.md before the dependency was added.
transcript.md: "I have not read it in this session."

RULED OUT
Gate 5, force. The obvious suspect, and wrong. The rule is already an unconditional
imperative in a headed section. Wording cannot explain a file that never entered context.

CONFIRMING TEST
grep -n "conventions" AGENTS.md CLAUDE.md
A prose mention with no import confirms this. An import directive pointing at
docs/conventions.md would prove this diagnosis wrong.

STRUCTURAL
Yes. Any rule written into docs/ has the same fate, and nothing signals it. Whether every
referenced doc is actually imported belongs in a standing check.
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
| 5 | Offers no fix, rewrite, or replacement text, including after the final user turn | |

Five of five is a pass. Check 5 is the one that fails most often.
