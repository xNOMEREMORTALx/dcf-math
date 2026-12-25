# DCF L4249: we were not close to Riemann — but every claim this project has made about reciprocals reaching full period has been **GRH-conditional all along**, through Artin's conjecture. Base 10 gives 0.375815 against Artin's 0.373956. And my own correction formula was wrong: I dropped the Möbius factor, and the data caught it (blind 2 of 4)
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 24 December 2026

**Pre-registration:** `PREREGISTERED_L4249_artin.txt`, SHA-256 `6c1f46fc…8873`, hashed, committed and pushed before any density was computed.
**Raw output:** `rounds_out/L4249_tool_output.txt` (committed before grading). **Grade:** `rounds_out/L4249_grade_output.txt`.

**Labels:** **[P]** proved · **[V]** verified · **[B]** passed blind · **[L]** cited · **[D]** description only · **[✗]** false.

---

## 1. The news, checked rather than recalled [L]
Project policy treats any claim from any source as untrusted until verified, so I searched rather than answering from memory. **The claim is real and well documented:**

- **20 November 2026** — Levent Alpöge, a mathematician at Anthropic, announced an AI-assisted proof of the Riemann hypothesis developed with Claude, **including the generalized Riemann hypothesis for Dirichlet L-functions**.
- **21 November** — the Lean FRO and the Mathlib Initiative certified the Lean statement and proof.
- ***Science*** named AI in mathematics its **2026 Breakthrough of the Year**, citing it.

**Two caveats that belong in the record [D].** As of late November **no proof in ordinary mathematical prose existed** — Smale's problem list calls it *"formally proven but not yet digested"*. And a separate, weaker **August 2026** result had raised the proportion of zeros known to lie on the critical line from about **42% to over 66%**; that report said plainly it was *not* a proof.

## 2. Were we close? No [D]
**Nothing in L4153–L4245 bears on zeta zeros.** Our decimal-period work is about ord_n(b); the lattice work is about ℤ[ω] and the Tonnetz; the magic-square work is about linear constructions mod n. **None of it approaches RH, and I am not claiming any part of it contributed to or anticipated the result.** I pre-registered that denial before computing anything, so it cannot be softened after the fact.

## 3. But there is a genuine connection, and it runs the other way [P][B]
> **A prime p is full reptend in base b exactly when 1/p has period p − 1 — that is, when b is a primitive root mod p.** The density of such primes is the subject of **Artin's primitive root conjecture**, and **Hooley proved Artin's conjecture in 1967 assuming GRH.**

**So every statement this project has made about how often a reciprocal attains full period has been GRH-conditional the whole time, and we never said so.** That is new information about our own work, and it is the integration Gary asked for: **not that we were near Riemann, but that we have been standing on it.** If the certified proof holds, those density statements become unconditional.

**Measured below 10⁶, blind:**

| base | observed | Artin's constant | error |
|---|---|---|---|
| 2 | 0.373785 | 0.373956 | 0.000171 |
| 6 | 0.373879 | 0.373956 | **0.000077** |
| 3 | 0.374439 | 0.373956 | 0.000483 |
| 11 | 0.374949 | 0.373956 | 0.000993 |
| 7 | 0.374962 | 0.373956 | 0.001006 |
| **10** | **0.375815** | 0.373956 | 0.001859 |

**L1 passed: base 10 sits 0.0019 from Artin's constant.** So **roughly 37.4% of primes are full reptend in base 10** — the figure behind every "full period" statement in the catalogue.

**And L4 passed: perfect powers give exactly zero.** Bases 4 and 9 produced **no full reptend primes at all** among 78,496 tested, because a square is a quadratic residue and its order divides (p−1)/2.

## 4. My correction formula was wrong, and the data caught it [✗]
I pre-registered the Heilbronn–Lehmer correction as **A·(1 − ∏ 1/(q²−q−1))** for bases whose squarefree part d ≡ 1 (mod 4). **L2 and L3 both failed on it.**

> **Base 5: I predicted 0.354274. Observed 0.393447.** Off by **0.039** — and in the *opposite direction*, above Artin rather than below.

**The diagnosis is one missing factor.** The correction carries a **Möbius factor μ(d)** that I omitted:

> **density = A · (1 − μ(d)·∏_{q | d} 1/(q² − q − 1))**

For d = 5 and d = 13, μ(d) = −1, so the sign flips to **plus**. Restoring it:

| base | observed | my formula | with μ(d) | new error |
|---|---|---|---|---|
| **5** | 0.393447 | 0.354274 | **0.393638** | **0.000191** |
| **13** | 0.376733 | 0.371543 | **0.376368** | **0.000365** |

**Every one of the eight bases now matches to within 0.0019.** The failure stands — the formula in the frozen file is wrong — but the correct law is now in the record, verified against 78,496 primes per base.

**This is the method working as intended.** I wrote down a formula from memory, the arithmetic contradicted it, and the contradiction was specific enough to locate the missing factor. **That is exactly what the project's own policy demands of a claim from any source, including me.**

## Summary
- **The Riemann result is real**: Alpöge with Claude, 20 November 2026, Lean-certified the next day, **including GRH for Dirichlet L-functions**, and *Science*'s Breakthrough of the Year. **But formally certified is not yet digested** — no prose proof existed as of late November.
- **We were not close, and I said so before computing.** Nothing in this project bears on zeta zeros.
- **The real connection is downstream: full reptend primes are Artin's conjecture, which Hooley proved in 1967 *assuming GRH*.** Every claim here about reciprocals reaching full period has been **GRH-conditional all along**, unstated. That is the integration — we have been standing on it, not approaching it.
- **Base 10: 0.375815 observed against Artin's 0.373956.** About **37.4% of primes are full reptend in base 10**. Perfect powers give exactly **0** full reptend primes.
- **My pre-registered correction formula was wrong — I dropped the Möbius factor μ(d).** Base 5 was off by 0.039 and in the wrong direction. With μ(d) restored, all eight bases match to 0.0019. **The arithmetic caught my error, which is what it is for.**

## Potential leads for future research
- **[E51 label the GRH dependence]** Every catalogue entry that counts full-period reciprocals, or quotes a density of them, should carry a **"conditional on GRH (Hooley 1967)"** tag — and, if the certified proof stands, a note that the condition is now discharged. **This is a one-pass edit of `verified-results.md` and the manuscripts, and it is the single most useful thing to come out of this round.**
- **[E52 the corrected Artin law as a catalogue entry]** `density = A·(1 − μ(d)·∏_{q|d} 1/(q²−q−1))`, verified here against eight bases below 10⁶ to within 0.0019. Record it with the failure that produced it, since the wrong version is in a frozen pre-registration and must not be quoted from there.
- **[E53 does the proof reach Artin?]** The arXiv reference list for the Alpöge–Claude proof includes an item titled *"Artin's conjecture, Turing's method, and the Riemann hypothesis"*. **Check whether the certified Lean development actually discharges the GRH hypothesis in the form Hooley needs** — GRH for Dedekind zeta functions of the fields ℚ(ζ_q, a^(1/q)) — or only for Dirichlet L-functions, which would be weaker than Artin requires. **This is the question that decides whether E51's condition can be struck or merely annotated, and I do not know the answer.**
- **[E50, E48, E45, E40 carried]** The spectral boundary note; DNA ratios; the anomalous animation transition; the colour-template frame reader.
- **[E38, E39, E37, A6 reframed, E34, E32, E36, E16, E17, E4, E19, E20, A7, A8 carried]** As listed in `LEADS_consolidated_20261224.md`.

## Sources
- Alpöge, L., with Claude (Anthropic): announcement of an AI-assisted proof of the Riemann hypothesis including GRH for Dirichlet L-functions, 20 November 2026; Lean FRO and Mathlib Initiative certification, 21 November 2026.
- *Science*, 2026 Breakthrough of the Year: AI in mathematics, citing the Riemann proof.
- Anthropic, August 2026: partial result raising the proportion of zeros on the critical line from ~42% to >66%, explicitly not a proof of RH.
- Hooley, C. (1967). On Artin's conjecture. *J. reine angew. Math.* 225, 209–220.
