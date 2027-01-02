# Complete agent records of paper 3

These are the recordings of the AI agents behind *From Rounding Algorithms to Simple Auctions at Every Equilibrium*. Every agent is Claude Opus 5.6 in Claude Code. No human expert has checked the proofs.

Each file is one agent. Each line is one line of the original recording, in its original order and with all its fields: messages, commands, results, failed attempts, file contents, times, token counts and errors. Nothing was dropped or rewritten; private parts and other people's texts are cut in place, and every cut is marked.

## How to read a cut

`[cut:KIND:N]` stands where N characters were taken out. `[cut:KIND:N; …]` says more, such as the SHA-256 of a file or the source of a text. `[note: …]` was added and replaces nothing.

| Kind | What it is | Cuts | Characters |
|---|---|---:|---:|
| `start-file` | private instruction, memory, skill, tool-text and settings files that the program loads at the start, and the standard messages the program itself adds later (reminders, notices); files are replaced by kind, length and SHA-256; no SHA-256 for texts under 1,000 characters, which could be guessed from it | 7,216 | 4,464,910 |
| `sealed` | the signature of a thinking block: an unreadable, encrypted string that nobody can check; replaced by length and the start of its SHA-256 | 326 | 3,724,424 |
| `others-text` | text of other people's papers and web pages beyond a short quotation; title, link, and the part that was read are named where the command shows them | 869 | 3,255,337 |
| `other-work` | other projects and other questions | 372 | 50,575 |
| `host` | names of computers, and a list of other programs running on them | 8 | 32,026 |
| `user` | the user name, mostly inside paths and file listings | 5,502 | 22,008 |
| `account` | an account or organization id, the use and limits of the account's plan, the list price of a run, and session settings printed by a command | 138 | 8,374 |
| `checksum` | a checksum that the program kept of a text which is not here whole; from it a short text, such as a clock time, could be guessed. The same number, as in `message 12`, means the same text within one file | 1,969 | 125,453 |
| `private` | private remarks, file names of a private folder, what the briefs say about the person, sentences about what to leave out of a text, local clock times and the time zone, sign-in and permission fields | 3,445 | 63,398 |
| `email` | an email address, mostly of the authors of cited papers | 29 | 816 |

The program stores a message several times: once in the conversation, once as the result it kept, and often once more as the copy it sent to the model. All copies are here, so a cut is counted once for each copy.

**Thinking.** The program saved most thinking blocks empty. They are marked `saved empty by the program`. Every one of the 20 thinking blocks of the agents that have text is here with all its text, and so are the three in the steps of the lead session.

**Results that are not in the paper.** Agents tried more than the paper claims. Files 01, 03, 05, 06, 07, 08, 10 and 11 and the lead session contain a gain of 10⁻⁷ over 1 − 1/e for any number of submodular bidders who know each other's values. A referee found no gap in it and sketched a way to about 6 × 10⁻⁵, which nobody checked. The paper claims neither, and no person has checked either. Every line that names one of the two numbers carries `[note: not claimed by the paper, unchecked]`.

## How much is here

| Part | Original characters | Here |
|---|---:|---:|
| Everything | 100,691,027 | 88.4% |
| Without pictures | 23,696,787 | 50.73% |
| The agents' own work: also without the cuts `others-text`, `start-file`, `sealed` and `checksum` | 12,185,722 | 98.65% |

Of 5,560 lines, 3,359 are unchanged and 2,201 have marked cuts or notes.

- pictures: 100.0% of 76,994,240
- results, second copy kept by the program: 71.08% of 4,917,459
- second copy of the messages (what was sent to the model): 54.76% of 4,176,012
- results of commands, files, searches: 69.75% of 4,117,224
- sealed signatures: 0.0% of 3,689,736
- loaded at the start (instructions, skills, settings, tool texts): 3.08% of 3,328,986
- commands and files written: 99.77% of 1,811,237
- the program's own records: 87.82% of 1,456,745
- messages, briefs, reports, summaries: 89.26% of 194,822
- thinking text: 100.0% of 4,566

## The agents

Times are UTC, from 31 December 2026 to 1 January 2027.

| File | Asked | Delivered | UTC | Lines | Thinking blocks, with text | Here without pictures |
|---|---|---|---|---:|---:|---:|
| [01-plain-claude-code-recipe-1](01-plain-claude-code-recipe-1.jsonl) | **Plain Claude Code, run 1: the author of the first proof.** Settle whether every rounding that looks only at average requests becomes a simple auction. One message, no helpers. | A first proof of the recipe, with 13/17 for two submodular bidders who know each other's values. Participation was compulsory. | 12-31 04:42 to 12-31 05:29 | 1959 | 24, 7 | 37.59% |
| [02-plain-claude-code-recipe-2](02-plain-claude-code-recipe-2.jsonl) | **Plain Claude Code, run 2: the author of the second proof.** The same message, in a separate run. | A second proof with a different auction, and the limit for roundings of this kind. | 12-31 05:58 to 12-31 06:45 | 1454 | 31, 10 | 50.19% |
| [02-plain-claude-code-recipe-2-helper-referee](02-plain-claude-code-recipe-2-helper-referee.jsonl) | **Run 2's own referee.** Referee the document of run 2 (the run started this agent itself). | Ten points, one of them a false side claim. | 12-31 06:39 to 12-31 06:43 | 18 | 4, 1 | 46.28% |
| [03-referee-of-the-first-proof](03-referee-of-the-first-proof.jsonl) | **Referee of the first proof.** Break the theorem and its proof. | Correct after repairs to its statement, not its proof: participation was compulsory and fines were huge. | 01-01 02:39 to 01-01 02:47 | 53 | 5, 0 | 44.52% |
| [04-referee-of-the-second-proof](04-referee-of-the-second-proof.jsonl) | **Referee of the second proof.** Break the second proof. | No gap found (96%). Participation is not voluntary there either. | 01-01 02:39 to 01-01 02:47 | 50 | 4, 0 | 37.65% |
| [05-referee-known-values-and-13-17](05-referee-known-values-and-13-17.jsonl) | **Referee of the results for known values.** Break the results for bidders who know each other's values. | No fatal gap. 13/17 is right and exactly tight for that rounding. A wording about deterministic auctions was too strong. | 01-01 02:39 to 01-01 02:56 | 112 | 11, 0 | 32.58% |
| [06-is-it-known](06-is-it-known.jsonl) | **Is it known?.** Search for the result in print, and say if experts would call it a corollary. | No paper found that states or implies it; the nearest is Dütting, Kesselheim and Tardos. 88% that it is unpublished. | 01-01 02:39 to 01-01 02:55 | 315 | 22, 0 | 41.2% |
| [07-voluntary-participation](07-voluntary-participation.jsonl) | **Voluntary participation.** Prove or refute a version in which bidders may stay out and payoffs stay small. | The full target holds, in two versions. | 01-01 02:48 to 01-01 03:07 | 117 | 13, 0 | 53.71% |
| [08-complements-and-few-rivals](08-complements-and-few-rivals.jsonl) | **Complements and few rivals.** What does the recipe give bidders who want combinations? | 43.23% for valuations of pairs, as a better promise and not as a win over first-price auctions; 75% for XOS bidders if only two want each item. | 01-01 02:55 to 01-01 03:17 | 162 | 14, 0 | 38.19% |
| [09-referee-voluntary-participation](09-referee-voluntary-participation.jsonl) | **Referee of voluntary participation.** Break the proof with voluntary participation. | No fatal gap (96%). One side remark was false and was taken out. | 01-01 03:08 to 01-01 03:17 | 85 | 8, 0 | 55.47% |
| [10-referee-two-uses](10-referee-two-uses.jsonl) | **Referee of the two uses.** Break the results on complements and few rivals. | No fatal gap. One published number had been copied wrongly. It also found stronger statements. | 01-01 03:18 to 01-01 03:27 | 137 | 9, 0 | 50.33% |
| [11-writes-the-paper](11-writes-the-paper.jsonl) | **Writes the paper.** Write the paper with only what the referees confirmed. | 28 pages. | 01-01 03:18 to 01-01 04:22 | 423 | 36, 0 | 65.75% |
| [12-referee-of-the-limits](12-referee-of-the-limits.jsonl) | **Referee of the limits.** Break the stronger statements of the referee before. | The limit for every rounding is correct; the limit for every simple auction and the third statement are correct after repairs. | 01-01 03:27 to 01-01 03:36 | 122 | 8, 0 | 57.81% |
| [13-referee-one-auction-for-few-rivals](13-referee-one-auction-for-few-rivals.jsonl) | **Referee of one auction for few rivals.** Break the theorem that one auction works without knowing who wants what. | No fatal gap (97%). Also an example that shows why the fee is needed. | 01-01 03:36 to 01-01 03:48 | 124 | 9, 2 | 62.8% |
| [14-last-referee-of-the-paper](14-last-referee-of-the-paper.jsonl) | **Last referee of the paper.** Read the whole paper and name every edit. | Publish after 17 named edits. No gap and no wrong constant; four missing credits and two false side remarks. | 01-01 04:22 to 01-01 04:48 | 185 | 21, 0 | 55.26% |
| [15-last-edits-checks-and-release](15-last-edits-checks-and-release.jsonl) | **Last edits, programs and release.** Apply the edits, run the checking programs, prepare the release. | All 17 edits are in, 29 pages, and all eight programs passed. | 01-01 04:48 to 01-01 05:27 | 244 | 21, 0 | 66.03% |

The two plain Claude Code runs had one message and no files of ours. Each has a `-brief-and-times.json` beside it with that message, start, end and token counts.

Two agents in the folder of paper 1 also worked with run 1's document: `08-referee-two-bidders` and `09-voluntary-participation`.

## The lead session

One session directed all agents and also did much other work. [lead.jsonl](lead.jsonl) (100 lines) holds only its steps about this paper: the briefs, the agents' reports, its judgement, its reading of the finished paper. The other 29,900 of its first 30,000 lines are left out.

## Agents that are left out

| Reason | Agents |
|---|---:|
| other questions and other work | 5 |
| cleaning and privacy reading of the earlier public copies | 3 |
| this rebuild | 1 |

`coverage.json` lists them by id, and gives the line counts for every file.
