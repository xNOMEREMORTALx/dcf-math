# DCF consolidated leads — 24 December 2026
### Gary NOMEREMORTAL Mason · supersedes `LEADS_consolidated_20261130.md`

Open leads after rounds L4153–L4201. **Closed leads are listed at the end so they are not re-opened.**

## Open — number theory and the decimal-period thread

| lead | what to do | status |
|---|---|---|
| **[E16]** the short note | Write it around **the identity** `n·S = T·(bᵃ+1)` and the divisor criterion together, not around the divisibility rule. Martin's plain-sum theorem is the stated prior art; the alternating divisibility rule is classical; the identity and vanishing criterion are the content. Claim no priority. | ready to draft |
| **[E17]** T as a character sum | `T = Σ(−1)ᵏ(bᵃᵏ mod n)` is a character-like sum over a cyclic orbit. Check whether it is a Gauss or Jacobi sum, which would tie it to the Fourier theorem of L1054. | open |
| **[E4]** starting-point bias | The L4177 `A > 0` share is 0.80 as the cycle is cut and 0.37 after rotating past leading zeros. The L4189 identity may explain it, since rotating changes which `r_k` starts the sum. | open, carried |
| **[E10]** base-b block sums | L4181 Part B ran base 10 only; L4189 covered bases 2–16 for the master law but not every block-size clause. | partly done |

## Open — the Eisenstein / Tonnetz / magic-square thread

| lead | what to do | status |
|---|---|---|
| **[E24]** count the constant directions | The L4201 rule makes it countable: how many primitive `(p,q)` mod n satisfy `gcd(p+q,n) = gcd(p+2q,n) = 1`? Expect a Jordan-totient closed form in the style of L4165. **Test case: n = 45, where (1,1) dies and (1,3) lives.** | **best next step** |
| **[E25]** other constructions | The rule depends on the coefficient pair (1,1 \| 1,2). Other magic-square constructions give other pairs and other constant-direction sets. Tabulating them turns "which squares are pandiagonal" into a gcd condition. | open |
| **[E26]** the two 3's | Settle whether the construction's `1 + 2 = 3` and ℤ[ω]'s ramified `(1 − ω)²` share a cause. Expected answer: no, and the collision-register entry then stands permanently. | open |
| **[E19]** inert vs split as a tuning | Primes ≡ 1 (mod 3) give cyclic hexagonal tori of p cells (Tonnetz-compatible); primes ≡ 2 (mod 3) give p²-cell tori that are not. Tabulate which star and centred-hexagonal numbers fall on each side. | open |
| **[E20]** the six-fold collision | f-orbital equatorial lobes (SO(3) representations) vs Eisenstein neighbours (units of ℤ[ω]). No shared cause found in L4193 or L4197. **Keep in the register.** | register entry |
| **[A6]** even-n Tonnetz over-count | Which even-n complexes give GSD = 4 without being tori (n = 20 has 22 of them)? A ℤ₃ or doubled-Fibonacci code should separate them. | open |
| **[A7]** OEIS by hand | The site blocks automated search. `f(n) = 6, 6, 18, 12, 30, 30, 48, 36, 72, 60, 96, 72, 126` (from n = 7); genus dims `2, 5, 15, 50, 175, 625`. | needs Gary |
| **[A8]** nanotorus catalogue | Extend the L4173 nanotorus result beyond n = 30. | open |

## Open — tools, repos and housekeeping

| lead | what to do | status |
|---|---|---|
| **[L4141]** GC-rich `--draft` penalties | Frozen in `dcf-genefinder`, **awaiting three genomes from Gary**. Not counted in the record until it runs. | **needs Gary** |
| **[R1]** reconcile cadence | Reconcile the record every fourth round, not in large batches. | policy |
| **[R2]** grade-file convention | L4153, L4157 and L4161 have no `rounds_out/*_grade_output.txt`; their grades live only in prose. Back-fill so the tally can be scripted. | open |
| **Quarantine** | Confirm the inventory list and add any Drive files that are LLM outputs; ~~supply exact layouts for the 216-digit cube and the wheel-of-60~~ **layouts found and verified 31 December**, see `notes/chat_export_20241017_20250129/00_REPORT.md`. | inventory list: **needs Gary** |
| **Release** | `CITATION.cff` and the README DOI line are current for v1.4.0. A v1.5.0 release covering L4153–L4201 is ready to prepare when Gary wants to press Publish. | awaiting Gary |

## Closed 1 January 2027
- **[DS27]** closed negatively by L4329 (2 of 2 passed; swap pairs hit at the chance rate).
- **[CX3]** answered by a proved criterion (equal coset sums); literature check still open as [CX3-lit].
- **[CX4]** census done; 7 is the maximum, reached by 40 of 713,000 squares; description only.
- **[CX1], [CX5]** closed. Open: [CX3-lit], [CX4-blind], [CX2-docs], [CX6].

## Closed 31 December (2024 chat export)
- **Cube layout** closed: columns of 60 and total 1080 are forced by F(n+30) ≡ −F(n) (mod 10); the cross of 298 depends on row order (8 of 132) and has 56 cells, not 60.
- **Retired:** 11×11 quadrants of 1441 (actual 1516, 1426, 1624, 1534) and perimeter of 1769 (actual 2440).
- **Opened:** CX1–CX6, listed in the report.

## Closed 26 December
- **[A6]** reframed and closed in L4257: the surface count equals f(n) exactly for **all** n; the even-n excess was non-surfaces, all 267 failing on degree alone.
- **[A7]** closed: the genus dimensions are OEIS A020876 (L4253); **f(n) is NOT in OEIS** (L4257), values independently re-verified, prior art not excluded.
- **[E57]** closed negatively: the Lucas/Fibonacci genus split is a golden-ratio identity, not topology.
- **[E58]** closed: the third OEIS hit A228343 diverges at term 7.

## Closed 25 December (see `notes/DCF_lead_sweep_20261225.md`)
- **[E48]** DNA ratios — closed negative. Only pitch/rise = 10 is simple, and it restates the base-pairs-per-turn count.
- **[E50]** spectral boundary — recorded: exact rationals usable, lattice geometry not, nanometres never.
- **[E51]** GRH tagging — far narrower than proposed: per-prime facts are unconditional, and only L4249's density carries the condition.
- **[E52]** corrected Artin law δ(a) = A·(1 − μ(d)·∏ 1/(q²−q−1)) recorded; the frozen pre-registration's version is wrong.
- **[E53]** answered: Hooley needs ERH for Kummer extensions; the November Dirichlet GRH proof is insufficient, the December Dedekind results would suffice. The proof's "Artin" citation is Booker on Turing's method, not the primitive root conjecture.

## Closed in this stretch — do not re-open

- **[T2]** Tonnetz characterisation — closed L4157/L4161; criterion then found to be **Catanzaro (2011)** prior art (L4165).
- **[E2], [E3]** — closed by the single theorem of L4181.
- **[E5], [E6]** — 382 at position 21 of 1/47 recorded with its 43/1000 base rate; the −1/φ² monodromy reading **retired**.
- **[E7], [E11]** literature check — closed L4189. The alternating divisibility rule is classical; the alternating Midy theorem is absent from the Ginsberg → Gupta–Sury → Lewittes → Martin → Tripathi (2021) chain.
- **[E8], [E15]** when S vanishes — closed L4189/L4193. **`T = 0` iff some divisor d of n has −1 in the orbit of bᵃ mod d at an even position.**
- **[E9]** the a = 8 pair — absorbed into the master law, L4185.
- **[E13]** base-16 check — closed L4189, 0 violations in bases 2–16.
- **[E14]** collision register — opened; six entries.
- **[E18]** rows and columns as logical operators — **closed negative** in L4197. GF(2) homology cannot separate (1,1) from (1,−1); the toric-code reading is retired.
- **[E21]** integer winding — closed L4201 by the direction rule.
- **[E22]** ramification signature — closed L4201; the `−n, 0, +n` deviation is proved.

## Summary
Four leads are open in the decimal-period thread and eight in the Eisenstein/Tonnetz thread, with **[E24]**, the closed-form count of constant directions, the best next step. Three items need Gary directly: the three genomes for L4141, the OEIS lookups, and the quarantine layouts. Thirteen leads closed since L4153, two of them as negatives that retired earlier readings.

## Potential leads for future research
- **[E27]** Keep this file as the single lead index and date-stamp each revision, retiring `LEADS_consolidated_20261130.md`.
