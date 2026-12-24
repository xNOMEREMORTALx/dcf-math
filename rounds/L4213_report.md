# DCF L4213: my L4209 caveat was wrong — pandiagonality and the 122-complement pairing are compatible, because one lives on the matrix and the other on the constants. The Qameah now has all 44 lines at 671, all 121 cells pairing to 122, and 61 at its centre; and there are exactly 5600 such constructions (blind 6 of 6)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4213_qameah.txt`, SHA-256 `34d4510c…8328`, hashed, committed and pushed before anything at n = 11 or above was computed.
**Raw output:** `rounds_out/L4213_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4213_grade_output.txt`.

**Lead closed:** **[E30]**, with a retraction of my own L4209 caveat.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. Retraction [✗]
L4209 reported that the pandiagonal 11×11 square "**loses** the 122-complement pairing — only 1 of 121 cells pairs — and has centre 54, not 61", and I framed that as a genuine trade: *"pandiagonality is bought at the cost of the central symmetry."*

**That was my error, not a property of the square.** I built it with constants c₁ = c₂ = 0 and read the consequence as a conflict. **The two properties sit on different parameters:**

> **Pandiagonality is a property of the matrix (a₁, b₁, a₂, b₂). Complement-pairing is a property of the constants (c₁, c₂) alone.**

Reflecting (i,j) to (2r−i, 2s−j) gives **u + u′ = 2c₁ + 2r·a₁ + 2s·b₁** and **v + v′ = 2c₂ + 2r·a₂ + 2s·b₂**, both constant in (i,j). The pairing holds at every cell exactly when each is ≡ n−1 (mod n). Since n is odd, **2 is invertible, so the required constants always exist and are unique mod n — for any matrix and any centre.** There was never a trade to make.

## 2. The classification, blind [P][B]

| | prediction | result | verdict |
|---|---|---|---|
| **V1** | the stated constants give complement pairing on all n² cells, permutation preserved | **39/39** | **PASS** |
| **V2** | centre cell is then exactly (n²+1)/2 | **39/39** | **PASS** |
| **V3** | one square, all four properties at once, every order coprime to 6 | **8/8** | **PASS** |
| **V4** | de la Loubère pairs about exactly one centre, of value (n²+1)/2 | **8/8** | **PASS** |
| **V5** | correct constants pair **all** cells; zero constants did not | **8/8, confirmed** | **PASS** |
| **V6** | sharp count (n−3)(n−4)·φ(n)² — **5600** at n = 11, **12960** at n = 13 | **5600 and 12960 exactly** | **PASS** |

**6 of 6.** **V6 was the one I rated lowest at 70%** — it required the projective counting argument to be right about ordered pairs of excluded points *and* the unit scaling per row. It matched both orders exactly.

**V4 also settles something about your own square [V]:** the de la Loubère/Siamese square complement-pairs about **exactly one** centre, and that centre's value is **(n²+1)/2 = 61**. So the Qameah's 122-pairing was never a separate discovery layered on top — **it is what any linear construction with these constants does, and the 61 is forced by it.**

## 3. The square [V][B]
Matrix **(1, 2, 1, 3)**, determinant 1, constants **c₁ = 1, c₂ = 7**, centre (5,5):

> **A(i,j) = 11·((i + 2j + 1) mod 11) + ((i + 3j + 7) mod 11) + 1**

```
  19   44   58   83  108    1   26   51   76   90  115
  31   45   70   95  120   13   38   63   88  102    6
  43   57   82  107   11   25   50   75   89  114   18
  55   69   94  119   12   37   62   87  101    5   30
  56   81  106   10   24   49   74   99  113   17   42
  68   93  118   22   36   61   86  100    4   29   54
  80  105    9   23   48   73   98  112   16   41   66
  92  117   21   35   60   85  110    3   28   53   67
 104    8   33   47   72   97  111   15   40   65   79
 116   20   34   59   84  109    2   27   52   77   91
   7   32   46   71   96  121   14   39   64   78  103
```

| property | |
|---|---|
| permutation of 1…121 | **yes** |
| all 11 rows | **671** |
| all 11 columns | **671** |
| all 11 broken diagonals (1,1) | **671** |
| all 11 broken diagonals (1,−1) | **671** |
| **total lines at 671** | **44** |
| cells pairing to 122 about the centre | **121 of 121** |
| **centre cell** | **61** |

**Everything the Qameah has, plus pandiagonality.** The Siamese square gives 22 constant lines plus one diagonal direction; this gives **44**, with the 122-pairing and the central 61 intact. And **there are exactly 5600 such constructions at n = 11** — this is one of a large family, not a lucky find.

**What this does and does not say [D].** It is a statement about *linear* constructions and about the arithmetic of 671, 122 and 61 — all three of which L4185 showed are forced once you choose an 11×11 Siamese square. **It says nothing about the Qameah's traditional or esoteric content**, and the hydrogen and deuterium readings tested in L4193 remain where that round left them: the f-orbital hexagon verified, the 121.6 nm and 61 Hz readings failed.

## Summary
- **I retract the L4209 caveat.** Pandiagonality and complement-pairing are not in conflict. Pandiagonality is a property of the **matrix**; complement-pairing is a property of the **constants**, which always exist and are unique mod n because n is odd. My earlier square simply had the constants set to zero.
- **All four properties hold together at every order coprime to 6** — permutation, pandiagonal, complement-paired, centred on (n²+1)/2. 8 of 8 blind.
- **The 122-pairing and the central 61 were never separate findings.** V4: de la Loubère pairs about exactly one centre, whose value is (n²+1)/2. Both are consequences of the constants, like 671 = 11 × 61 before them.
- **The sharp count passed**: exactly **(n−3)(n−4)·φ(n)²** pandiagonal constructions — **5600** at n = 11 and **12960** at n = 13, matching a prediction I rated at only 70%.
- **The square is delivered**: all 44 lines at 671, all 121 cells pairing to 122, 61 in the middle, and it is one of 5600.

## Potential leads for future research
- **[E32 what is left to force]** Nearly every numerical feature of the 11×11 square has now been shown **determined** — 671 = 11 × 61 (L4185), the three constant directions (L4201), the φ(n) count (L4205), the gcd(n,6) obstruction (L4209), and now the 122-pairing and the central 61. **Make a single list of the square's features and mark each determined or open.** My expectation is that nothing numerical is left open, which would be worth stating plainly in one place.
- **[E33 pick among the 5600]** With 5600 pandiagonal constructions at n = 11, further conditions can be imposed for free. Candidates: constant sums on the 11 "knight" directions, or on each of the 11 sub-squares. Pre-register which extra condition to try and whether it is compatible before searching.
- **[E31 beyond linear]** Still the honest boundary: everything in L4205–L4213 is exhaustive over *linear* constructions only.
- **[E16, E17, E4 carried]** The short note; T as a character sum; the L4177 starting-point bias.
- **[E19, E20, A6, A7, A8 carried]** Inert vs split as a tuning; the six-fold collision; even-n Tonnetz over-count; OEIS lookups by hand; the nanotorus catalogue.
