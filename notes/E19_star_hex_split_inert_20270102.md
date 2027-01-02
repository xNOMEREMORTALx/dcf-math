# [E19] closed: which star and centred-hexagonal numbers are Tonnetz-compatible
**Gary NOMEREMORTAL Mason** · Digital Cosmos Framework · 2 January 2027 · **theorems: exact, not graded**

**The lead** (LEADS_consolidated_20261224): primes p ≡ 1 (mod 3) *split* in the Eisenstein integers ℤ[ω]. They give cyclic hexagonal tori of p cells, which are Tonnetz-compatible. Primes p ≡ 2 (mod 3) are *inert* and give p²-cell tori, which are not. Which star numbers S(n) = 6n(n − 1) + 1 and centred hexagonal numbers H(n) = 3n(n − 1) + 1 fall on each side?

## Theorem 1: centred hexagonal numbers are entirely split

*Every prime factor of H(n) is ≡ 1 (mod 3).*

**Proof.**
1. Write H(n) = a² + ab + b² with a = n and b = n − 1. This is the norm of the Eisenstein integer a − bω.
2. gcd(a, b) = 1, so a prime p dividing H(n) divides neither a nor b.
3. Then (2a + b)² ≡ −3b² (mod p), so −3 is a square mod p.
4. H(n) ≡ 1 (mod 3), so p ≠ 3. Hence p ≡ 1 (mod 3). ∎

Verified for all n < 20,000: no exception.

## Theorem 2: star numbers have prime factors ≡ ±1 (mod 12)

*Every prime factor of S(n) is ≡ 1 or 11 (mod 12).*

**Proof.**
1. With m = 2n − 1, we have 3m² − 1 = 2S(n).
2. For an odd prime p dividing S(n), 3m² ≡ 1 (mod p), so 3 is a square mod p.
3. By quadratic reciprocity that means p ≡ ±1 (mod 12). ∎

So star numbers mix the two sides:
- **split factors:** ≡ 1 (mod 12), which is ≡ 1 (mod 3);
- **inert factors:** ≡ 11 (mod 12), which is ≡ 2 (mod 3).

For n < 20,000, **10,737 of 19,999** star numbers have an inert factor, and 10,463 have one to an *odd* power (for example S(7) = 253 = 11 · 23 and S(16) = 1,441 = 11 · 131). No other residue class ever appears. The primes 5 and 7 (mod 12) never divide a star number.

## Corollary: prime star and hex numbers are always split, and this is determined

- Every S(n) ≡ 1 (mod 12) and every H(n) ≡ 1 (mod 3). So a **prime** star or centred hexagonal number is always on the split, Tonnetz-compatible side.
- Framework star primes: S(3) = 37, S(4) = 73, S(10) = 541, S(13) = 937. Framework hexagonal primes: 7, 19, 37, 61, 127.
- They are all Tonnetz-compatible, **but necessarily so. It is not a selection** (audit clause 9 / rule 26).
- The framework star number 121 = S(5) = 11² is the first star number with an inert factor.

| family | prime factors | split side | inert side |
|---|---|---|---|
| centred hexagonal H(n) | ≡ 1 (mod 3) only | all | never |
| star S(n) | ≡ ±1 (mod 12) only | factors ≡ 1 (mod 12) | factors ≡ 11 (mod 12), in 54% of S(n) below n = 20,000 |
| prime S(n) or prime H(n) | itself | always (forced) | never |

## Summary

Centred hexagonal numbers are norms of primitive Eisenstein integers, so every prime factor splits. They are entirely on the Tonnetz-compatible side (Theorem 1). Star numbers have prime factors ≡ ±1 (mod 12) only, so they mix split factors (≡ 1) and inert ones (≡ 11). Inert factors appear in about half of all star numbers (Theorem 2). Prime star and hexagonal numbers, including the framework's 37, 73, 541 and 937, are always split, but this is forced by their residues, not selected. Lead E19 is closed.

## Potential leads for future research

- **[E19-b Tonnetz tori of hex numbers]** By Theorem 1, every H(n) is a norm, so it should count the cells of a cyclic hexagonal torus ℤ[ω]/(n − (n − 1)ω). Check that this torus is the Tonnetz torus of L4165's criterion for each H(n), giving a closed family of Tonnetz-compatible tori indexed by n.
- **[E19-c star numbers as x² + 3y²?]** Theorem 2's condition is the one for 3 to be a square. Test which binary quadratic form of discriminant 12 represents S(n), and whether that gives star numbers a torus reading too.
- **[Leads file refresh]** LEADS_consolidated_20261224 still lists E24, E25, E26, A7b and R2 as open, though L4205, L4209 and L4257 closed them. A refreshed consolidated file would stop sessions re-checking closed leads.
