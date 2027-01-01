# Programs for "From Rounding Algorithms to Simple Auctions at Every Equilibrium"

These programs check numbers and single steps. None of them computes the equilibria of an auction: that every equilibrium is good rests on the proofs in the paper.

Python 3.10 or newer. Only `time_rule_interval.py` needs packages: `numpy` and `mpmath`. Run each from this folder; the output should match the `.out` file beside it. On a free machine each takes from a few seconds to a few minutes.

| Program | What it checks | Arithmetic | What you should see |
|---|---|---|---|
| `main_theorem.py` | Theorems 2 and 19: every inequality between the constants, for 2560 and 640 choices of the parameters. Lemma 18 (bets) on 265 small linear programs. The payoff bounds of the first auction on 6000 profiles of bids. Example 21 | exact fractions | `failed 0` twice, utilities between -2.730 and 3.625, last line `all checks passed` |
| `fee_constants.py` | Theorem 7: the constants for 640 choices of the parameters, step (f2) of the proof on random tables, and the numbers in Examples 9 and 10 | exact fractions; decimals for the random tables and the examples | `no violation, largest loss 0.345 d`, then 0.6830, 0.0162 and 0.7311 |
| `time_rule.py` | Proposition 14: the eight inequalities behind 0.4323, the starred entries of Table 1, and a random search for a violation of Lemma 13 | double precision | eight lines `A.` below 0.14850, eight lines `B.` ending in `ok`, smallest slack about -1.6e-16, which is rounding |
| `time_rule_interval.py` | the same eight inequalities again, and a second certificate for the starred entries | interval arithmetic for 0.4323; double precision with an allowance for the rest | eight positive margins, the smallest 0.00401; eight lines ending in `True` |
| `constants_second_reader.py` | the constants of Theorems 2, 7 and 19, with each error term rebuilt from the steps of the proof | exact fractions | `696 triples; worst bracket/d: Thm7 0.3452 Thm19 0.2385 Thm2 0.2308`; the proofs need less than 0.5 |
| `numbers_second_reader.py` | Lemma 4, the examples, Table 1, the limits for two bidders, the coefficients behind 13/17, and the limit on roundings by trying every allocation in four small cases | exact fractions and decimals | `13/17 slack 0`, `OPT of the half example 1`, and four lines `cap` with a true inequality |
| `payoffs_main.py` | the auction of Theorem 2, written again from the text: 6000 profiles of bids, payoffs, money from outside, and which part of a bid affects what | exact fractions | utilities between -2.685 and 3.582, outside money at most 0.25 d |
| `payoffs_one_request.py` | the same for the auction of Theorem 19 | exact fractions | lowest utility -0.9926, outside money 0.0625 d |

Run one like this:

```
python3 main_theorem.py
```

The first three programs came with the proofs. The fourth referee wrote the two `payoffs_` programs, and the eighth wrote `time_rule_interval.py`, `constants_second_reader.py` and `numbers_second_reader.py`. All authors and referees here are AI agents.

`PRINTED` in `time_rule.py` and `pr` in `time_rule_interval.py` hold the entries of Table 1. To test a better bound, change them.
