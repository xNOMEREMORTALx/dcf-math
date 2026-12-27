# DCF L4269: L4265's failure is fully explained — my law was right but I had dropped its hypothesis. The bound is **10^w > k·p**, and with it: **25,190 in-bound pairs, zero violations**; without it, 163,534 of 179,015 fail (blind 3 of 3)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 26 December 2026

**Pre-registration:** `PREREGISTERED_L4269_bound.txt`, SHA-256 `e5a604b9…b036`, hashed, committed and pushed before anything above p = 400 was computed.
**Raw output:** `rounds_out/L4269_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4269_grade_output.txt`.

**Leads closed:** **[E65]** the carry model · **[E66]** the k = 2 theorem — both, and by the same bound.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[D]** description only · **[✗]** false.

---

## 1. The theorem, with its hypothesis [P]
Write **x_a = r/p** with **r = 10^(a−1) mod p**, so the w-digit window at position a is **⌊10^w·x_a⌋**, and **x_b = 10^(b−a)·x_a mod 1**. Setting ⌊10^w x_b⌋ = k·⌊10^w x_a⌋ and clearing the floors gives

> **|(10^(b−a) − k)·r mod p| ≤ k·p / 10^w**

**When k·p/10^w < 1 the left side must be exactly 0**, and since r is invertible mod p that forces **10^(b−a) ≡ k (mod p)**. Hence:

> **THEOREM. If 10^w > k·p, then a clean equal-length window pair A = k·B in the period of 1/p has offset exactly dlog₁₀(k) mod L. Below that bound, carry accidents are possible.**

**That is the hypothesis I dropped in L4265.** I stated the conclusion without the condition, and 395 of 9,208 pairs duly broke it.

## 2. Blind confirmation, primes 401–900 [B]
| | prediction | result | verdict |
|---|---|---|---|
| **X1** | zero violations where 10^w > k·p | **0 of 25,190** | **PASS** |
| **X2** | the bound is tight, not vacuous — violations do occur below it | **163,534 of 179,015** | **PASS** |
| **X3** | k = 2 at w = 3: clean for p < 500, violations appear for p ≥ 500 | **0 and 2,092** | **PASS** |

**3 of 3. And the in-bound result is uniform across every multiplier:**

| k | in-bound pairs | violations | out-of-bound pairs | violations |
|---|---|---|---|---|
| 2 | 14,833 | **0** | 68,965 | 60,554 |
| 3 | 6,403 | **0** | 46,973 | 42,684 |
| 5 | 2,269 | **0** | 28,360 | 26,774 |
| 7 | 1,253 | **0** | 20,514 | 19,653 |
| 11 | 432 | **0** | 14,203 | 13,869 |

## 3. What this retires [✗]
**[E66] is answered, and k = 2 was never special.** I had flagged "zero exceptions in 5,110 pairs at k = 2" as a theorem candidate in its own right. **It is not.** In L4265 the widths were w ≥ 3 and the primes p ≤ 400, so **10³ = 1000 > 2·400 = 800** — the bound applied to *every* k = 2 case. X3 proves the point directly: push p past 500 at w = 3 and k = 2 produces **2,092 violations**, while p < 500 stays at **zero**.

**[E65] is answered too, and the "carry model" needs no model.** The violation rates I recorded in L4265 — 0.0000, 0.0258, 0.1626, 0.2864 at k = 2, 3, 5, 7 — were not a noise floor to be fitted. **They are k entering the bound 10^w > k·p**: larger k pushes more of the sample below the threshold, so more accidents are admitted. **The rate rose with k because k is in the inequality.**

**And the lesson is the same one as the last four rounds, in a new guise.** L4237, L4241, L4245 and L4253 each turned on the quality of a *statistic*; this one turned on a missing *hypothesis*. **The common failure is stating a claim more strongly than the derivation supports.** The derivation above existed the whole time — I simply had not done it before predicting.

**Gary's original pair is untouched and still exact [V]:** at p = 29, k = 5, w = 6, the bound reads 10⁶ = 1,000,000 > 5·29 = 145, **comfortably in-bound** — so 689655 = 5 × 137931 at offset 18 = dlog₁₀(5) is forced by the theorem, not permitted by accident.

## Summary
- **The law from L4265 is true with a hypothesis I had omitted: 10^w > k·p.** The derivation is short and exact — clearing the floors gives |(10^(b−a) − k)·r mod p| ≤ k·p/10^w, which forces the discrete log once the right side drops below 1.
- **Blind: 25,190 in-bound pairs, zero violations**, uniform across k = 2, 3, 5, 7, 11. **Out of bound, 163,534 of 179,015 fail** — the bound is tight, not vacuous.
- **k = 2 was never special.** L4265's parameters happened to put every k = 2 case in-bound. At w = 3 with p ≥ 500 it produces **2,092 violations**, against **zero** for p < 500.
- **The rising "carry accident" rate needed no model** — it is k appearing in the bound.
- **Gary's 689655 = 5 × 137931 sits comfortably in-bound and is forced by the theorem.**
- **L4265's 0 of 3 is now fully accounted for**, and the result it was reaching for is stronger than what I originally claimed.

## Potential leads for future research
- **[E68 sharpen the bound]** The condition 10^w > k·p is sufficient. **Is it necessary?** The out-of-bound region still contains 15,481 pairs that *do* sit at the dlog offset, so the bound is not where accidents start — only where they stop being possible. **Pre-register a sharper threshold** — the natural candidate involves the actual size of (10^(b−a) − k)·r mod p rather than its worst case.
- **[E69 the same bound for other bases]** The derivation used base 10 only through 10^w and dlog₁₀. **It should read b^w > k·p in base b.** Cheap to test across bases 2–16, and it would make the law base-general as L4189 did for the master law.
- **[E70 write the hypothesis rule down]** Five rounds running have failed on over-stated claims — four on statistics, this one on a dropped hypothesis. **Add to the pre-registration template: state the derivation's hypothesis explicitly, or record that none was derived.** That single line would have caught L4265.
- **[E67 carried]** The first-host table — 29 claims 14 of 100 two-digit strings, 17 claims 13, 19 and 23 claim 11.
- **[E62, E61, E63, E64 and the rest carried]** As listed in `LEADS_consolidated_20261224.md`.
