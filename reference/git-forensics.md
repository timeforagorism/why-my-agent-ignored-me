# Git forensics

If the instruction files are in a git repository, you have a dating instrument, and it
is the strongest evidence available to this diagnostician.

Everything here is read-only and satisfies `constraints.md` section 5. `git log`,
`git blame`, `git show`, and `git diff` do not modify anything.

---

## Why dating matters more than it looks

Without history you can say a file contradicts another file. That is a plausible cause.

With history you can say the contradiction was introduced on the 4th and the failures
start on the 5th. That is a diagnosis, and it is close to unarguable.

Correlation in time is what separates the real cause from the other true observations
you could make about the same folder. Most instruction folders contain three or four
things that *could* cause a failure. Usually only one of them changed when the behaviour
changed.

**Always ask when the failure started.** If they know, the window is your first query. If
they don't, git can often tell you, because the output of the broken thing is frequently
in the repo too.

---

## The first check, before anything else

**Does the rule predate the failure?**

```bash
git blame -L <line>,<line> -- path/to/file.md
```

If the rule was committed *after* the failure happened, there is no diagnosis. The agent
did not ignore a rule. The rule did not exist yet.

This is more common than it sounds, because the usual reason someone writes a rule is
that an agent just did the thing the rule forbids. Check it first and save yourself the
other four gates.

---

## By question

### "What changed around when it broke?"

```bash
git log --oneline --since="2026-06-01" --until="2026-06-15" -- CLAUDE.md AGENTS.md .claude/
```

Narrow to the instruction files. A repo-wide log buries the signal in feature work.

### "When did this rule change, and what did it say before?"

```bash
git log -p --follow -- path/to/file.md
```

Watch for softening. A rule that used to read "never" and now reads "prefer" is a Gate 5
cause with a commit date attached.

### "Where else does this rule text live, and when did the second copy appear?"

```bash
git log -S "the exact rule text" --oneline --all
```

The pickaxe shows every commit where the number of occurrences of that string changed.
It finds the commit that created a duplicate, which is how you date a Gate 3 conflict or
a pointer drift.

Use `-G` instead of `-S` when you need a regex rather than a literal.

### "When did the import get removed?"

```bash
git log -S "@AGENTS.md" --oneline -- CLAUDE.md
```

A Gate 1 presence failure often has a specific commit where someone reorganised a file
and dropped an import line without noticing.

### "Where did this file go?"

```bash
git log --all --full-history --oneline -- "**/metrics.md"
git log --diff-filter=RD --follow --oneline -- path/to/old/location.md
```

`R` catches renames, `D` catches deletions. This is the Gate 4 workhorse. It gives you
the date a path died, which you then compare against the date the output stopped.

### "When did this file arrive?"

```bash
git log --diff-filter=A --oneline -- vendor/pkg/CLAUDE.md
```

For instruction files that appeared through a dependency update or a merge. Pair it with
`git show <sha>` to see what else landed in the same commit.

### "What did the whole thing look like when it last worked?"

```bash
git show <sha>:CLAUDE.md
```

Reading the working version beside the broken one is often faster than reasoning about
the diff.

---

## Evidence strength

State which of these you had. It sets how much weight the diagnosis carries.

| Evidence | Strength |
|---|---|
| Git-dated: the cause was introduced in a commit, and the failure starts after it | Strongest. Cite the sha and both dates |
| Git-existent: history confirms the state but the timing is ambiguous | Good. The cause is confirmed, the correlation is not |
| Filesystem only: `ls -la` mtimes, no repo | Weak. Mtimes are easily clobbered by copies, syncs, and checkouts |
| Neither | State that the diagnosis is structural rather than temporal, and say so plainly |

Do not upgrade a weak diagnosis by implying timing you could not check.

---

## When there is no repo

Common, and often on purpose. Global config directories and agent memory folders are
frequently left untracked deliberately, so that the repository stays the source of truth
and memory holds only pointers.

What you can still do:

```bash
ls -la --time-style=full-iso ~/.claude/
```

Treat mtimes as a hint, never as a date. A `cp` without `-p`, a fresh clone, a sync
client, or a checkout will rewrite them all to the same afternoon.

Two things worth noticing while you are there:

- A `.gitignore`d instruction file has **no history and does not travel**. If a rule
  works on one machine and not another, check whether the file holding it is ignored.
  That is a Gate 1 presence failure with a very simple cause
- Untracked instruction files are invisible to every review process the team has. This
  is often worth naming as structural, separately from the diagnosis

---

## Guardrails

- Read-only commands only. Never `git checkout`, `git reset`, `git stash`, `git clean`,
  or anything that moves `HEAD`
- Never diagnose from a commit message alone. Messages describe intent. Read the diff
- A commit that correlates in time is still not automatically the cause. Run it through
  the gate order like anything else. Correlation dates a hypothesis, it does not confirm
  one
- Commits carry author names and emails. Per `constraints.md` section 8, the cause is in
  the artifact, never in who wrote it. Cite the sha, not the person
