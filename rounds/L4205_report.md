# DCF L4205: the count is exactly φ(n), and the construction's determinant is the whole invariant — φ(n)²·∏_{ℓ|gcd(D,n)} ℓ/(ℓ−1) for any linear magic square, blind-exact in 440 cases, with the gcd(n,6) pandiagonality condition falling out (blind 4 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4205_count.txt`, SHA-256 `5f9235ed…7cdc`, hashed, committed and pushed before any blind computation.
**Raw output:** `rounds_out/L4205_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4205_grade_output.txt`.

**Leads closed:** **[E24]** the closed-form count · **[E25]** other constructions. Both are now theorems.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The count is φ(n), and the reason is a determinant [P][B]
A **linear construction** is a pair of forms **u = a₁p + b₁q**, **v = a₂p + b₂q**, with determinant **D = a₁b₂ − a₂b₁**. A direction (p,q) gives an offset-independent loop sum exactly when both forms are units mod n. So the count is the number of pairs mapped to unit-unit by the matrix — and:

> **When gcd(D, n) = 1 the map is a bijection on (ℤ/n)², so the count is exactly φ(n)² pairs, and φ(n) lines after dividing by the free action of the units.**

**For de la Loubère, D = 1·2 − 1·1 = 1 — a unit mod every n.** That is the whole explanation of why its count is *always* maximal:

> **The de la Loubère square has exactly φ(n) constant-sum directions, for every n.**

**Blind: 55 of 55 orders n = 26…80**, pairs = φ(n)² and lines = φ(n) in every one. At n = 45 that is **24** directions — which is why (1,3) was constant there even though (1,1) had died.

## 2. The general law, including the singular case [P][B] — this closes [E25]
When a prime ℓ divides both D and n, the two forms become **dependent mod ℓ**, and the two conditions collapse into one. Counting mod ℓ gives ℓ(ℓ−1) pairs instead of (ℓ−1)². Hence:

> **count = φ(n)² · ∏_{ℓ | gcd(D, n)} ℓ/(ℓ−1)**, and **0** if either row vanishes mod such an ℓ, since then one form is never a unit.

| | prediction | result | verdict |
|---|---|---|---|
| **S1** | de la Loubère: pairs = φ(n)², lines = φ(n) | **55/55** | **PASS** |
| **S2** | (1,1) constant iff gcd(n,6) = 1; (1,−1) constant for no n | **55/55** | **PASS** |
| **S3** | the closed form holds for every matrix and order | **0 disagreements in 440 cases** | **PASS** |
| **S4** | gcd(D,n) = 1 gives exactly φ(n)², no exceptions | **350/350** | **PASS** |

**S3 was the real test and I rated it 75%**, flagging prime powers dividing both D and n as the part I was least sure of. **All 90 singular cases agree**, including n = 27 = 3³ (486 vs φ² = 324) and n = 54 = 2·3³ (486) with D = −3. **The ℓ/(ℓ−1) factor does not depend on the exponent** — only on which primes are shared.

**One thing worth stating plainly, because it is counter-intuitive [P]:** a *singular* determinant gives **more** pairs, not fewer — 486 against 324 at n = 27. That is not a bonus. The two independent conditions have merged into one, so the constraint is weaker; what is lost is the independence of the two digit components, which is what made the square magic in the first place.

## 3. The pandiagonality condition falls out [P][B][L]
For the diagonal (1,1), the coefficients are **p + q = 2** and **p + 2q = 3**. So:

> **(1,1) is constant iff gcd(2, n) = 1 and gcd(3, n) = 1, that is, iff gcd(n, 6) = 1.**

**Blind: 55 of 55.** That is exactly the condition in the classical theorem that **pandiagonal magic squares exist only for n coprime to 6**.

**But I am claiming the coincidence, not the theorem [D].** Mine is a statement about *one construction's* diagonal; the classical result is about the existence of *any* pandiagonal square of that order. The conditions agree because the de la Loubère coefficient pair happens to be (1,1 | 1,2), putting a 2 and a 3 in exactly the two slots. **The agreement is an explanation of why this construction fails where it does, not a proof of the general non-existence.**

**And the anti-diagonal is settled for good:** for (1,−1) the u-coefficient is **p + q = 0**, never a unit. **It is constant for no n whatsoever** — 55 of 55. The n distinct values seen in every earlier round were not an accident of the orders tested.

## Summary
- **The de la Loubère square has exactly φ(n) constant-sum directions, for every n**, because its determinant D = 1·2 − 1·1 = 1 is a unit mod every modulus, making (p,q) ↦ (u,v) a bijection. Blind: 55 of 55 orders, pairs = φ(n)² and lines = φ(n). **[E24] closed.**
- **The general law is φ(n)²·∏_{ℓ|gcd(D,n)} ℓ/(ℓ−1)**, with 0 when a row vanishes. Blind: **0 disagreements in 440 (matrix, order) cases**, including all 90 singular cases and the prime-power subset I had flagged as weakest. **The exponent does not matter — only which primes are shared. [E25] closed.**
- **The determinant is the whole invariant.** Everything about which directions are constant reduces to D and its common primes with n.
- **A singular determinant yields more pairs, not fewer**, because two conditions merge into one. What is lost is the independence of the digit components.
- **gcd(n, 6) = 1 falls out** as the (1,1) condition, matching the classical pandiagonality condition — claimed as a coincidence of coefficients (a 2 and a 3 in the two slots), not as a proof of the general theorem.
- **The anti-diagonal (1,−1) is constant for no n at all**, since its u-coefficient is identically 0.

## Potential leads for future research
- **[E28 build a maximal square]** The rule now runs forwards: pick a coefficient matrix with unit determinant and *choose* which directions are constant. Pre-register a target set of directions for some n coprime to 6, construct the matrix, and verify the square is constant on exactly that set. This turns the whole thread from analysis into construction.
- **[E29 the magic condition itself]** φ(n) counts constant *directions*, but not every linear construction yields a magic square — some give repeated entries. Characterise which (a₁,b₁,a₂,b₂) give a genuine permutation of 1…n², and check whether unit determinant is also the criterion there.
- **[E26 the two 3's]** Now largely answered: the 3 in this thread is the coefficient sum 1 + 2, which the L4205 proof makes self-contained. **The ℤ[ω] ramification reading has no role and the collision-register entry should be marked settled** unless someone objects.
- **[E16, E17, E4 carried]** The short note; T as a character sum; the L4177 starting-point bias.
- **[E19, E20, A6, A7, A8 carried]** Inert vs split as a tuning; the six-fold collision; even-n Tonnetz over-count; the OEIS lookups by hand; the nanotorus catalogue.
