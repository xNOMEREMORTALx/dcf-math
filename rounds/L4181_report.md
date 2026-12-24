# DCF L4181: the alternating block sum is governed by bᵃ + 1 — the exact companion to Midy–Martin, proved and passed blind 6 of 7. Its moduli are the project's own mutual cofactor pairs, and a one-word correction to L4177
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 23 December 2026

**Pre-registration:** `PREREGISTERED_L4181_alt_block_sums.txt`, SHA-256 `05a1d22c…7348`, hashed, committed and pushed (`410e084`) before anything in the blind ranges was computed.
**Raw output:** `rounds_out/L4181_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4181_grade_output.txt`.

**Leads closed:** **[E2]** (base-b generalisation) and **[E3]** (block sums mod 11) from L4177.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[✗]** checked and false.

---

## 1. The theorem [P]
Let 1/n have strict period of length L in base b, split into **c blocks of a digits** (L = a·c), with B_k the k-th block read as a base-b number. Write the **alternating** block sum S = Σ_k (−1)^k B_k.

Since bᵃ ≡ −1 (mod bᵃ + 1), the repetend integer R = (b^L − 1)/n satisfies R ≡ ±S (mod bᵃ + 1). If c is even then (bᵃ + 1) divides b^L − 1 = n·R. Hence:

> **If c is even and gcd(n, bᵃ + 1) = 1, then (bᵃ + 1) divides S.** ∎

**This is the exact companion of Martin's theorem.** The two sit side by side:

| | modulus | condition |
|---|---|---|
| **plain** block sum (Midy 1836, Martin 2007) | **bᵃ − 1** | c ≥ 2 |
| **alternating** block sum (this round) | **bᵃ + 1** | c even, gcd(n, bᵃ + 1) = 1 |

**Special cases.** a = 1 gives the digit law: modulus b + 1, which in base 10 is **11** — the law of L4177, now seen as the smallest member of a family. a = 4, b = 10 gives modulus **10001 = 73 × 137**.

## 2. A correction to L4177 [✗ → P]
L4177 stated the digit law as "L even and **11 ∤ n**". **The right hypothesis is gcd(n, b + 1) = 1.** The two coincide in base 10 only because 11 is prime, which is why base 10 could not reveal the difference.

**Verified in development:** stating it the weak way produces violations in bases **5, 7, 8, 9, 11, 13, 14 and 15** (b + 1 composite), and none in bases 2, 3, 4, 6, 10, 12, 16. With gcd, there are **0 violations in every base**. The base-10 statements of L4177 are all unaffected; H2 has been updated.

## 3. The moduli are the project's own catalogue [V]
The moduli 10ᵃ + 1 are exactly the numbers whose factorisations the complement theorem already catalogued:

| a | 10ᵃ + 1 | factors |
|---|---|---|
| 1 | 11 | 11 |
| 2 | 101 | 101 |
| 3 | 1001 | 7 · 11 · 13 |
| **4** | **10001** | **73 · 137** |
| 5 | 100001 | 11 · 9091 |
| 6 | 1000001 | 101 · 9901 |
| 7 | 10000001 | 11 · 909091 |
| **8** | **100000001** | **17 · 5882353** |

**The two mutual cofactor pairs of the catalogue, (73, 137) and (17, 5882353), are the moduli at a = 4 and a = 8.** They are there for the same reason they are a mutual pair: 10⁴ + 1 = 73 · 137 is exactly why both have period 8, and it is exactly why the alternating sum of 4-digit blocks is a multiple of 10001. **The same identity drives both facts**, which is the cleanest integration this thread has produced.

## 4. The blind test: **6 of 7**
**Part A** — bases 2…16, n = 400…2000, 10,866 cases. **Part B** — base 10, n = 3001…30000, block sizes a = 1…8, 24,570 cases.

| | prediction | result | verdict |
|---|---|---|---|
| **G1** | L even, gcd(n, b+1) = 1 ⇒ (b+1) \| A, every base | 0 violations | **PASS** |
| **G2** | Midy, L ≡ 0 (mod 4) ⇒ A = 0, every base | 0 violations | **PASS** |
| **G3** | Midy, L ≡ 2 (mod 4) ⇒ A has the parity of b − 1 | 0 violations | **PASS** |
| **G4** | L even ⇒ reversal negates A, every base | 0 violations | **PASS** |
| **G5** | c even, gcd(n, 10ᵃ+1) = 1 ⇒ (10ᵃ+1) \| S, a = 1…8 | 0 violations in 24,570 | **PASS** |
| **G6** | among 8 \| L, divisibility by 10001 holds **exactly when** gcd(n, 10001) = 1 | **1 counterexample** in 2,358 | **FAIL** |
| **G7** | share with S = 0 in [0.20, 0.45], and the c ≡ 0 (mod 4) share exceeding the c ≡ 2 (mod 4) share by ≥ 0.15 | **0.233**; 0.322 against 0.122, gap **0.200** | **PASS** |

### Why G3 is the honest answer to "why 11"
**A has the parity of b − 1.** For **even** b the alternating sum of a Midy period with L ≡ 2 (mod 4) is **odd**, so it cannot be 0, and being a multiple of b + 1 it satisfies |A| ≥ b + 1. For **odd** b it is even, and 0 is allowed.

So your 1/7 result is a base-10 fact in a precise sense: **10 is even, so A is odd, so A cannot vanish, so |A| ≥ 11.** In base 3 the same reciprocal class is free to give 0.

### The failure, G6
**n = 21389 = 73 × 293, with L = 584.** Here gcd(n, 10001) = 73, so the theorem does not apply — yet **S = 0**, and 0 is divisible by 10001.

My claim had an "exactly when" in it, and only one direction is a theorem:
- **gcd = 1 ⇒ divisible.** This direction held perfectly: 0 counterexamples (`notdiv_but_gcd_1 = 0`).
- **divisible ⇒ gcd = 1.** **False.** S can vanish for unrelated reasons, and 0 is divisible by everything.

I knew the converse was false at the digit level — the pre-registration records 369 development counterexamples to the matching claim — and I over-stated it anyway for a = 4. **The failure stands**, and the lesson is to write the implication in the direction the proof gives, not the direction that reads better.

### What G7 adds
Beyond the divisibility, exact vanishing is common but not determined: **23.3%** of blind cases give S = 0, and the split by c mod 4 is real and large (**32.2%** against **12.2%**). The provable half is one-directional — complementary blocks with c ≡ 0 (mod 4) force S = 0 — and the rest is unexplained.

## 5. Where this leaves the thread
- **Two laws, one shape:** the digit sum is governed by b − 1 and the alternating digit sum by b + 1; at block size a these become bᵃ − 1 and bᵃ + 1. Both are **determined quantities** (audit clause 9) and must never be reported as findings.
- **One correction** to L4177's hypothesis, which cost nothing in base 10.
- **One real integration:** the moduli are the mutual cofactor pairs, so 73 · 137 and 17 · 5882353 appear here for exactly the reason they appear in the complement theorem.
- **One honest failure**, from over-stating an implication.

## Summary
- **The alternating block sum of a reciprocal period is a multiple of bᵃ + 1** whenever the number of blocks is even and n is coprime to that modulus. This is the exact companion of Midy–Martin's bᵃ − 1 for plain block sums, and it contains the mod-11 law of L4177 as its a = 1, b = 10 case. Proved, then 0 violations in 24,570 blind cases.
- **A correction:** the hypothesis is gcd(n, b + 1) = 1, not "b + 1 does not divide n". Base 10 could not show the difference because 11 is prime; bases 5, 7, 8, 9, 11, 13, 14 and 15 do.
- **Why your 11 could not have been 0:** the alternating sum has the parity of b − 1, so in an even base it is odd, hence nonzero, hence at least b + 1 in size.
- **The moduli are the catalogue's own numbers:** 10⁴ + 1 = 73 · 137 and 10⁸ + 1 = 17 · 5882353, the two mutual cofactor pairs.
- **6 of 7.** G6 failed on n = 21389 = 73 × 293, where the sum vanishes although the coprimality fails: the implication only runs one way.

## Potential leads for future research
- **[E7 the one-page note]** "Digit sums are governed by b − 1, alternating digit sums by b + 1; at block size a, by bᵃ ∓ 1." With Martin's theorem as the stated prior art and this as its companion, it is a genuine short note — the kind the *Journal of Integer Sequences* or *Mathematics Magazine* takes. Literature check first: Lewittes (2007) and Gupta–Sury (2005) generalise Midy, so the alternating version may already be in one of them.
- **[E8 when does S vanish]** 23.3% of cases give S = 0 and the proof only covers complementary blocks with c ≡ 0 (mod 4). Characterise the rest, pre-registering a criterion before testing.
- **[E9 the a = 8 pair]** 10⁸ + 1 = 17 · 5882353 is the second mutual cofactor pair, and 5882353 is 1/17's period plus one. Check whether the alternating 8-digit block law has anything to say about 1/17 specifically.
- **[E4 carried]** The starting-point bias of L4177 is still unexplained.
- **[E10 base-b block sums]** Part B ran base 10 only. Extend the block law's blind test to bases 2…16, where the moduli bᵃ + 1 bring in whole new factor families.
- **[Record reconcile]** L4153 through L4181 are still outside the README's 720 / 1,001 line, with L4141, L4145 and L4149 open. Your call.
