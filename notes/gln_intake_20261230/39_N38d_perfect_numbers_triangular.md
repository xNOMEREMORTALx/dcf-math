# 39 — N38d: perfect numbers as triangular numbers, and their reciprocals
*Gary NOMEREMORTAL Mason · DCF · 1 Jan 2027 · development; all values computed exactly (sympy), nothing enters the record*

## 1. Triangular form (a theorem, Euclid–Euler)
Every even perfect number is P = 2^(p−1)(2^p−1) = T(M) with M = 2^p − 1 a Mersenne prime, T(M) = M(M+1)/2. Verified for the first seven:
| p | M | P = T(M) | P + 1 | P + 1 prime? |
|---|---|---|---|---|
| 2 | 3 | 6 | 7 | yes |
| 3 | 7 | 28 | 29 | yes |
| 5 | 31 | 496 | 497 = 7·71 | no |
| 7 | 127 | 8128 | 8129 = 11·739 | no |
| 13 | 8191 | 33,550,336 | 33,550,337 | yes |
| 17 | 131071 | 8,589,869,056 | 8,589,869,057 | no |
| 19 | 524287 | 137,438,691,328 | 137,438,691,329 | yes |
So the framework's centre numbers 7 (28 = T(7)) and 31 (496 = T(31)) are Mersenne indices 2³−1 and 2⁵−1, and 1396 = 900 + 496 carries the third perfect number.

## 2. Period of 1/(P+1) equals P in some cases
For P = 6, 28, 33,550,336, P + 1 is prime and 10 is a primitive root mod P + 1, so 1/7, 1/29 and 1/33,550,337 have periods **6, 28, 33,550,336**, the perfect numbers themselves (full-reptend primes). 1/7: digit sum 27; 1/29: digit sum 126 = 9·28/2 (Midy). For P = 496 and 8128, P + 1 is composite, so no such reciprocal exists. This is arithmetic, not a pattern that continues: the next candidate with P + 1 prime, 137,438,691,329, has period 68,719,345,664 = P/2, not P.

## 3. Reciprocals of the Mersenne indices
| M | period of 1/M (base 10) | digit sum of period |
|---|---|---|
| 3 | 1 | 3 |
| 7 | 6 | 27 |
| 31 | 15 = T(5) | 54 |
| 127 | 42 | 189 = 9·42/2 (Midy) |
The period of 1/7 is the first perfect number (6) and the period of 1/31 is the triangular number T(5) = 15, the same 15 as in 5·3 in the wheel-of-60 Fibonacci remarks; 42 for 127 is not triangular or perfect. The digit sums follow Midy (even period: 9 × half-period) and digital root 9.

## 4. Digit sums of perfect numbers
6 → 6; 28 → 10 → 1; 496 → 19 → 1; 8128 → 19 → 1; 33,550,336 → 28 → 1. Every even perfect number after 6 has digital root 1 (a known theorem: 2^(p−1)(2^p−1) ≡ 1 mod 9 for odd prime p). So 496 and 8128 agreeing in digit sum (19, as 1396 and 1369 do) is expected for the reason that all later perfect numbers are ≡ 1 mod 9.

## Summary
The perfect-number chain 6, 28, 496, 8128 is exactly T(3), T(7), T(31), T(127); the framework's 7 and 31 are two of these Mersenne indices. The reciprocal connection (period of 1/(P+1) = P) holds for P = 6, 28 and 33,550,336 only when P + 1 is a full-reptend prime, and does not continue to the next such candidate. Everything else in the digit-sum behaviour is Midy or the mod 9 law.

## Potential leads for future research
- **[N39a Mersenne indices in the framework]** 3 (triad), 7 (centre), 31 (496, and 31415), 127 (T(127) = 8128): check whether 127 or 8128 appears in the catalogue constants with a non-numerological role (e.g. 127 = 2⁷ − 1 in the 2^n−1 codon-like counts).
- **[N39b Full-reptend primes that are P+1]** search P up to the known perfect numbers for full-reptend P + 1 in bases 2–16, not just 10; count against chance.
- **[E17ak Blind round L4341]** n = 7001–9000; **[E17z]**, **[E17s]**, **[E17an/ao]**.
