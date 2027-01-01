# Simple auctions and honest mediators

Two results in algorithmic game theory by Drew Stone, with their proofs, the programs that check their numbers, and the records of the AI agents that found them.

**No person has reviewed the proofs.** AI agents found them and other AI agents tried to break them. If you find a mistake, please open an issue: that is the most useful thing you can do here.

## The results

**1. A simple auction that promises more than first-price auctions can** ([paper](papers/simple-auctions/main.pdf), [explained](https://drewstone.github.io/research/simple-auctions-every-equilibrium/)).
For every number *n* of bidders with private XOS values there is a randomized auction with short bids whose welfare is at least 1 − (1 − 1/n)^n of the optimum, minus any small *d*, at every approximate Bayes-Nash equilibrium. First-price auctions cannot promise that: for two bidders they can have an equilibrium below 73.35%, against 75%. For a fixed number of bidders no simple auction beats this number by a constant, unless payoffs are exponentially large. For submodular bidders another auction beats 1 − 1/e for every *n*, by only 10^−100.

**2. Honest mediators in large games** ([note](papers/honest-mediators/main.pdf), [explained](https://drewstone.github.io/research/honest-mediators-large-games/)).
For a fixed number of actions, a mediator that cannot verify any report can still make honesty an approximate equilibrium in every game where one player's influence *L* satisfies *L*√*n* → 0. That condition is exact. The note combines two known results, by Kearns, Pai, Rogers, Roth and Ullman (2015) and by Peng and Rubinstein (2024), and its error bound falls very slowly.

## Check the numbers

Python 3.10 or newer; some programs also need NumPy. Most run on their own, in under a minute each:

```
python3 checks/first-price/fpa_table_check.py
python3 checks/final-read/auction_fpa.py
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
| `checks/final-read` | an independent recomputation by the last reader: table, constants and the mediator's error bound |

## How it was found

`conversations/` holds the work of the agents step by step: what each was asked, what it ran, what the referees objected to, and what failed. Private messages and the agents' hidden reasoning are left out; `conversations/*/INDEX.md` counts what is missing from each file.

## Open problems you can pick up

1. A simple auction that guarantees 64% of the optimum for every number of submodular bidders with private values.
2. The same guarantee as in the paper with no outside money at all.
3. What first-price auctions really guarantee for two XOS bidders. It lies between 63.2% and 73.35%.
4. Two submodular bidders with private values: does any simple auction beat first-price auctions?
5. An honest mediator whose error falls like a power of *L*√*n*, for unlimited types. The known lower bound is *L*√*n*/128.

## Licence

Programs: MIT. Papers, text and conversations: CC BY 4.0. Please cite the paper you use.
