# E92: Lutz's torus A6(n) has a cyclic translation group iff 8 | n (proof)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 29 December 2026
**Status:** proved; it explains the failed P3 of L4309 after the fact. The theorem was not pre-registered; the failure stands.

**Setting.**
- n = 8 + 4r, m = n/2 (even).
- A6(n) is the complex on ℤ/n with faces C_x = {x, x+1, x+2} (clusters) and S_x = {x, x+2, x+m+1} (sus) [Lutz, arXiv:1001.2779 §3.1].
- g(x) = x+1 maps faces to faces and reverses orientation (L4309), so t = g², t(x) = x+2, is a translation of order m.

**Lemma 1.** σ(x) = x + m·[x odd] is an automorphism that reverses orientation.
- *Faces:* check each case:
  - x even: σ(C_x) = {x, x+1+m, x+2} = S_x;
  - x odd: σ(C_x) = {x+m, x+1, x+2+m} = S_{x+m}, using 2m ≡ 0;
  - x even: σ(S_x) = {x, x+2, x+1+2m} = {x, x+1, x+2} = C_x;
  - x odd: σ(S_x) = {x+m, x+m+2, x+m+1} = C_{x+m}.
- *Orientation:* σ fixes vertex 0. Its link, in cyclic order, is (1, 2, m+1, m−1, −2, −1). σ fixes 2 and −2 and swaps 1 ↔ m+1 and −1 ↔ m−1: a reflection of the hexagon.

**Lemma 2.** τ = g∘σ, i.e. τ(x) = x + 1 + m·[x odd], is a translation.
- It is an automorphism that preserves orientation (a product of two orientation-reversing maps).
- It fixes no vertex, since every displacement is odd.
- τ² = shift by m + 2 = t^k with **k = n/4 + 1** (for both parities, using m even).
- So ord τ = 2m/gcd(k, m). Since m = 2(k−1), gcd(k, m) = gcd(k, 2) ≤ 2, and ord τ ≥ m ≥ 6.
- An orientation-preserving automorphism of a {3,6} torus that fixes no vertex and has order > 3 is a translation. Order-6 rotations fix a vertex; order-3 and order-2 rotations have order 3 or 2. So τ is a translation.

**Theorem.** The translation group of A6(n) is ⟨t, τ⟩ = ⟨t⟩ ∪ τ⟨t⟩, of order n. It is cyclic iff 8 | n; otherwise it is ℤ₂ × ℤ_m.
- *Order:* ⟨t, τ⟩ has n elements and acts regularly on the n vertices, so it is the full translation group.
- *Elements of ⟨t⟩* have order dividing m.
- *Elements τt^a* square to t^{k+2a}, so they have order 2m exactly when gcd(k + 2a, m) = 1.
  - Because m is even, this needs k + 2a odd, i.e. k odd.
  - When k is odd, a = (1 − k)/2 gives k + 2a = 1.
- Hence an element of order n exists iff k = n/4 + 1 is odd, iff n/4 is even, iff 8 | n. ∎

**Consequences.**
- For n ≡ 4 (mod 8) (12, 20, 28, …), no labelling of A6(n) by ℤ/n is a translation labelling, so A6(n) is never a Catanzaro generalised Tonnetz. The semitone shift x → x+1 is necessarily a glide.
- For 8 | n, A6(n) is a Catanzaro Tonnetz. Development found the type T(1, n/2−2, n/2+1) for n = 16, 24, 32, 40; L4313 tests this blind.

**Checks:** σ, τ and τ² = x + (m+2), plus the cyclicity criterion, verified symbolically for every n = 12, 16, …, 400 (0 failures). This agrees with the L4309 counts of order-n translations: φ(n) when 8 | n, 0 otherwise.

## Summary
A6(n) always has the explicit translation τ(x) = x + 1 + (n/2)[x odd], whose square is a shift by n/2 + 2. Its translation group is cyclic exactly when n/4 + 1 is odd, i.e. when 8 | n. This proves the mod-8 rule found in L4309.

## Potential leads for future research
- **[E93]** Blind test of the relabelling law A6(n) ≅ T(1, n/2−2, n/2+1) for 8 | n (L4313), then prove it from τ.
- **[E95]** Lutz's Klein bottles A6(10+4r): what plays the role of τ when there is no orientation to preserve?
