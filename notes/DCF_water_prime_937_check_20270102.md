# Checking the Project doc "Water prime 937.txt"

**Author:** Gary NOMEREMORTAL Mason (checks by Claude) · 2 Jan 2027 · development, **not graded**. The doc is Grok-origin (untrusted). Script and output: `notes/dev_937_20270102/`. Every position claim re-run from exact long division (and pi at 1,300 digits).

## Arithmetic claims: all true
| Claim | Result |
|---|---|
| 1/127: period 42, sum 189 | True; 189 = 9 x 42 / 2 is forced, and is the same for 1/49 |
| 937 at 40-42, 401 at 6-8, 314 at 14-16 | True. Position sums 123, 21, 45; total 189 |
| 5s at 9, 27, 32, 37 (sum 105) | True |
| 127 is the first denominator containing 937, 401 and 314 | True (each also appears in later denominators, e.g. 129, 167, 181) |
| 1/9697: period 9696; 937 at 916, 401 at 131, 314 at 1313 | True |
| "67" occurs 97 times in one period of 1/9697 | True (expected 96.96) |
| 1/71: period 35, sum 126, 112 at 18, 5s at 7, 14, 16, 25 | True |
| 127 is the 31st prime; T(31) = 496; T(127) = 8128 | True |
| 1/59: "66" at 56, "33" at 27 | True |
| Pi: 5 at digits 1170 and 1202; the 33 digits sum to 127; 401 first at 1197 | True |

## Wrong statement
- The doc says "496 is the 127th prime". **False:** the 127th prime is 709 and the 496th prime is 3541. The true link is that **127 is the 31st prime and 496 = T(31)**.

## Chance checks
- **123 + 21 + 45 = 189:** equals S(1/127) only because 3 x (40 + 6 + 14) + 9 = 189; the period sum itself is forced. For random start positions in 1..42, a total of 60 happens with probability 0.0176, and the three strings were chosen after the fact from many framework numbers, so with a few dozen candidate triples this is not significant.
- **All three first occur at 127:** 127 holds the first occurrence of 25 of the 1,000 three-digit strings. Three random strings share one first denominator with probability 0.00077, and all three at 127 specifically about 1.6e-5. That looks rare, but 937, 401 and 314 were picked from a set of framework numbers, so the honest reading is "a possibly interesting coincidence, selection effect not ruled out". A blind test would need the triple fixed in advance.
- **97 occurrences of "67":** 97 against 96.96 expected; the doc itself calls it statistically random.
- **937 as "water prime":** 937 is prime and is the 159th prime; nothing in the checks ties it to water.
- **Physical claims (anyons, 47 Hz neurons, Device #1, LSPR, microtubules):** not checkable here and are not supported by the arithmetic. The doc's "fidelity 1.000" simulation results are Grok-reported and unverified; quarantine.

## Summary
All of the doc's arithmetic holds, except that 496 is not the 127th prime. The position-sum and shared-first-denominator patterns are the only mildly unusual items, and both carry a selection effect.

## Potential leads for future research
- **[Blind first-denominator test]** Freeze a list of framework strings before looking, then test whether they first occur in a single small denominator more often than random strings do.
- **[127 as a host]** Tabulate which strings have 127 as first denominator (25 of them) and compare with neighbours 109, 113, 131.
- **[Quarantine]** Tag the anyon, firmware and neuronal sections of this doc as unverified physical claims.
