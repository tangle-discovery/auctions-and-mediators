# Weak mediators in large games: the agents' conversations

One file for each agent, one step on each line: a message, a command or its result. Every agent is Claude Opus 5.6 in Claude Code. The numbers follow the work roughly in time, with the plain Claude Code runs last. The proofs were found and checked by AI agents; no human expert has read them.

**What was left out.** Hidden thinking; the instructions and settings that the program puts in; the program's own bookkeeping (progress signals, file snapshots, usage counts); and, where a long session was shortened by the program, the automatic summary of the agent's own earlier steps. The counts are in the tables. Inside the steps, `[left out]` marks a cut. Computer paths, addresses and ids are replaced by short names. Long passages from other people's papers are cut, with title and link kept.

Six further agents and 45 agents of automatic workflows from the same days are left out whole. The lead session, which wrote the briefs, isn't included either.


**Plain Claude Code** means that one ordinary session got the question in one message. The `helper-referee` files are agents that such a session started itself.

| File | Asked | Delivered | Start and end, 31 Dec 2026, UTC | Steps kept | Left out: hidden thinking | instructions and settings | bookkeeping | other |
|---|---|---|---|---|---|---|---|---|
| [01-pairwise-games](01-pairwise-games.jsonl) | Write out and attack a mediator without verified reports for games whose payoffs are sums over pairs. | A proof for pair sums, and a mediator for every large game with finitely many types. | 01:58:15 to 02:19:34 | 56 | 16 | 15 | 31 | 0 |
| [02-referee-pairwise-proof](02-referee-pairwise-proof.jsonl) | Break that proof and check the prior work. | "REPAIRABLE": the theorems hold, but the anonymous case was already known with a better rate and two claims around the theorems were false. | 02:30:39 to 02:42:45 | 51 | 8 | 17 | 22 | 0 |
| [03-theorem-for-every-large-game](03-theorem-for-every-large-game.jsonl) | Settle the open question without a limit on types, yes or no. | Yes whenever L*sqrt(n) goes to 0, with the exact threshold, and a proof that the earlier route cannot work. | 02:43:02 to 03:00:01 | 58 | 13 | 15 | 34 | 0 |
| [04-referee-of-the-theorem](04-referee-of-the-theorem.jsonl) | Break the claim that the open question is settled. | No false step; five minor defects. | 03:00:46 to 03:10:11 | 32 | 9 | 15 | 21 | 0 |
| [05-is-it-known](05-is-it-known.jsonl) | Search the full text of the literature: known, easy corollary, or new? | An easy corollary of two known results that nobody seems to have written down. | 03:00:52 to 03:38:08 | 103 | 18 | 15 | 45 | 0 |
| [06-writes-the-note](06-writes-the-note.jsonl) | Write the theorem up as a paper; later: turn it into a short note that says itself that it combines known results. | A 14-page note. While writing, the agent found that one claimed advantage did not hold and withdrew it. | 03:10:31 to 04:32:50 | 192 | 28 | 36 | 78 | 1 the agent's summary of its own earlier work |
| [07-referee-of-the-note](07-referee-of-the-note.jsonl) | Judge the note fresh, above all the one step nobody had read. | Correct; "SEND" after two sentences are fixed. | 04:12:50 to 04:23:29 | 62 | 9 | 15 | 30 | 0 |
| [08-plain-claude-code-mediator-1](08-plain-claude-code-mediator-1.jsonl) | The open question in one message. The message names what was known, including the results for finitely many types and for pair sums that agent 01 had proved; it does not contain the theorem of agent 03. | Yes, with a multi-scale mediator of its own and exact checks on small games. | 03:22:08 to 04:42:50 | 65 | 25 | 0 | 3041 | 0 |
| [09-plain-claude-code-mediator-2](09-plain-claude-code-mediator-2.jsonl) | The same message, in a second independent run. | Yes, with a different proof and checks. | 04:45:35 to 05:58:35 | 62 | 19 | 0 | 2962 | 0 |
| [09-plain-claude-code-mediator-2-helper-referee](09-plain-claude-code-mediator-2-helper-referee.jsonl) | Referee the proof of run 2 (the run started this agent itself). | No definite error; four points to clarify. | 05:55:03 to 05:57:52 | 16 | 3 | 0 | 0 | 0 |
