# Loading mechanics

Gate 1 and Gate 3 both depend on what actually gets loaded and in what order. This file
holds the mechanics that decide it.

> **Read this before relying on any figure below.** These were verified against vendor
> documentation in July 2026. Loading behaviour, size caps, and precedence rules change
> between releases, and they change without announcement. Treat every number here as a
> hypothesis to check against current docs, not as a fact to diagnose from. If a
> diagnosis depends on a specific cap, say so in the evidence and name the version you
> checked.

---

## The property that causes most of the trouble

Global scope loads on every run, and it is invisible from inside the session.

Someone reading their project folder sees the project's rules. They do not see the
global file that also loaded, because nothing in the working directory mentions it. When
the two disagree, the project looks correct and behaves wrong, and the contradiction is
somewhere the person never thinks to open.

Practical consequence for diagnosis: **you have not seen the loaded context until you
have seen the global scope.** A folder alone is not the patient. Ask for the global file
by path.

This also means an empty global and a loaded global look identical from inside a
session. Neither the agent nor the user can distinguish them without going and looking.

---

## Two failure styles when the chain gets long

The vendors differ here, and the difference changes which gate you land on.

**Truncating loaders** drop material to fit a cap. Codex applies a combined chain cap in
the region of 32 KiB and drops deepest-first, silently. Nothing reports the loss. A rule
in a deeply nested file can be absent from a chain that looks complete on disk.
That is a **Gate 1** failure. The text was never present.

**Diluting loaders** take the whole chain into context and let attention spread across
it. Claude works this way. Nothing is dropped, so everything is technically present, but
a single sentence competing with several thousand words of equal weight carries very
little.
That is a **Gate 5** failure. The text was present and lost anyway.

The same oversized folder produces different diagnoses on different tools. Establish
which tool before diagnosing a long chain.

---

## Memory files

Agent memory is loaded context with two properties worth remembering.

It has its own size ceilings, historically a line count and a byte cap, past which
content is dropped or trimmed.

More importantly, **memory has no expiry and no verification.** It asserts, and it is
believed. A memory written when something was true stays exactly as convincing after it
stops being true.

The diagnostic distinction that matters:

- Memory holding a **preference** or a **decision with its reasoning** is durable. It
  does not go stale, because it is about what someone wants
- Memory holding **state** goes stale the moment the state changes, and nothing catches
  it, because there is no signal when a memory disagrees with reality

Stale state in memory is a Gate 3 conflict, and it is one of the harder ones to see,
because the memory is usually more confident than the file it contradicts.

---

## Precedence

Most tools do not publish a total ordering, and where they do it is often less decisive
in practice than these two heuristics:

- **Nearer wins.** A file closer to the work tends to beat one further away
- **Later wins.** Material later in the assembled context tends to beat earlier material

Neither is guaranteed. What matters for diagnosis is that **when neither file declares
precedence, the outcome is a property of assembly order rather than of intent.** Whoever
wrote the rules chose neither.

So when you find a Gate 3 conflict, check whether either side declares precedence before
reasoning about which should win. If neither does, that absence is part of the cause and
worth stating.

---

## What to establish before diagnosing

- Which tool, and which version
- Where the session was rooted
- Every file that auto-loads for that root, by path
- The global scope, retrieved and read, not assumed
- Whether the failure happened in the main session or inside a skill or subagent
- Rough total size of the loaded chain, if the chain is long
