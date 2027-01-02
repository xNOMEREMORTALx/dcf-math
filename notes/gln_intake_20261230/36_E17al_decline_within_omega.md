# 36 — E17al: the decline is present inside every prime-factor class
*Gary NOMEREMORTAL Mason · DCF · 1 Jan 2027 · development, not graded, record unchanged*

Non-complementary cases with n ∣ (q^c−1)/(q+1), bases 2–16, a ≤ 6, classified by ω(n) = number of distinct prime factors (ω = 1 cannot occur: a prime n that is non-complementary has odd c). Share = T = 0.

| n range | ω=2 cases | ω=2 share | ω=3 cases | ω=3 share | ω≥4 cases | ω≥4 share | fraction of cases with ω=2 |
|---|---|---|---|---|---|---|---|
| 1000–1999 | 5391 | 0.283 | 2917 | 0.370 | 255 | 0.451 | 0.63 |
| 2000–2999 | 5376 | 0.224 | 3544 | 0.336 | 406 | 0.397 | 0.58 |
| 3000–3999 | 5640 | 0.220 | 3721 | 0.313 | 499 | 0.367 | 0.57 |
| 4000–4999 | 5742 | 0.207 | 3784 | 0.278 | 672 | 0.353 | 0.56 |
| 5000–5999 | 5440 | 0.184 | 4136 | 0.261 | 619 | 0.357 | 0.53 |
| 6000–6999 | 5417 | 0.196 | 4330 | 0.260 | 727 | 0.311 | 0.52 |

**Reading.**
- Higher ω vanishes more often (ω = 4: 0.31–0.45 against ω = 2: 0.18–0.28), as in note 29.
- **Every ω class declines with n** (ω = 2: 0.283 → 0.196; ω = 3: 0.370 → 0.260; ω ≥ 4: 0.451 → 0.311), so the decline is not a shift in the mix of prime-factor counts. In fact the mix moves the other way (fraction of ω = 2 falls from 0.63 to 0.52), which would *raise* the aggregate; the within-class decline is therefore larger than the aggregate one.
- The ω = 2 class is mostly n = p·r with two large primes. A two-prime n has the fewest structural options (the ℤ/2 sign vector over two prime powers is (+,−) or (−,+); both cannot be −), so there the vanishing must come from a single CRT pairing and its decline with n is the cleanest place to look for the mechanism.

## Summary
The decline of the vanishing share with n is present inside each prime-factor-count class (ω = 2, 3, ≥ 4), so neither the c-spread (note 35) nor the mix of ω explains it. The next place to look is n = p·r (ω = 2), where the CRT structure is simplest.

## Potential leads for future research
- **[E17am n = p·r analysis]** for n = p·r with x ≡ −1 mod p, +1 mod r, write T as a sum over the CRT pairing and derive the vanishing condition exactly; test the predicted share against the ω = 2 column (0.283 → 0.196).
- **[E17ak Blind round]** n = 7001–9000, predicted share in [0.25, 0.29] and below 0.2954 — **round number must now be L4341** (L4329, L4333, L4337 are used in dcf-genefinder by another session).
- **[E17z / E17s]** 2∥n case; split structure.
- **[Check]** gln status page could not be re-fetched this session (address refused); last known 30 Dec 13:28 UTC: 2 checks inconclusive, 0 rejected.
