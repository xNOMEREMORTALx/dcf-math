# DCF L4209: my own lead E28 was wrong — no linear construction of order divisible by 3 can have a constant diagonal, so de la Loubère is already optimal there. But for orders coprime to 6 the rule builds a fully pandiagonal square, and at n = 11 that gives all 44 lines summing to 671 (blind 6 of 6)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4209_build.txt`, SHA-256 `4ac19a38…c8e8`, hashed, committed and pushed before any blind computation.
**Raw output:** `rounds_out/L4209_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4209_grade_output.txt`.

**Leads closed:** **[E28]** — *as a correction to my own proposal* · **[E29]** the permutation criterion.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. First, the correction [✗]
In L4205 I wrote lead **[E28]** proposing to "choose which directions are constant" and to build a square of order divisible by 3 whose main diagonal is constant — something de la Loubère provably cannot do. **That lead was wrong, and I pre-registered its refutation rather than quietly dropping it.**

**Why it was wrong [P].** With gcd(D, n) = 1 the forms u and v are independent modulo every prime ℓ | n, so their kernels are **two distinct points of the projective line ℙ¹(𝔽_ℓ)**. A construction therefore excludes **exactly two projective directions per prime — no more, no fewer.** That is the constraint I had not noticed. Since |ℙ¹(𝔽_ℓ)| = ℓ + 1:

| ℓ | points | excluded | survivors | consequence |
|---|---|---|---|---|
| **2** | 3 | 2 | **1** | rows and columns cannot both survive |
| **3** | 4 | 2 | **2** | and the four directions a pandiagonal square needs — (1,0), (0,1), (1,1), (1,−1) = (1,2) — **are all four points** |
| **≥ 5** | ≥ 6 | 2 | ≥ 4 | room to exclude two from outside the required four |

**At ℓ = 3 the arithmetic is forced:** keeping rows and columns uses two of the four points, leaving exactly one spare — but two must be excluded. **So rows and columns force both diagonals to be the excluded pair.** There is no freedom to exploit, and my proposal was impossible from the start.

## 2. The classification, blind [P][B]

| | prediction | result | verdict |
|---|---|---|---|
| **U1** | permutation of 1…n² **iff** gcd(D, n) = 1 — closes **[E29]** | **176/176** | **PASS** |
| **U2** | unit determinant ⇒ exactly 2 excluded points per prime | **142/142** | **PASS** |
| **U3** | **no** linear magic square of even order | **11/11 orders: none exists** | **PASS** |
| **U4** | for 3 \| n, **no** construction with rows, columns and either diagonal | **7/7 orders: none exists** | **PASS** |
| **U5** | for gcd(n,6) = 1, a fully pandiagonal construction **exists** | **8/8 orders: found** | **PASS** |
| **U6** | de la Loubère's excluded pair mod 3 is exactly the two diagonals | **7/7** | **PASS** |

**6 of 6.** U3 and U4 are exhaustive searches over all n⁴ matrices — not samples. **Nothing the projective argument forbids turns out to exist.**

**So de la Loubère is already optimal at orders divisible by 3** (U6): its own excluded pair mod 3 is precisely {(1,1), (1,2)}, the forced choice. The `gcd(n,6)` obstruction found in L4197 is **not a weakness of that construction — it is intrinsic to the whole linear family.**

**This amends L4205 [D].** That round recorded the agreement with the classical pandiagonality condition as "a coincidence of coefficients". **For the linear family it is not a coincidence**: U3, U4 and U5 together prove that a pandiagonal linear construction exists **exactly when gcd(n, 6) = 1**. I still do not claim the classical theorem itself, which concerns *all* pandiagonal squares, not only linear ones — but within this family the condition is derived, not observed.

## 3. The payoff: a fully pandiagonal 11×11 square [V][B]
The search returned the matrix **(a₁,b₁,a₂,b₂) = (1, 2, 1, 3)**, determinant **1·3 − 1·2 = 1**, for every order coprime to 6. At **n = 11** it gives a genuine permutation of 1…121 in which **all 44 lines sum to 671**:

```
   1   26   51   76   90  115   19   44   58   83  108
  13   38   63   88  102    6   31   45   70   95  120
  25   50   75   89  114   18   43   57   82  107   11
  37   62   87  101    5   30   55   69   94  119   12
  49   74   99  113   17   42   56   81  106   10   24
  61   86  100    4   29   54   68   93  118   22   36
  73   98  112   16   41   66   80  105    9   23   48
  85  110    3   28   53   67   92  117   21   35   60
  97  111   15   40   65   79  104    8   33   47   72
 109    2   27   52   77   91  116   20   34   59   84
 121   14   39   64   78  103    7   32   46   71   96
```

| | |
|---|---|
| all 11 **rows** | **671** |
| all 11 **columns** | **671** |
| all 11 **broken diagonals (1,1)** | **671** |
| all 11 **broken diagonals (1,−1)** | **671** |
| **total lines summing to 671** | **44** |

**The Siamese square manages 22 lines plus one diagonal direction; this manages 44.** It is a strictly stronger 11×11 carrier of the constant 671, and it is built, not found — the rule specified it in advance.

**One honest caveat [✗].** This square does **not** have the 122-complement pairing of the Qameah: only 1 of 121 cells pairs with its (i+5, j+5) partner to make 122, against the Siamese square's central symmetry. **Pandiagonality and complement-pairing are different properties, and this construction buys the first at the cost of the second.** Which matters depends on what the square is for; the Qameah's 122 pairing and central 61 are not reproduced here.

## Summary
- **I pre-registered the refutation of my own lead.** E28 proposed beating de la Loubère at orders divisible by 3. It is impossible: a unit-determinant construction excludes **exactly two projective directions per prime**, and at ℓ = 3 keeping rows and columns leaves only one spare point where two must go. **Rows and columns force both diagonals dead.**
- **De la Loubère is already optimal there** — its excluded pair mod 3 is exactly the two diagonals, the forced choice. The gcd(n,6) obstruction is intrinsic to the linear family, not a flaw in that construction.
- **[E29] closed:** the construction is a permutation of 1…n² **if and only if** gcd(D, n) = 1. 176 of 176.
- **The classification is complete and exhaustive:** no linear magic square of even order (11/11), none with a constant diagonal when 3 | n (7/7), and a fully pandiagonal one for every order coprime to 6 (8/8). Searches were over all n⁴ matrices, not samples.
- **L4205's "coincidence" wording is amended:** within the linear family, pandiagonality holds **exactly when gcd(n, 6) = 1**, derived rather than observed. The classical theorem, about all squares, is still not claimed.
- **At n = 11 the rule builds a square with all 44 lines summing to 671** — double the Siamese square's constant lines. **But it loses the 122-complement pairing and the central 61**, so it is a different trade, not a strict upgrade of the Qameah.

## Potential leads for future research
- **[E30 both properties at once]** Is there an 11×11 square that is pandiagonal **and** has the 122-complement pairing with 61 at the centre? Complement-pairing is a linear condition on the construction too (it asks A(i,j) + A(i+k, j+k) = n²+1), so it can be added to the search. Pre-register whether the two are compatible at n = 11 before searching — they may be mutually exclusive, which would itself be worth knowing.
- **[E31 beyond linear]** U3–U5 are exhaustive over *linear* constructions only. Whether a non-linear 11×11 square can do better is open, and is the honest boundary of this whole thread.
- **[E26]** now fully settled: the breaking 3 is ℙ¹(𝔽₃) having exactly four points, three of which the pandiagonal conditions demand. **No ℤ[ω] content whatsoever.** The collision-register entry is closed.
- **[E16, E17, E4 carried]** The short note; T as a character sum; the L4177 starting-point bias.
- **[E19, E20, A6, A7, A8 carried]** Inert vs split as a tuning; the six-fold collision; even-n Tonnetz over-count; OEIS lookups by hand; the nanotorus catalogue.
