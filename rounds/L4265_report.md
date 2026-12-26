# DCF L4265: Gary's 1/29 claims verified (one index corrected), and the 689655 = 5 × 137931 pair traced to a real mechanism — but my generalisation of it **failed 0 of 3**, because clean window pairs also arise by carry accident at a rate rising with the multiplier
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 26 December 2026

**Pre-registration:** `PREREGISTERED_L4265_mult.txt`, SHA-256 `ff55a8d8…4144`, hashed, committed and pushed before anything above p = 100 was computed.
**Raw output:** `rounds_out/L4265_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4265_grade_output.txt`.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[D]** description only · **[✗]** false.

---

## 1. Your 1/29 claims, checked exactly [V]
Period **0344827586206896551724137931**. Checked by exact integer arithmetic — **and a note on method: these are rationals, so exact period arithmetic supersedes the mpmath float check the policy prescribes for transcendental constants. It is strictly stronger, not weaker.**

| claim | verdict |
|---|---|
| period length 28 | **correct** |
| digit sum 126 | **correct** |
| digit 5 at positions 8, 17, 18 | **correct** |
| "44" at 3/4 | **correct** |
| "55" at 17/18 | **correct** |
| "96" at 15/16 | **correct** |
| "93" at 26/27 | **correct** |
| **"79" at 26/27** | **✗ — it is at 25/26** |
| 86 + 20 + 68 + 96 = 270 | **correct** |
| 689655 ÷ 5 = 137931, both in the same period | **correct** |
| 29 → 11 → 2 | **correct** |

**Ten of eleven exact. The one correction is "79", which sits one position earlier than you had it.**

## 2. The "first occurrence" claims are one fact, not five [D][V]
**29 is the first host of 44, 55, 96, 79 and 93 by period — all correct.** But the base rate is the whole story:

> **29 is the first host of 14 of the 100 two-digit strings** — more than any other n. 17 claims 13, 19 and 23 claim 11 each.

**29 claims the most because it is the first full-reptend prime with a 28-digit period**, long enough to reach combinations that shorter periods miss. **This is exactly what L4177 found for 47**, which claims 43 of 1000 three-digit strings and so was "first host" of 382 for the same structural reason. **Five first-occurrences at 29 is one fact about 29, not five findings.**

**One caveat on "55" [D]:** by *period* its first host is 29, but by *full decimal expansion* it is **18**, since 1/18 = 0.0555… **The claim depends on which convention you use**, and the catalogue should say which.

## 3. The 689655 pair is a real mechanism [P][V]
**This is the part of your message worth keeping.** It is not a coincidence:

> **5 ≡ 10¹⁸ (mod 29)**, so the period of 5/29 is the period of 1/29 **rotated by 18**. Verified: 1/29 → `0344827586206896551724137931`, 5/29 → `1724137931034482758620689655`, which is exactly that rotation.

**689655 sits at position 13 and 137931 at position 23, and (13 − 23) mod 28 = 18 — the discrete log.** The repetend of k/p is k·R mod (10^L − 1), and rotations of R are 10^m·R, so a relation A = kB *can* force 10^offset ≡ k.

**Your pair is a genuine instance of the rotation mechanism, not a numerical accident.**

## 4. But my generalisation failed — 0 of 3 [✗][B]
I predicted that **every** clean window pair A = k·B must sit at offset dlog₁₀(k). Blind on primes 101–400, k = 2, 3, 5, 7:

| | prediction | result | verdict |
|---|---|---|---|
| **V1** | zero violations overall | **395 violations in 9,208 pairs** | **FAIL** |
| **V2** | zero among non-full-reptend primes | **71 violations** | **FAIL** |
| **V3** | no pairs at all where k has no discrete log | **38 pairs found** | **FAIL** |

**0 of 3. The failures stand.** But the structure of the failure is informative:

| k | pairs | at dlog offset | violations | rate |
|---|---|---|---|---|
| **2** | 5,110 | **5,110** | **0** | **0.0000** |
| 3 | 2,518 | 2,453 | 65 | 0.0258 |
| 5 | 990 | 829 | 161 | 0.1626 |
| 7 | 590 | 421 | 169 | 0.2864 |

> **The violation rate rises monotonically with k, and is exactly zero at k = 2.** That is the signature of **carry accidents**: multiplying a w-digit window by k can carry out of the window, and the larger k is, the more often a same-length clean match arises *without* any rotation.

**So the correct statement is weaker than mine: the rotation mechanism is SUFFICIENT but not NECESSARY.** It forces pairs at the dlog offset — and at k = 2 it accounts for every single one of 5,110 — but clean pairs can also happen by accident, increasingly so as k grows. **I predicted a law and found a mechanism plus a noise floor.**

**Your own pair survives this**: at p = 29, k = 5, it sits at offset 18 = dlog₁₀(5). **Mechanism, not accident.**

## 5. On the 96 and the 600-cell [✗]
You wrote that *"the 96 is on non phi related pieces"*. **L4261 found the opposite, and I should flag it rather than let it stand:**

> In the 600-cell, **the 96 vertices are exactly the ones that DO carry φ** in their coordinates. The **24** φ-free vertices are the ones forming the 24-cell and the binary tetrahedral group.

**So the φ-free count is 24, not 96.** And the "96" appearing at position 15/16 of 1/29 is a two-digit substring, while the 600-cell's 96 is a vertex count — **different objects, and a collision unless a shared cause is shown.** The same applies to the √5 in φ = (1+√5)/2 versus the division-by-5 in your 689655/137931: the latter is a discrete-log rotation in base 10, which has no golden-ratio content.

## Summary
- **Ten of your eleven 1/29 claims are exactly correct.** The one correction: **"79" is at position 25/26, not 26/27.**
- **The five "first occurrence" claims are one fact**: 29 is first host of **14 of 100** two-digit strings, more than any other n, because it is the first prime with a 28-digit period. Same structural reason as 47 and 382 in L4177. **By full expansion rather than period, "55" belongs to 18, not 29.**
- **689655 = 5 × 137931 is a real mechanism**: 5 ≡ 10¹⁸ (mod 29), so 5/29 is 1/29 rotated by 18, and the two windows sit exactly 18 apart. **Not a coincidence.**
- **My generalisation failed 0 of 3.** Clean pairs also arise by carry accident, at a rate rising with k — 0.0000 at k = 2, 0.2864 at k = 7. **The mechanism is sufficient, not necessary.** At k = 2 it explains all 5,110 pairs.
- **The 96 reading is inverted**: in the 600-cell the 96 vertices are the φ-**carrying** ones; the φ-free set is the 24.

## Potential leads for future research
- **[E65 the carry model]** The violation rate 0.0000, 0.0258, 0.1626, 0.2864 at k = 2, 3, 5, 7 should be predictable from a carry-probability model — roughly, the chance that a random w-digit multiple of k has the same length and lands in the period. **Pre-register the predicted rates before computing**; if the model fits, the "noise floor" becomes quantified rather than merely acknowledged.
- **[E66 k = 2 as a theorem]** At k = 2 there were **zero** exceptions in 5,110 pairs. That looks provable: doubling a w-digit window can only carry one digit, so the clean cases may be exactly the rotations. **Prove it rather than leaving it as an observation.**
- **[E67 first-host table]** The project keeps rediscovering that a given n "first hosts" several strings. **Build the first-host table once — which n claims which strings, with counts — so the base rate is a lookup instead of a round.** 29 claims 14, 17 claims 13, 19 and 23 claim 11.
- **[E62 carried]** 2T ⊂ 2I at index 5 — the five disjoint 24-cells and whether that 5 is the √5 in φ.
- **[E61, E63, E64, E59, E60 and the rest carried]** As listed in `LEADS_consolidated_20261224.md`.
