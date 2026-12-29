# E93b: for 8 | n, Lutz's A6(n) is the generalised Tonnetz T(1, n/2−2, n/2+1) (proof)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 29 December 2026
**Status:** proved after L4313 confirmed the law blind (4 of 4, n = 72, 80, 88). It completes `E92_A6_mod8_theorem.md`.

**Setting.**
- n = 8q, m = n/2 = 4q.
- A6(n) has faces C_x = {x, x+1, x+2} and S_x = {x, x+2, x+m+1}.
- From E92: τ(x) = x + 1 + m[x odd] and t(x) = x + 2 are translations.

**Step 1: a translation whose square is t.**
- Let u = τ∘t^{−q}, i.e. u(x) = x − n/4 + 1 + m[x odd].
- For even x, u(x) is odd (since n/4 = 2q is even), and u²(x) = x − n/2 + 2 + m = x + 2. The odd case is the same.
- So u² = t, u has order n, and it generates the translation group.

**Step 2: relabel along u.** Give vertex uⁱ(0) the label i.
- uⁱ(0) = 2j for i = 2j, and = 2j + 1 − n/4 for i = 2j + 1.
- So the label of v is **L(v) = v + (n/4)[v odd]**.

**Step 3: read the faces (x even).**
- L(C_x) = {x, x+2, x+1+n/4}. This is {y, y+a, y+a+b} with y = x, a = 2, b = n/4 − 1.
- L(S_x) = {x, x+2, x+1+3n/4}. This is {y, y+b, y+a+b} with y = x + 1 + 3n/4.
- Faces with x odd are images of these under u, which acts on labels as +1. Hence L(A6(n)) is exactly the Catanzaro complex **T(2, n/4−1, 3n/4−1)**: the two ℤ/n-orbits of {0, a, a+b} and {0, b, a+b}.

**Step 4: normalise.**
- w = n/4 − 1 is odd and coprime to n/4, hence a unit mod n.
- Using n²/16 ≡ (n/2)·(q mod 2) (mod n): 2w = n/2 − 2, (n/4−1)w ≡ 1 or n/2+1, and (3n/4−1)w ≡ the other.
- So w·(2, n/4−1, 3n/4−1) = (1, n/2−2, n/2+1) as an unordered triple, and multiplication by a unit is a complex isomorphism. ∎

**Checks:**
- Every step was verified symbolically for all n = 16, 24, …, 800 (0 failures).
- L4313 confirmed the law blind at n = 72, 80, 88, and development confirmed it at n = 16–40.

**Musical reading (description).**
- At n ≡ 0 (mod 8), the clusters and sus chords of A6(n) are, after relabelling, the two triad orientations of one generalised Tonnetz: steps of 1, n/2 − 2 and n/2 + 1 tones of n-TET.
- At n = 12 (≡ 4 mod 8) no such relabelling exists (E92), so the cluster/sus torus of 12-TET is not a Tonnetz.

## Summary
For 8 | n, the explicit translation u(x) = x − n/4 + 1 + (n/2)[x odd] relabels Lutz's A6(n) as T(2, n/4−1, 3n/4−1). The unit n/4 − 1 then maps this to T(1, n/2−2, n/2+1). Together with E92, A6(8+4r) is now fully classified: a generalised Tonnetz exactly when 8 | n, of that explicit type.

## Potential leads for future research
- **[E95]** Klein bottles A6(10+4r): their glide structure, and whether the same parity trick gives their symmetry group.
- **[E96]** |Aut(A6(n))| = 4n (blind in L4309 and L4313, except n = 12). Prove it by finding the point group {1, −1, σ, −σ}.
- **[E97 literature]** Check Lutz's companion papers and the cyclic-torus literature (Altshuler; Datta–Upadhyay) for the identification A6(8k) ≅ T(1, 4k−2, 4k+1) before claiming it.
