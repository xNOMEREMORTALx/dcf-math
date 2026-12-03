# A plan to research quarantined data rigorously: claim-level triage, an exact-check harness, and pre-registered rescue rates
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 3 December 2026 (round L4001)

**The problem.** Since L324 the project has quarantined whole documents from other LLMs (Grok, Perplexity, Gemini, GPT) once they showed fabrication signs: placeholder values, invented acceptance bands, "ran in sandbox", p < 10⁻¹⁰⁰, imaginary devices. That kept the record clean. But it also locked away correct arithmetic, and it never measured *which kinds* of claim fail.

**The proposal.** Quarantine **claims**, not documents. Break every quarantined file into atomic claims, check each one with code, and release only what passes. A document stays quarantined as a whole, and its verified pieces enter the record with their provenance.

---

## 1. Pilot result (this round): the case for claim-level triage
I ran 29 atomic claims through the new harness `dcf_claimcheck.py` (output `pilot_out.csv`).

| source | claims | pass | what failed |
|---|---|---|---|
| **Grok "DCF progress" file** (quarantined) | 12 positional/period/Fibonacci-residue claims | **12/12** | nothing; e.g. "937" at 528 in 1/937, "45" at 45 in 1/9697, F₅₉₉ ≡ 401 (mod 10⁴) |
| Water prime 937 (Grok part) | 3 | 3/3 | |
| Perplexity 10-6 | 6 | 4/6 | π digits 210–246 sum to 168, not 137; D(86) = 163, not 180 |
| your own notes (My theories) | 8 | 6/8 | 1/153 columns (65, not 56); 61 is the 18th prime |

**The lesson:**
- **The same quarantined Grok file is 12/12 on raw lookups,** while its simulation outputs ("fidelity 1.000000", "LSPR sidebands at 2485 Hz", "Device #1 confirmed") are fabricated by construction. Audits 19, 23 and 26 found 0/n on *numerical tables and statistics*; lookups behave differently.
- **So the error rate depends on the claim type far more than on the source.** That is the hypothesis to test properly (§5).

## 2. Inventory: Phase 0
| step | output |
|---|---|
| List every Track B / quarantined file: project docs (Grok progress, Perplexity 10-6, 10-7, 10-26 logs, "Mapping the territory", "Framework architecture", "Plasmonic metals / 1231 chain", "Cesium", "Hyperfine framework factors", "Unsolved math and light", "Entangled images", "Reduced 11 × 11 grid BCI", the Grok parts of "Water prime 937"), Drive files (`Zinc_Fingers_.txt`, the AVTER/ILMAHP/Device #1 files, the Triangle file of L3537), and any Drive folder of old LLM logs | `quarantine/INVENTORY.csv`: file, source model, date, SHA-256, size, how it entered |
| Mark provenance: which model, which date, whether it was given Gary's numbers as input | a provenance column (input-echo claims are expected to pass more often) |
| Freeze the inventory before extraction | a SHA-256 of `INVENTORY.csv` in the ledger |

## 3. Extraction and classification: Phase 1
Each document becomes rows in `quarantine/claims_<file>.csv` (id, source, type, args, claimed, quote, line).

| class | examples | how it is checked |
|---|---|---|
| **A. Exact arithmetic** | sums, products, factorisations, prime indices, D(n), G(n) | harness types `expr`, `factor`, `prime`, `primepi`, `D`, `G` |
| **B. Positional** | "s at position N in X", periods, reciprocal digit sums | `const_pos`, `const_sum`, `recip_*` (the mpmath rule, Convention A) |
| **C. Determined** | midpoints, period endings, block sums, "every column sums to 18" | true, but forced by a theorem; tagged "determined", never "found" |
| **D. Statistical / rarity** | z-scores, p-values, "unique", "only", "first" | rerun the full population with a stated null; pre-registered if it is new |
| **E. Physical / chemical** | masses, frequencies, wavelengths, lattice constants | a cited primary source (CODATA, NIST, PubChem, UniProt); unit dependence noted |
| **F. Execution / fabricated** | "ran in sandbox", fidelity ≥ 0.99, hardware lines, "verified via Python" without code | **automatic reject**; logged as a tell |
| **G. Citation** | "X et al. showed …" | fetch the source; check that it says what is claimed |

**Extraction rule:** one claim per row, verbatim quote kept, no interpretation. Where a claim is ambiguous (convention, range), the row is marked "needs rule". No guessing of the rule in Gary's favour or against it.

## 4. Verification: Phase 2
1. **Run the harness** on classes A–B (`python3 dcf_claimcheck.py claims.csv > checked.csv`).
2. **A second implementation** for every class-B pass that will enter a manuscript: an independent script (different code path, e.g. sympy `Rational` long division vs Python integer division). It catches harness bugs, as L3165's column slip showed.
3. **Class C:** match against the determined-quantities list (16 items, Master Formulas §12).
4. **Class D:** full-population reruns; any new statistical question is pre-registered first.
5. **Class E/G:** source lookup with a citation in the row.
6. **Blind spot-check:** a random 10% of passes is re-verified by hand or a third method, to estimate the harness's own error rate.

## 5. Pre-registered hypotheses for the backlog (to be frozen before Phase 2 starts)
| id | hypothesis | target |
|---|---|---|
| **Q1** | Pure lookups (class B) from external LLMs pass at ≥ 80% | per-source rates with 95% intervals |
| **Q2** | Class D claims (p-values, z-scores) from external LLMs reproduce at ≤ 10% | |
| **Q3** | Class F claims are 0% verifiable | by definition; reported as a count |
| **Q4** | Claims that only echo numbers Gary supplied pass more often than claims the model introduced | a paired comparison within documents |
| **Q5** | The class predicts failure better than the source does | logistic regression of pass/fail on class and source; compare fits |

The frozen file is `PREREGISTERED_L4001_quarantine.txt`, published in the dcf-math ledger with this plan.

## 6. Release rules: Phase 3
- **A claim leaves quarantine** only if it passes and, when it will be used in a manuscript, passes a second implementation.
- **Released claims** enter `quarantine/RELEASED.csv` with: source document, quote, check method, harness SHA, date.
- **Documents never leave quarantine as a whole.** The fabricated parts (class F, invented bands, imaginary devices) stay marked.
- **Failures are logged permanently** in `quarantine/FAILED.csv`, with the correct value. These feed the methods paper's failure-mode table.
- **Flag reversals** (a claim first marked wrong, later found right) are recorded explicitly, as policy v5 requires.

## 7. Output for the methods paper
- **Per-class verification rates,** the main table: e.g. lookups vs statistics vs execution claims.
- **A taxonomy of fabrication tells,** with frequencies.
- **The finding that quarantine by claim type loses less true information than quarantine by document,** measured, not asserted.

## 8. Schedule
| phase | work | size |
|---|---|---|
| 0 | inventory and hashes | one session |
| 1 | extraction, about 20 documents | 1–2 claims per line of numbers; 3–5 sessions, extract-first to save project space |
| 2 | harness runs plus second implementation | minutes per file once extracted |
| 3 | release ledger, failure log, methods-paper table | one session |

## 9. What you can do
- **Confirm the inventory list** (§2), and add any Drive files that are LLM outputs.
- **For ambiguous claims, give the rule** (e.g. the 846 sum, the 216-cube layout).
- **Keep sending new external claims,** but as a list of single claims, one per line. They go straight into the harness.

## Summary
- **The change:** quarantine claims, not whole documents. Each quarantined file is split into atomic claims, each claim is classed (arithmetic, positional, determined, statistical, physical, fabricated, citation) and checked with code or a source, and only passes are released, with their provenance.
- **The pilot already changes the picture.** A quarantined Grok file is 12/12 on plain lookups, while its simulations are fabricated; Perplexity and your own notes each had two errors in six to eight claims.
- **The harness exists** (`dcf_claimcheck.py`), and the hypotheses about which claims fail are frozen before the full backlog is run.

## Potential leads for future research
- **[Q-Phase0]** The inventory, hashed.
- **[Q-Phase1]** Extract the Grok progress file and the Perplexity logs first (largest, most numerical).
- **[Q-harness+]** Add claim types: Pisano period, `transl_except`-style genome lookups, and chemical formula masses from atom counts.
- **[Q-paper]** The per-class verification table for the methods paper.
