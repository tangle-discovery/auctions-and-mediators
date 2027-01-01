# Simple auctions and honest mediators

Three results in algorithmic game theory by Drew Stone, with their proofs, the programs that check their numbers, and the records of the AI agents that found them.

**No person has reviewed the proofs.** AI agents found them and other AI agents tried to break them. If you find a mistake, please open an issue: that is the most useful thing you can do here.

## The results

**1. A simple auction that promises more than first-price auctions can** ([paper](papers/simple-auctions/main.pdf), [explained](https://drewstone.github.io/research/simple-auctions-every-equilibrium/)).
For every number *n* of bidders with private XOS values there is a randomized auction with short bids whose welfare is at least 1 − (1 − 1/n)^n of the optimum, minus any small *d*, at every approximate Bayes-Nash equilibrium. First-price auctions cannot promise that: for two bidders they can have an equilibrium below 73.35%, against 75%. For a fixed number of bidders no simple auction beats this number by a constant, unless payoffs are exponentially large. For submodular bidders another auction beats 1 − 1/e for every *n*, by only 10^−100.

**2. Honest mediators in large games** ([note](papers/honest-mediators/main.pdf), [explained](https://drewstone.github.io/research/honest-mediators-large-games/)).
For a fixed number of actions, a mediator that cannot verify any report can still make honesty an approximate equilibrium in every game where one player's influence *L* satisfies *L*√*n* → 0. That condition is exact. The note combines two known results, by Kearns, Pai, Rogers, Roth and Ullman (2015) and by Peng and Rubinstein (2024), and its error bound falls very slowly.

**3. Rounding algorithms become simple auctions with the same guarantee** ([paper](papers/rounding-to-auctions/main.pdf), [explained](https://drewstone.github.io/research/rounding-algorithms-to-simple-auctions/)).
A rounding algorithm settles the conflicts between bidders who ask for overlapping sets of items, so that each keeps a share *b* of what it asked for. If it looks only at the requests, at how often each bidder asks for each item on average, and at its own coins, it becomes a randomized auction with short bids. The auctioneer needs no knowledge of how values are distributed, only an upper bound on them, and every approximate Bayes-Nash equilibrium has welfare at least *b* times the optimum, minus any small *d*. Three uses:

- 13/17 of the optimum for two monotone submodular bidders who know each other's values.
- 3/4 for any number of XOS bidders, if for each item at most two of them can ever want it. The auctioneer need not know which two.
- (1 − e^−2)/2 = 43.2% for bidders who may value pairs of items more than the items alone (MPH-2). No simple auction can promise a larger share to every number of such bidders, unless payoffs are exponentially large.

Rounding inside auctions was known (Dütting, Kesselheim and Tardos), and so was a mechanism for public projects that does not use the prior (Choi and Kim). The constant 43.2% is known from matchings in random graphs. New, as far as we could find, is that short bids, no use of the prior and every approximate equilibrium go together without losing a constant factor.

## Check the numbers

Python 3.10 or newer; some programs also need NumPy or mpmath. Most run on their own, in a few minutes at most:

```
python3 checks/first-price/fpa_table_check.py
python3 checks/final-read/auction_fpa.py
python3 checks/rounding/main_theorem.py
```

Two need an input:

```
python3 checks/first-price/fpa_recheck.py 3                                          # number of bidders: 2, 3 or 4
python3 checks/first-price/fpa_scare_n3.py checks/first-price/fpa_simulate.py 20     # seconds to search
```

| Folder | What it checks |
|---|---|
| `checks/first-price` | the bad equilibria of first-price auctions for 2 to 5 bidders, in exact arithmetic, and the trend for large *n* |
| `checks/two-bidders` | the two-bidder example and the rounding behind 13/17 |
| `checks/final-read` | an independent recomputation by the last reader of papers 1 and 2: table, constants and the mediator's error bound |
| `checks/rounding` | paper 3: the constants of all three auctions, the lemma on bets, the payoff bounds, and the numbers for bidders with complements. Its [README](checks/rounding/README.md) lists the expected output |

## How it was found

`conversations/` holds the complete recordings of the agents behind all three papers: every line in its original order, with the commands, results, failed attempts, times and token counts. Private parts, other people's papers and the unreadable signatures of the thinking blocks are cut in place, and every cut is marked with its kind and length. [`conversations/INDEX.md`](conversations/INDEX.md) names every agent of papers 1 and 2, says what was left out and counts how much of each file is there; [`conversations/rounding/INDEX.md`](conversations/rounding/INDEX.md) does the same for paper 3. Most thinking had already been saved empty by the program.

## Open problems you can pick up

From papers 1 and 2:

1. A simple auction that guarantees 64% of the optimum for every number of submodular bidders with private values.
2. The same guarantee as in the paper with no outside money at all.
3. What first-price auctions really guarantee for two XOS bidders. It lies between 63.2% and 73.35%.
4. Two submodular bidders with private values: does any simple auction beat first-price auctions?
5. An honest mediator whose error falls like a power of *L*√*n*, for unlimited types. The known lower bound is *L*√*n*/128.

From paper 3:

6. New roundings that see only averages, for other kinds of values. Each one is an auction at once.
7. Two bidders who value pairs of items more: the best factor lies between 1/2 and 7/12. Where?
8. Groups of three or more items: close the gap between 31.1% and 31.7% for three, and the larger gaps after that.
9. What first-price auctions guarantee for bidders who value pairs more. The published bounds are 30.7% and 63.2%.
10. A test, with short bids, for more than averages. It would bring in roundings such as Feige's for subadditive values.
11. Bidders who pay only for what they receive.
12. A larger tolerance. For two bidders, ten items and a loss of 0.1, equilibrium means that nobody can gain more than about 2·10^−36.

## Licence

Programs: MIT. Papers, text and conversations: CC BY 4.0. Please cite the paper you use.
