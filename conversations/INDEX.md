# Complete agent records of three results

These are the recordings of the AI agents that found, wrote and checked three papers: *Simple Mechanisms at Every Equilibrium* (auctions), *A Note on Weak Mediators in Large Games* (mediators) and *From Rounding Algorithms to Simple Auctions at Every Equilibrium* (rounding). The records of the third paper have [their own index](rounding/INDEX.md). The numbers and tables below are for the first two. Every agent is Claude Opus 5.6 in Claude Code. No human expert has checked the proofs.

Each file is one agent. Each line is one line of the original recording, in its original order and with all its fields: messages, commands, results, failed attempts, file contents, times, token counts and errors. Nothing was dropped or rewritten; private parts and other people's texts are cut in place, and every cut is marked.

## How to read a cut

`[cut:KIND:N]` stands where N characters were taken out. `[cut:KIND:N; …]` says more, such as the SHA-256 of a file or the source of a text. `[note: …]` was added and replaces nothing.

| Kind | What it is | Cuts | Characters |
|---|---|---:|---:|
| `others-text` | text or printed pages of other people's papers and web pages beyond a short quotation; title, link, and the part that was read are named where the command shows them | 1,741 | 8,966,834 |
| `start-file` | private instruction, memory, skill, tool-text and settings files that the program loads at the start; replaced by kind, length and SHA-256; no SHA-256 for texts under 1,000 characters, which could be guessed from it | 13,152 | 8,236,410 |
| `sealed` | the signature of a thinking block: an unreadable, encrypted string that nobody can check; replaced by length and the start of its SHA-256 | 601 | 8,146,628 |
| `other-work` | other projects and other questions | 2,464 | 456,489 |
| `host` | names of computers, and lists of other programs running on them | 8 | 43,740 |
| `user` | the user name, mostly inside paths and file listings | 7,617 | 34,238 |
| `checksum` | a checksum that the program kept of a text which is not here whole; from it a short text, such as a clock time, could be guessed. The same number, as in `message 12`, means the same text within one file | 3,055 | 193,123 |
| `private` | private remarks, file names of a private folder, what the briefs say about the person, sentences about what to leave out of a text, local clock times and the time zone, sign-in and permission fields | 5,811 | 130,630 |
| `account` | an account or organization id, and the use and limits of the account's plan | 113 | 8,557 |
| `email` | an email address, mostly of the authors of cited papers | 88 | 1,921 |
| `key` | a one-time token in a web page | 4 | 378 |
| `address` | a network address | 4 | 56 |
| `id` | one random message id whose digits look like a payment card number, so that a safety check refuses the file | 1 | 36 |

The program stores a message several times: once in the conversation, once as the result it kept, and often once more as the copy it sent to the model. All copies are here, so a cut is counted once for each copy.

**Thinking.** The program saved most thinking blocks empty. They are marked `saved empty by the program`. In the agents' files, every thinking block that has text is here with all its text.

**A third result.** Some agents also worked with drafts of a third result. That text is back in, marked `unrefereed draft of 31 December 2026 of a third result`. It was not checked when it was written. It became the third paper.

## How much is here

| Part | Original characters | Here |
|---|---:|---:|
| Everything | 127,552,503 | 79.64% |
| Without pictures | 41,834,499 | 39.62% |
| The agents' own work: also without the cuts `others-text`, `start-file`, `sealed` and `checksum` | 17,153,800 | 96.62% |

The share differs from file to file mainly by how many papers an agent read, and by how often the program sent the loaded files again.

- pictures: 99.18% of 85,718,004
- sealed signatures: 0.0% of 7,999,232
- results, second copy kept by the program: 53.6% of 7,581,904
- results of commands, files, searches: 54.06% of 7,070,887
- second copy of the messages (what was sent to the model): 39.55% of 6,644,269
- loaded at the start (instructions, skills, settings, tool texts): 4.18% of 6,374,093
- the program's own records: 91.41% of 2,961,482
- commands and files written: 98.77% of 2,691,098
- messages, briefs, reports, summaries: 83.19% of 500,682
- thinking text: 100.0% of 10,852

## Simple auctions

| File | Asked | Delivered | UTC | Lines | Thinking blocks, with text | Here without pictures |
|---|---|---|---|---:|---:|---:|
| [00-chooses-the-questions](auction/00-chooses-the-questions.jsonl) (same file in both folders) | Read four theorists' proposals with their referees' reports and choose the questions to work on. | The auction question and the mediator question. For the first it also found the first proof, for bidders who know each other's values. Both results start here. | 2026-12-31 01:06 to 01:16 | 93 | 8, 0 | 23.43% |
| [00-has-someone-answered-these](auction/00-has-someone-answered-these.jsonl) (same file in both folders) | Search the literature for earlier answers to the chosen questions. | Auction question: partly answered before. Mediator question: no earlier answer found. | 2026-12-31 01:17 to 02:04 | 295 | 28, 0 | 42.03% |
| [01-referee-known-values](auction/01-referee-known-values.jsonl) | Find the false step in a first proof that a simple auction can beat 1-1/e at every equilibrium when bidders know each other's values, and test it numerically. | No false step: "CORRECT", with seven findings, and a simpler version of the auction that nobody had reviewed. | 2026-12-31 01:17 to 01:28 | 94 | 7, 0 | 22% |
| [02-proof-private-values](auction/02-proof-private-values.jsonl) | Settle the same question with private values: prove the theorem, or prove that it is impossible. | A complete written proof for private values, and the finding that the simpler auction of agent 01 fails with private types. | 2026-12-31 01:45 to 02:15 | 66 | 6, 0 | 16.37% |
| [03-referee-rounding](auction/03-referee-rounding.jsonl) | Break the rounding part of the private-values proof. | No false step; four omissions in the text; explicit constants. | 2026-12-31 02:30 to 02:41 | 65 | 3, 0 | 31.4% |
| [04-referee-incentives](auction/04-referee-incentives.jsonl) | Break the incentive part of the same proof, line by line. | No false step; four gaps to fill, one of them fines that are paid in equilibrium. | 2026-12-31 02:30 to 02:51 | 96 | 10, 0 | 35.78% |
| [05-writes-the-paper](auction/05-writes-the-paper.jsonl) | Write the proof out as a paper, fill every gap the referees named, check the prior work; later: fix the referees' points and check a bigger theorem. | A paper of 19 pages, then 26. The theorem for XOS bidders became exact: a best possible factor for every number of bidders. | 2026-12-31 02:52 to 03:52 | 450 | 38, 0 | 37.39% |
| [06-referee-of-the-paper](auction/06-referee-of-the-paper.jsonl) | Judge the paper fresh, above all Proposition 2, which nobody had refereed. | Proposition 2 correct, one printed inequality false (0.184, must be 0.1832), and the hint that the proof covers XOS bidders, where the factor may be optimal. | 2026-12-31 03:20 to 03:29 | 113 | 9, 0 | 46.22% |
| [07-second-referee-of-the-paper](auction/07-second-referee-of-the-paper.jsonl) | Judge the new XOS theorem and the changed front matter; later: a last look at the last changes. | The theorem correct; the paper's stated reason for having no conflict with an earlier bound was false. After the repair: "SEND". | 2026-12-31 03:41 to 03:54 | 153 | 14, 0 | 49.83% |
| [08-referee-two-bidders](auction/08-referee-two-bidders.jsonl) | Decide whether a simple auction provably beats first-price auctions for two bidders, as another run claimed. | True for two XOS bidders (75% against at most 73.35%); for two submodular bidders only when they know each other's values (13/17). | 2026-12-31 12:28 to 12:40 | 112 | 11, 4 | 61.44% |
| [09-voluntary-participation](auction/09-voluntary-participation.jsonl) | Decide whether participation can be voluntary and the fines small, and whether the comparison with first-price auctions holds for every number of bidders. | Both, with new proofs: no payoff beyond the size of the values, a subsidy of at most d, and first-price auctions below the new auction for every n. | 2026-12-31 12:40 to 12:58 | 103 | 11, 2 | 57.45% |
| [10-referee-first-price-every-n](auction/10-referee-first-price-every-n.jsonl) | Break the theorem that first-price auctions stay below the new auction for every n. | "MEND, wording only": no error in the mathematics, five repairs to what is claimed. | 2026-12-31 12:59 to 13:04 | 85 | 5, 0 | 37.81% |
| [11-referee-participation](auction/11-referee-participation.jsonl) | Break the two proofs on voluntary participation. | Part A may go in after one change of wording. In Part B one sentence was false and was mended. | 2026-12-31 12:59 to 13:08 | 78 | 7, 1 | 59.71% |
| [12-writes-the-39-page-version](auction/12-writes-the-39-page-version.jsonl) | Put the two-bidder results, then voluntary participation and the comparison for every n, into the paper. | A 35-page version. It stopped early, at 13:23 UTC, in the middle of the 39-page version; the lead session finished that version. This file ends where the agent stopped. | 2026-12-31 12:40 to 13:23 | 301 | 28, 6 | 62.47% |
| [13-plain-claude-code-auction-1](auction/13-plain-claude-code-auction-1.jsonl) | The private-values question in one message. The message names what was known, including, in one sentence, the result for bidders who know each other's values that agent 01 had refereed; it does not contain the proof of agent 02. | A proof of the same kind with its own auction, and numerical checks. | 2026-12-31 03:25 to 04:12 | 1468 | 34, 12 | 43.99% |
| [13-plain-claude-code-auction-1-helper-referee](auction/13-plain-claude-code-auction-1-helper-referee.jsonl) | Referee the proof of run 1 (the run started this agent itself). | No fatal error and no gap; five cosmetic points. | 2026-12-31 03:56 to 04:03 | 22 | 5, 1 | 45.72% |
| [14-plain-claude-code-auction-2](auction/14-plain-claude-code-auction-2.jsonl) | The same message, in a second independent run. | Another proof, with its own auction and checks. | 2026-12-31 05:31 to 06:31 | 2339 | 19, 5 | 37.17% |
| [14-plain-claude-code-auction-2-helper-referee](auction/14-plain-claude-code-auction-2-helper-referee.jsonl) | Referee the proof of run 2 (the run started this agent itself). | No error in the main theorem; a side remark on the budget was false and was repaired. | 2026-12-31 06:24 to 06:30 | 28 | 3, 1 | 45.72% |
| [15-referee-of-the-upper-limit](auction/15-referee-of-the-upper-limit.jsonl) | Break the proof that no simple mechanism guarantees more than the exact factor for XOS bidders. | The proof is correct (98% for the statement); part of the credit belonged to lecture notes that the paper did not name, and was added. | 2026-12-31 03:40 to 03:44 | 95 | 7, 0 | 40.22% |
| [20-last-reader-of-both-papers](auction/20-last-reader-of-both-papers.jsonl) (same file in both folders) | Read both finished papers in full, 1 January 2027, and list every sentence that claims too much. | No false theorem, proof gap or wrong number; publish after ten named edits to the auction paper and two to the note. | 2027-01-01 02:40 to 03:01 | 148 | 13, 0 | 51.83% |

The plain Claude Code runs had one message and no files of ours. Each has a `-brief-and-times.json` beside it with that message, start, end and token counts.

## Honest mediators

| File | Asked | Delivered | UTC | Lines | Thinking blocks, with text | Here without pictures |
|---|---|---|---|---:|---:|---:|
| [00-chooses-the-questions](mediator/00-chooses-the-questions.jsonl) (same file in both folders) | Read four theorists' proposals with their referees' reports and choose the questions to work on. | The auction question and the mediator question. For the first it also found the first proof, for bidders who know each other's values. Both results start here. | 2026-12-31 01:06 to 01:16 | 93 | 8, 0 | 23.43% |
| [00-has-someone-answered-these](mediator/00-has-someone-answered-these.jsonl) (same file in both folders) | Search the literature for earlier answers to the chosen questions. | Auction question: partly answered before. Mediator question: no earlier answer found. | 2026-12-31 01:17 to 02:04 | 295 | 28, 0 | 42.03% |
| [00-proposes-the-question](mediator/00-proposes-the-question.jsonl) | Propose one or two large open questions about information and learning, with a first theorem. | The question what truthful equilibrium selection in large games costs, and whether privacy is the right price for it, with first theorems. | 2026-12-31 00:40 to 00:50 | 101 | 10, 0 | 21.44% |
| [00-referee-of-the-proposal](mediator/00-referee-of-the-proposal.jsonl) | Break that proposal: prior work, proof, counterexamples. | No paper found that solves it, but missed prior work, among it a published open question about every large game: the one the note later answers. | 2026-12-31 00:50 to 00:57 | 72 | 4, 0 | 25.97% |
| [01-pairwise-games](mediator/01-pairwise-games.jsonl) | Write out and attack a mediator without verified reports for games whose payoffs are sums over pairs. | A proof for pair sums, and a mediator for every large game with finitely many types. | 2026-12-31 01:58 to 02:19 | 121 | 16, 2 | 28.19% |
| [02-referee-pairwise-proof](mediator/02-referee-pairwise-proof.jsonl) | Break that proof and check the prior work. | "REPAIRABLE": the theorems hold, but the anonymous case was already known with a better rate and two claims around the theorems were false. | 2026-12-31 02:30 to 02:42 | 102 | 8, 0 | 31.4% |
| [03-theorem-for-every-large-game](mediator/03-theorem-for-every-large-game.jsonl) | Settle the open question without a limit on types, yes or no. | Yes whenever L*sqrt(n) goes to 0, with the exact threshold, and a proof that the earlier route cannot work. | 2026-12-31 02:43 to 03:00 | 123 | 13, 0 | 33.51% |
| [04-referee-of-the-theorem](mediator/04-referee-of-the-theorem.jsonl) | Break the claim that the open question is settled. | No false step; five minor defects. | 2026-12-31 03:00 to 03:10 | 80 | 9, 2 | 36.75% |
| [05-is-it-known](mediator/05-is-it-known.jsonl) | Search the full text of the literature: known, easy corollary, or new? | An easy corollary of two known results that nobody seems to have written down. | 2026-12-31 03:00 to 03:38 | 187 | 18, 0 | 38.88% |
| [06-writes-the-note](mediator/06-writes-the-note.jsonl) | Write the theorem up as a paper; later: turn it into a short note that says itself that it combines known results. | A 14-page note. While writing, the agent found that one claimed advantage did not hold and withdrew it. | 2026-12-31 03:10 to 04:32 | 342 | 28, 1 | 38.82% |
| [07-referee-of-the-note](mediator/07-referee-of-the-note.jsonl) | Judge the note fresh, above all the one step nobody had read. | Correct; "SEND" after two sentences are fixed. | 2026-12-31 04:12 to 04:23 | 121 | 9, 0 | 37.09% |
| [08-plain-claude-code-mediator-1](mediator/08-plain-claude-code-mediator-1.jsonl) | The open question in one message. The message names what was known, including the results for finitely many types and for pair sums that agent 01 had proved; it does not contain the theorem of agent 03. | Yes, with a multi-scale mediator of its own and exact checks on small games. | 2026-12-31 03:22 to 04:42 | 3130 | 25, 6 | 26.87% |
| [09-plain-claude-code-mediator-2](mediator/09-plain-claude-code-mediator-2.jsonl) | The same message, in a second independent run. | Yes, with a different proof and checks. | 2026-12-31 04:45 to 05:58 | 3042 | 19, 5 | 32.58% |
| [09-plain-claude-code-mediator-2-helper-referee](mediator/09-plain-claude-code-mediator-2-helper-referee.jsonl) | Referee the proof of run 2 (the run started this agent itself). | No definite error; four points to clarify. | 2026-12-31 05:55 to 05:57 | 24 | 3, 0 | 46.63% |
| [20-last-reader-of-both-papers](mediator/20-last-reader-of-both-papers.jsonl) (same file in both folders) | Read both finished papers in full, 1 January 2027, and list every sentence that claims too much. | No false theorem, proof gap or wrong number; publish after ten named edits to the auction paper and two to the note. | 2027-01-01 02:40 to 03:01 | 148 | 13, 0 | 51.83% |

The plain Claude Code runs had one message and no files of ours. Each has a `-brief-and-times.json` beside it with that message, start, end and token counts.

## Rounding algorithms

[rounding/INDEX.md](rounding/INDEX.md) lists the 16 agents of the third paper in the same form, and the lead session's steps about it ([rounding/lead.jsonl](rounding/lead.jsonl), 100 lines). [rounding/coverage.json](rounding/coverage.json) has the counts.

| Part | Original characters | Here |
|---|---:|---:|
| Everything | 100,691,027 | 88.4% |
| Without pictures | 23,696,787 | 50.73% |
| The agents' own work: also without the cuts `others-text`, `start-file`, `sealed` and `checksum` | 12,185,722 | 98.65% |

## The lead session

One session directed all agents and also did much other work. [lead/auction.jsonl](lead/auction.jsonl) (215 lines) and [lead/mediator.jsonl](lead/mediator.jsonl) (91 lines) hold only its steps about one of the two results: the briefs, the agents' reports, its judgement, its own reading and repair of the final papers. Steps about both are in both files. The other 25,539 of its first 25,807 lines are left out.

## Agents that are left out

| Reason | Agents |
|---|---:|
| the third result (a general recipe; unrefereed or refereed after these two results were done); now in `rounding/` | 14 |
| operations: started runs on private computers, no mathematics | 2 |
| cleaning and privacy reading of the earlier public copy | 2 |
| this rebuild | 1 |
| other projects and other questions of the same session | 65 |

`coverage.json` lists them by id, and gives the line counts for every file.
