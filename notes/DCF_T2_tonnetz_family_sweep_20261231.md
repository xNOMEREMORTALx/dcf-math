# [T2] closed: the T(n; a, b) census, and an independent replication of L4309
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 31 December 2026
**Status: DEVELOPMENT, NOT GRADED.** Exact integer computation; nothing here enters the prediction record. **L4309 is the graded authority on A6(n); this note does not restate it, revise it, or compete with it.**

**How this note came about, stated plainly.** I started from Gary's figure `tonnetz_two_tori_fig.png` and worked from a clone that was two days stale, not realising **L4309 had already run the same question as a pre-registered round and gone considerably further**. Most of what I computed was therefore a duplicate. **I have thrown that part away rather than push it.** Two things survive and are worth keeping: an independent replication of L4309's numbers, and the T(n; a, b) census that L4309 did not need and T2 actually asked for.

---

## 1. Independent replication of L4309 **[V]**

Written clean-room from Lutz's generators `[0,1,2]` and `[0,2,(n+2)/2]` without reading L4309's harness, then compared:

| n | n mod 8 | \|Aut\| | orientable | order-n translations | shift preserves orientation? |
|---:|---:|---:|---|---:|---|
| 10 | 2 | 20 | **no** (Klein bottle) | 0 | — |
| **12** | 4 | **144** | yes | **0** | **no — glide** |
| 14 | 6 | 28 | **no** (Klein bottle) | 0 | — |
| 16 | 0 | 64 = 4n | yes | **8 = φ(16)** | no — glide |
| 20 | 4 | 80 = 4n | yes | **0** | no — glide |
| 24 | 0 | 96 = 4n | yes | **8 = φ(24)** | no — glide |

**Every figure matches L4309**: |Aut| = 144 at the regular n = 12 and 4n elsewhere; φ(n) order-n translations exactly when 8 | n and none when n ≡ 4 (mod 8); the semitone shift orientation-reversing throughout; A6(10) and A6(14) non-orientable, as Lutz's theorem states.

**This is worth recording for its own sake.** The project's standing experience with unchecked numerical claims is 0 of n. Here a graded round reproduces perfectly from an independent implementation, which is the outcome the verification rule exists to distinguish.

## 2. What T2 actually asked, and the answer **[P]**

T2 was: *"For each n-TET with a chosen triad (generators a, b, a + b mod n), compute V − E + F to see which give a torus and which degenerate."* L4309 answered a different and better question about A6(n), so this census was still open.

Faces {x, x+a, x+a+b} and {x, x+b, x+a+b}, every n from 3 to 24, every (a, b), keeping those that close into a surface with all edges on exactly two faces and χ = 0:

| n | 3–6 | 7 | 8 | 9 | 10 | 11 | **12** | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tori | **0** | 6 | 6 | 18 | 12 | 30 | **30** | 48 | 36 | 72 | 60 | 96 | 72 | 126 | 108 | 156 | 120 | 198 | 156 |

- **No (a, b) closes a torus below n = 7.**
- **No Klein bottle appears anywhere in the family.** Every (a, b) either closes an orientable torus or fails the edge or χ condition outright. This contrasts with Lutz's A6 series, where the alternate members A6(10 + 4r) *are* Klein bottles — so non-orientability is available at these sizes and the T family simply never reaches it.
- **In the standard cyclic labelling, the semitone shift is a translation in all 1,100-odd of them.** Not one exception.

**The scope of that last line matters, and L4309 is why.** It is a statement about the *given* labelling, not about the isomorphism class. L4309 showed that A6(n) for n ≡ 0 (mod 8) **is** a Tonnetz — T(1, n/2 − 2, n/2 + 1) after relabelling — while its cyclic shift is still a glide. **So "the shift is a glide" never implies "not a Tonnetz".** Being a Tonnetz is a property up to relabelling; how the semitone shift acts is a property of the labelling. At n = 12 the two happen to agree, and L4309's mod-8 rule is precisely the statement of when they come apart.

## 3. n = 12 in the census

The thirty T(12; a, b) tori realise only five edge-class signatures — **{1,2,3}, {1,3,4}, {1,4,5}, {2,3,5}, {3,4,5}** — and each has **4 or 12** non-face triangles (18 of them 4, twelve of them 12). A6(12) has edge classes **{1,2,5}** and **zero** non-face triangles, so it matches none of them. That is consistent with L4309's P4 and with its finding that 12 ≡ 4 (mod 8) is a genuine non-Tonnetz case; it is a second route to the same conclusion, not a new one.

## 4. Scope

**Does:** close T2 with a census, and independently confirm a graded round. **Does not:** add anything to A6(n) beyond L4309, or reach physics. **[T5] stands** — 12-tone equal temperament is a tuning convention, and no route from here to constants, spectroscopy or biology is supported.

## Summary
- **L4309 had already answered the figure, two days before I started.** The duplicated work is discarded rather than pushed; this note keeps only the replication and the census.
- **Independent clean-room replication of L4309 matches on every value**: |Aut| = 144 at n = 12 and 4n elsewhere, φ(n) order-n translations exactly when 8 | n, zero when n ≡ 4 (mod 8), the shift a glide throughout, and A6(10)/A6(14) non-orientable.
- **[T2] closed:** the T(n; a, b) census for n = 3…24. No tori below n = 7; **no Klein bottle anywhere in the family**, though Lutz's series produces them at these sizes; and in the standard labelling the semitone shift is a translation in every one.
- **The correct scoping, which L4309 supplies:** a glide semitone shift does **not** imply "not a Tonnetz". That holds at n = 12 only because 12 ≡ 4 (mod 8).

## Potential leads for future research
- **[T9 why no Klein bottle in the T family]** The census finds none in n = 3…24 while A6(10 + 4r) are Klein bottles at the same sizes. If the two-generator construction is provably orientable, that is a one-line theorem worth stating, and it explains the asymmetry rather than leaving it as an observation. Cheap.
- **[T10 census growth]** The torus counts (6, 6, 18, 12, 30, 30, 48, 36, 72, …) look like they track φ(n) and the divisor structure of n. Identify the formula and check it against OEIS before claiming anything; per **[N2]** the OEIS check comes first.
- **[E92 carried, L4309's]** Prove the mod-8 rule from the hexagonal-lattice quotient. Still the substantive open item here, and it is L4309's lead, not this note's.
- **[T5 unchanged]** No route from the Tonnetz torus to physics or biology.
- **[Process]** This duplication was avoidable: I read `LEADS_consolidated` and the project docs but worked from a stale clone, so L4309 was invisible. **Fetch both repos before picking a lead, not after.**
