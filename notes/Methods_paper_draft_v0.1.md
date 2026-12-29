# Pre-registration at the scale of one person and an AI: what 294 frozen rounds taught about checking numerical claims
### Methods paper, draft v0.1 · Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 28 December 2026
*Working title. Target: arXiv (stat.OT / cs.AI), then a methods venue (e.g. Royal Society Open Science, PLOS ONE methods, or the Journal of Humanistic Mathematics for the number-theory half). Not for medical use.*

**Status:** skeleton plus first-pass text. Every number below is from the two public repositories, `xNOMEREMORTALx/dcf-math` and `dcf-genefinder` (Zenodo 10.5281/zenodo.24234794 and 10.5281/zenodo.24234985). Numbers marked **[to verify]** must be recomputed by script before submission.

---

## Abstract (draft)

An independent researcher worked with large language models (LLMs) for two years on number theory, genomics and chromatin structure. Every testable claim was handled by one protocol:
- predictions, data and pass rules were written down and frozen;
- they were SHA-256 hashed into a public ledger and pushed before any data were downloaded;
- each round was run, its raw output committed, and a separate grader applied literally.

The two repositories hold **294 pre-registrations**. The running record is **778 of 1,067 predictions passed, plus 3 split**, as of 24 December 2026 **[to verify: + L4305–L4329, 32 graded / 20 passed, pending reconciliation]**.

We report what the protocol caught that informal checking would not have:
1. **Fabricated positions.** Numerical claims produced by other LLMs ("string S occurs at position N of constant X") failed verification at rates near 100% in three audits.
2. **Self-inflicted errors.** Selection rules failed in ways that only a frozen, logged rule could expose.
3. **Mirage effects.** Correlations on tiny samples were refused by an automatic pre-flight check.
4. **Voided rounds.** Quality gates fired, and the void rounds are part of the record.

We also report a first look at the **calibration of AI-stated prior probabilities**: on 32 pre-registered predictions, the stated priors expected 22.1 passes and 20 were observed (Brier 0.209).

The protocol costs minutes per round and requires no institution. We argue that it is the minimum standard for any LLM-assisted numerical work.

---

## 1. Introduction

LLMs are fluent and fast at producing numerical "patterns". Many of those patterns are false, and the falsehoods are hard to spot because they look like the true ones.

This project began as a search for meaning in digit positions, reciprocal periods and figurate numbers. It became, out of necessity, a study of how to tell a real result from a generated one.

**The central lesson** is not that LLMs are unreliable. Their reliability is **unknown until checked**, and checking must be designed so that neither the human nor the model can adjust it after seeing the answer.

**Contributions:**
1. A complete, public, low-cost protocol (§2).
2. Audits of cross-LLM numerical claims (§3).
3. A catalogue of the protocol's own failure modes, and how each was closed (§4).
4. A prospective calibration study of AI-stated priors (§5).

## 2. The protocol

1. **Number the round.** L####, in steps of 4. Check both ledgers first: L4001 was once used twice, which taught this step.
2. **Freeze before computing.** Write `PREREGISTERED_L####_*.txt`. It names the data (by accession and md5 where known), the method, every numeric prediction, the pass rule, and (since L4305) a stated probability for each prediction.
3. **Pre-flight.** `tools/dcf_preflight.py` refuses a pre-registration with:
   - no explicit pass rule ("pass iff …");
   - no numeric thresholds;
   - a correlation resting on fewer than 10 points (rule E84, added after L4289/L4293 produced "correlations" that vanished).
4. **Hash and push.** SHA-256 of the pre-registration, harness and grader go into `LEDGER.md`, then commit and push, before any data are downloaded or scored. The push timestamp is the proof of order.
5. **Run.** Commit the raw output before grading.
6. **Grade literally.** A separate grader script is applied as written. A parser-only fix is allowed as "amendment a", and the original output is kept.
7. **Failures stand.** If a quality gate fails, the round is **void**, not repaired. Seen data are development data and never re-scored as blind.
8. **Freeze sets as explicit lists.** Gene sets are name lists, never regular expressions: a regex silently admitted *GRINA* into a glutamate-receptor set (L4117).

**Cost:** a typical round needs 3 files of 50–150 lines and two pushes. Compute ranges from seconds to about 30 minutes.

## 3. Auditing numerical claims from other LLMs

**3.1 Positional claims.** The project's standing rule is that a claim "X contains S at position N" is checked with mpmath at 12,000 digits before it is recorded.

| audit | source | claims | verified |
|---|---|---|---|
| 19 | √2, √11, √13, √19 first-occurrence table | 4 | **0** (true positions 5–125× later, or absent) |
| 23 | doubled-zero palindrome catalogue | 36 | **0** |
| 26 | cross-LLM Fibonacci file | several | key claims false (4181/89 "exact"; "1/109 stacking" was actually 88/109) |
| 2026-12-03 π dossier | mixed (project notes + external) | 57 | 52 pass; 5 fail or convention-dependent, incl. external "555555 at π 1,937,511" (true first: 244,453) |

**[to verify]:** rebuild these counts from the audit files with `quarantine/dcf_claimcheck.py`.

**3.2 Signatures of fabrication.** These tells recurred across audits:
- claims of having executed code ("verified in sandbox");
- implausible precision (fidelity ≥ 0.99, p < 10⁻¹⁰⁰);
- citations to works that do not contain the claim;
- **direction bias**, where claimed positions were systematically *earlier* than true positions (audit 19, 4 of 4).

**3.3 The model checking itself.** The same rule applies to the assisting model. Several of its own figures were corrected by the protocol:
- '676' at π position 117 (true: 590);
- '9697 absent below 50,000' (true: 34,132).

## 4. How the protocol failed, and how each failure was closed

| failure | round | what happened | fix |
|---|---|---|---|
| shallow data | L4305 | the selection rule picked two maps under the loop floor | void; size proxy added |
| leaky exclusion | L4309 | name-based exclusion let two T-cell subtypes through | lineage-aware ontology exclusion (L4313+) |
| over-exclusion | L4313 | the organ clause left one eligible map | void; clause dropped (L4317) |
| regex gene set | L4117 | *GRINA* entered a receptor set | sets frozen as name lists |
| tiny-sample correlation | L4289, L4293 | correlations on < 10 points proved mirages | pre-flight E84 |
| duplicate round number | L4001 | used twice | check both ledgers first |
| reference mismatch | L4329 | two maps' anchors barely overlapped the references | QC gate voided them as designed |

**The point for readers:** every one of these failures is visible *only because* the rule was frozen and the run logged. In informal analysis each would have been fixed silently, and the fix would have been indistinguishable from p-hacking.

## 5. Calibration of AI-stated priors (prospective)

Since L4305, each pre-registration states a probability for each prediction, written by the assisting AI before data. Scored so far (L4309–L4329, 32 graded predictions):

| stated p | n | observed pass rate |
|---|---|---|
| 0.30–0.40 | 4 | 0.00 |
| 0.60 | 5 | 0.80 |
| 0.70 | 7 | 0.71 |
| 0.75 | 3 | 1.00 |
| 0.80 | 10 | 0.60 |
| 0.85 | 3 | 0.67 |

- **Expected passes:** 22.1. **Observed:** 20.
- **Brier score 0.209,** against 0.250 for always-0.5 and 0.234 for the base rate.
- The priors were mildly informative and mildly overconfident at the high end.
- **n is far too small for conclusions.** The design is the contribution: a public, timestamped stream of AI priors scored against frozen outcomes. Report again at n ≥ 200.

## 6. Discussion (notes)

- **What the protocol is not.** It is not a guarantee of truth: a pre-registered prediction can pass by chance (~5% per test at the thresholds used). It is a guarantee of *order*: predictions provably came before data.
- **Why it suits LLM work.** LLMs make it cheap to generate hypotheses and expensive to know which are real. Pre-registration moves the cost to the cheap side.
- **The negative record is the asset.** About a quarter of predictions fail, and void rounds and retirements are kept. That is what makes the passes credible.
- **Limits:**
  - one researcher;
  - rounds are not independent (shared references, shared code);
  - stated probabilities began late;
  - some early rounds predate the pre-flight check.

## 7. Data and code
Both repositories, MIT-licensed, Zenodo-archived. Ledger: `preregistrations/LEDGER.md` in each. Tools: `dcf_preflight.py`, `dcf_claimcheck.py`, round harnesses in `tools_dev/` and `tools/`.

---

## Summary
This is a first draft of the methods paper. Its thesis is that a frozen, hashed, pushed pre-registration, followed by literal grading and void rounds that are kept, is a cheap and sufficient discipline for LLM-assisted numerical research. Its evidence:
- 294 pre-registrations and a 778 of 1,067 running record;
- cross-LLM positional audits at or near 0% verification;
- seven documented failure modes of the protocol itself, each closed by a rule;
- a new prospective calibration study of AI-stated priors (first 32: Brier 0.209, mildly overconfident).

## Potential leads for future research
- **[MP1 recompute]** Script every **[to verify]** number from the repos: round count, record, audit tallies via `dcf_claimcheck.py`.
- **[MP2 benchmark]** Rebuild the labelled claim set (the old numpattern idea) from the audit files as a CSV for `dcf_claimcheck.py`. Publish it as a public benchmark of LLM numerical claims.
- **[MP3 calibration stream]** Keep stating per-prediction probabilities in every pre-registration; add a script that recomputes the calibration table from the ledger.
- **[MP4 related work]** Cite the pre-registration literature (Nosek et al. 2018, *PNAS*; registered reports) and LLM hallucination surveys. Position this as pre-registration for a solo researcher working with an AI.
- **[MP5 outside reader]** One statistician and one working mathematician, before arXiv.
