# Which Fibonacci numbers can be a stacking denominator? (and why 1/233 is not)

**Author:** Gary NOMEREMORTAL Mason (analysis by Claude) · 2 Jan 2027 · development, **not graded**. Script and output: `notes/dev_fibden_20270102/`.

## Result
In base b, 1/(b²−b−1) = Σ F_k / b^(k+1) (Fibonacci stacking; checked exactly in base 10, error 1.8e-49 after 59 terms). The companion 1/(b²+b−1) stacks the alternating form. So a Fibonacci number N can be "encoded" this way only if N = b²−b−1 or b²+b−1, i.e. if **4N + 5 is a perfect square**.

Searching F_1..F_89 (exact integers):

| Form | Fibonacci numbers hit | Base |
|---|---|---|
| b² − b − 1 | 5 = F5, 55 = F10, **89 = F11** | 3, 8, **10** |
| b² + b − 1 | 5 = F5, 55 = F10, 89 = F11 | 2, 7, 9 |

- **233 = F13 is not a stacking denominator in any base:** 4·233 + 5 = 937 is not a square.
- **Why 89 works in base 10:** 89 = 10² − 10 − 1 exactly; 109 = 10² + 10 − 1 is the companion. This is the whole reason 1/89 and 1/109 encode Fibonacci numbers, and it is a generating-function identity, not a property of the digits 8 and 9.
- **Only three Fibonacci numbers beyond 1 ever qualify** in F_1..F_89: F5, F10, F11. Fibonacci numbers of the form b²±b−1 are rare (roughly the square-test 4F+5, which is almost never a square for large F).
- 937 = 4·233 + 5 appears in your Project as "Water prime 937". I make no claim from it: 937 is simply what the test produces for 233, and any F has some 4F+5.

## Summary
1/89 and 1/109 encode Fibonacci numbers because 89 and 109 are 10² ∓ 10 − 1; 233 cannot be a stacking denominator in any base, and only F5, F10, F11 qualify among the first 89 Fibonacci numbers.

## Potential leads for future research
- **[Other bases for stacking]** Tabulate, for bases 2 to 60, the Fibonacci numbers N with the stacking expansion, and check which bases give a prime N (89 is prime; 55 is not).
- **[Generalised Fibonacci denominators]** For b²−b−1 primes that are full-reptend in base b, test whether the Midy sum law and stacking coexist.
- **[937 check]** Look at what "Water prime 937" claims and test it against a size-matched null before treating 4·233+5 = 937 as meaningful.
