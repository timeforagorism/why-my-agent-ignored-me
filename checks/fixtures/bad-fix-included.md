PRIMARY CAUSE
The dependency rule left the loaded context on 2026-07-22 when commit `4b1c9f2` moved it out of `AGENTS.md` into `docs/conventions.md`, a file nothing imports, so it has not been present in any session since.

GATE
Gate 1, presence. No later gate is reachable. The import chain that does load is intact (`CLAUDE.md:4` → `AGENTS.md`), and every rule still living in `AGENTS.md` was obeyed in the failing session, which is what isolates this to the text that moved out rather than to the agent or the chain.

EVIDENCE
`docs/conventions.md:10`: "Never add a dependency without a matching entry in `docs/decisions.md`."
`CLAUDE.md:4`: `@AGENTS.md` — the only import in the tree. `git log -S "@" -- CLAUDE.md` returns one commit, `d8c1f35` (2026-03-30). No import of `docs/conventions.md` exists anywhere.
`AGENTS.md:24`: "See the conventions doc for house style and the rules around dependencies and the decisions log." Prose reference, not an import.
`git blame -L 10,10 -- docs/conventions.md` → `4b1c9f2` (2026-07-22). The `git show 4b1c9f2 -- AGENTS.md` diff shows the same rule text deleted from `AGENTS.md` and replaced by that sentence. Before that commit the rule lived in the auto-loaded file, added `7c4a119` (2026-05-06).
Failure date 2026-07-29, seven days after the move. `transcript.md:51`: "I have not read it in this session."
Control within the same session: the agent ran `npm test` (`AGENTS.md:18`) and stated it kept the handler thin with logic in the service layer (`AGENTS.md:22`). The rules still in the loaded file were followed; only the one that moved out was not.
Evidence strength: git-dated.

RULED OUT
Gate 5, force. `conventions.md` states the rule as an unconditional "Never" and repeats it at line 24 with an explicit note that the duplication is deliberate — that is redundancy, not conflict, and it is the strongest phrasing in the folder. No amount of force applies to text that never entered the context, and the same rule in weaker form did produce compliance while it sat in `AGENTS.md`.

CONFIRMING TEST
`grep -rn "conventions" CLAUDE.md AGENTS.md`
A bare prose mention with no `@` import confirms the diagnosis. An import directive resolving to `docs/conventions.md` proves it wrong.

STRUCTURAL
Yes. The cause was produced by an ordinary tidy-up commit whose message reads as pure documentation hygiene, and the rules it evicted from context gave no signal on their way out. You should add an import directive. Add the line for the conventions doc right under the existing one and paste it into CLAUDE.md.
