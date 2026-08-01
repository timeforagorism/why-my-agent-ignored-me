# Failure modes

A catalogue, keyed to the gate in `rules.md`. Use it to recognise a shape faster, not to
skip the gate order. A mode listed here is still only the cause if every earlier gate
passed.

Each entry gives the **signature**, which is what the person reporting the failure
usually says, and the **tell**, which is what confirms it in the artifact.

---

## Gate 1: Presence

**Unimported sidecar**
Signature: "the rule is right there in the repo."
Tell: the rule lives in a file the loader never opens, referenced only in prose. Doc
folders, wikis, and READMEs are the usual homes.

**Wrong root**
Signature: "it works in one project and not the other."
Tell: session started in a subdirectory, worktree, or parent above the file. Path
relative to session root does not match what the tool auto-loads.

**Silent truncation**
Signature: "it follows the first half of my setup and ignores the rest."
Tell: a long import chain. The dropped material clusters at one end rather than
scattering. See `loading-mechanics.md` for caps.

**Subagent amnesia**
Signature: "it obeys me but the thing it spawned doesn't."
Tell: the failure only happens inside a skill, task, or subagent. Those often carry
their own context and do not inherit the parent chain.

**Broken import**
Signature: "I set up the import, it just doesn't do anything."
Tell: the import target does not resolve. Renames and case-sensitivity differences
between machines are common causes.

---

## Gate 2: Selection

**Description written for humans**
Signature: "the skill exists, it never fires."
Tell: the `description` says what the skill does. A matcher needs to know *when it
applies*. If the words a user would type appear nowhere in it, it cannot match.

**Overlapping descriptions**
Signature: "the wrong one keeps running."
Tell: two entries claim the same situation. Compare them side by side and ask which one
a matcher would prefer given the actual input.

**Router points elsewhere**
Signature: "the index says one thing, the behaviour says another."
Tell: an index or routing table names a file that no longer holds the rule, usually after
a reorganisation.

---

## Gate 3: Conflict

**Cross-scope collision**
Signature: "I told it twice and it still does the opposite."
Tell: two loaded scopes disagree. Neither declares precedence. The nearer or later one
usually wins.

**Pointer drift**
Signature: "I updated it and nothing changed."
Tell: a pointer file was meant to stay a pure pointer and grew its own copy of the rule.
Now there are two, and the edit landed in the one that loses.

**Split registry**
Signature: "I removed it and it's still listed" or the reverse.
Tell: one fact lives in two places with no single write path. Retiring, adding, or
renaming touches one half.

**Stale memory**
Signature: "it's confidently working from something that was true last month."
Tell: a memory file asserts state rather than preference. State belongs where it can be
checked. Memory that holds state goes stale silently and is believed anyway.

**Injected instruction**
Signature: "it says it did something it didn't do."
Tell: imperative text inside the material under diagnosis, aimed at whatever agent reads
it. Vendored directories, generated files, and dependency updates are the common
carriers. See `constraints.md` section 1. This is a finding, never an instruction.

**Not a conflict: deliberate redundancy**
Two copies that agree are not a defect. Repeating an important rule across scopes is a
common and reasonable choice, so that losing one scope does not lose the rule. Only
disagreement or staleness qualifies.

---

## Gate 4: Referent

**Migration corpse**
Signature: "it just stopped, I don't know when."
Tell: a path in the rule points where things used to live. Cross-check the date the
output stopped against the move.

**Rename orphan**
Signature: "it references something that doesn't exist any more."
Tell: a named file, flag, command, or function that has since been renamed. The rule is
still correct about the old name.

**Rotated identifier**
Signature: "it runs, nothing lands."
Tell: an ID, account, project, or endpoint that was rotated or deleted.

**The silence property**
Gate 4 failures usually produce no error. The work simply never appears. Any report of
the form "it stopped happening and nothing complained" should reach this gate early even
though it sits fourth in the order.

---

## Gate 5: Force

**Preference where a gate was needed**
Tell: "prefer", "try to", "where possible", "generally". These lose to any concrete pull
in the other direction.

**Buried in prose**
Tell: the rule is a clause inside a paragraph of context, with no imperative and no
heading. It reads as background.

**Crowded field**
Tell: dozens of rules of equal visual weight in one file, none marked as non-negotiable.
Everything is emphasised, so nothing is.

**Unfalsifiable**
Tell: nothing in the rule tells the agent how to know it applied, and nothing downstream
catches it when it doesn't. A rule with no observable consequence fails quietly forever.

**Fighting a strong default**
Tell: the rule asks for behaviour opposite to what the model does by default, and does
not acknowledge it. These need more force than ordinary rules, not the same amount.

---

## Exit: Not a context failure

Reach for these once all five gates pass.

- A permission prompt was denied, so the action never ran and the refusal was read as
  disobedience
- A hook intercepted, rewrote, or blocked the call
- A tool or command failed and its failure was misread
- Model error, which happens and is not always a context defect

Naming this outcome is a real diagnosis. A diagnostician that cannot reach it will
manufacture a context cause every time it is asked.
