# DCF Scan 07: A Rigorous Plan for Researching Quarantined Data
### Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 4 December 2026 (round L4001)

**What "quarantined" means here.** Any content produced by an external LLM (Grok, Perplexity, Gemini, GPT) or pasted from one. The rule also covers Claude's own earlier output, and any document that claims execution it cannot show.

**The standing rule:** untrusted until recomputed.

**The goal of this plan:** move from "quarantine everything" to "**measure** everything". Every claim gets a ledger row, a test, a recorded result and a per-source, per-type pass rate.

---

> **Governing document.** The backlog is already pre-registered in `preregistrations/PREREGISTERED_L4001_quarantine.txt`, frozen on 3 Dec 2026 and hashed in LEDGER.md. That file sets hypotheses Q1–Q5, the class letters A–G and the release rule. **It takes precedence over this file wherever they differ.** The harness is `quarantine/dcf_claimcheck.py`.
>
> The type letters in §3 below are a working sketch. When rows are scored, map them onto the frozen classes:
> - frozen A = this file's D;
> - frozen B = this file's A + B + C;
> - frozen D = this file's E;
> - frozen E = this file's F;
> - frozen G = this file's G.
>
> The 20-claim pilot in §2 was run after that freeze but was **not** pre-registered. Like the 29-claim pilot in `plans/L4001/`, it is **development data only** and is excluded from the Q1–Q5 tests.

## 1. Inventory (what is in quarantine now)
| document | size | position-type phrases | p-value / σ phrases | "verified / ran / sandbox" tells | first-occurrence phrases |
|---|---|---|---|---|---|
| Grok GARY'S DCF progress | 433 KB | 28 | 63 | 11 | 10 |
| Perplexity 10-26-2026 | 325 KB | 1 | 24 | 0 | 1 |
| Perplexity 10-7-2026 | 378 KB | 7 | 5 | 0 | 13 |
| Perplexity 10-6-2026 | inline | many (reciprocal audits) | several (Fisher, Bonferroni, Monte Carlo) | 0 | many |
| Older: the E8 document, the 44/77 chart, the mucus/proline document, "AVTER/ILMAHP/Device #1" | — | — | — | — | already audited: fail and stay quarantined |

These counts come from regex scans on 4 Dec 2026. They locate claims; they are not themselves claims.

## 2. Pilot already run (round L4001): 20 Grok claims
`scan/quarantine_pilot/pilot_grok_L4001.py`, with its output committed.

**Result: 20 of 20 PASS.** The claims covered periods, digit sums, positions of 5s and first positions in 1/49, 1/71, 1/127, 1/133, 1/229, 1/563, 1/937 and 1/9697. One convention fix was applied as part of the test: the stated "0-based 156" was converted to 157.

**How to read this honestly:**
- **I chose claims that were easy to parse.** That is selection bias toward simple arithmetic.
- **Many of these numbers may be Gary's own inputs echoed back by Grok.** The source of each claim has to be recorded (§3, field `origin`).
- **It contrasts with audits 19 and 23 (0/n).** Those failures sat in **interpretive and statistical** claims, internally contradictory tables, fabricated p-values and false molecular weights, not in simple digit arithmetic.

**Working hypothesis (to test, not assume):** the pass rate depends far more on *claim type* than on *source*. The plan therefore stratifies by type.

## 3. The claim ledger (one row per atomic claim)
File: `scan/quarantine/LEDGER_quarantine.csv`.

| field | content |
|---|---|
| `qid` | Q-source-line-k (e.g. Q-GROK-2335-3) |
| `source`, `sha256` | the document and the hash of the frozen copy |
| `quote` | the exact text, unedited |
| `origin` | Gary-input echoed / model-generated / unclear |
| `type` | A position · B period/digit-sum · C first-host (minimality) · D exact arithmetic or factorisation · E statistical (p, z, σ) · F physical constant or measurement · G citation · H interpretation (no test possible) |
| `convention` | A / leading-3 / 0-based / unstated |
| `test` | the script and function used |
| `expected`, `found`, `verdict` | PASS / FAIL / CONVENTION-ONLY / UNTESTABLE |
| `notes` | for example "a correct nearby fact"; this is recorded as a **new** row, never as a correction of the old one |

## 4. The pipeline (one round per batch of ~50 claims)
1. **Q0, freeze.**
   - Copy the document into a new directory, `scan/quarantine/<doc>/`.
   - Record its SHA-256 in `LEDGER.md`.
   - Any Python that reads it runs with `-I`.
2. **Q1, extract.**
   - A regex pass finds candidates; a manual pass splits compound sentences into atomic claims.
   - **Every** claim in the chosen section goes in, not only attractive ones. That removes the selection bias of the pilot.
3. **Q2, pre-register.**
   - Before testing, write `PREREGISTERED_L####_quarantine.txt` with the batch, the predicted pass rate by type, and the stopping rule (e.g. "whole section quarantined if any type-E claim is fabricated").
   - Hash it into the LEDGER and commit.
4. **Q3, test by type:**
   - **A** → the mpmath rule (dps 12 000; X computed after dps is set; search the first 9000 digits only; raise dps for deeper positions).
   - **B** → exact long division.
   - **C** → an exhaustive search over n below the claimed host, cyclic convention, boundary-crossing included.
   - **D** → exact integers (sympy).
   - **E** → recompute the null if its definition is given. Otherwise the verdict is UNTESTABLE, and the claim may never be cited.
   - **F** → NIST / CODATA or a primary source only. A **G** claim must be read in the cited paper itself.
   - **H** → labelled, never scored.
5. **Q4, commit before grading.** The tool output is committed first, then graded.
6. **Q5, grade and report.** Report pass rate by source × type × origin, with Wilson 95% intervals.
7. **Q6, promote.** Only PASS rows of types A–D (and F with a primary source) may enter a manuscript, each with its `qid` cited.

## 5. Auto-quarantine triggers (whole document, kept from audit policy v4–v6)
- A fabricated band, "Device #n" or undefined ratio.
- A previously retired claim brought back.
- p < 10⁻²⁰ with no null.
- "Verified via Python / sandbox" next to a number that fails.
- Two versions of the same table that disagree.
- A citation that does not contain the claim.

Triggered documents are still **measured**, so the error rate is known, but nothing from them is promoted.

## 6. Metrics that make this rigorous
- **Pass rate per claim type**, which is the main outcome. The pilot hypothesis: A–D high, E–H low.
- **Echo rate.** The share of model claims that are Gary's inputs restated. A high echo rate means the model's own contribution is lower than it looks.
- **Convention error rate**, e.g. 0-based vs 1-based (1/4989 was off by one throughout).
- **Rescue yield.** How many FAIL rows had a correct nearby fact (new row). Example: the 8240128 flag was reversed once Gary supplied the derivation (L431).
- **Per-source table**, so that "Grok vs Perplexity vs Claude" is a measured comparison, not a reputation.

## 7. Schedule (proposed)
| round | batch | size |
|---|---|---|
| L4005 | Grok document, lines 2300–2400 and 4330–4470 (reciprocal and nucleotide sections), **every** claim | ~60 |
| L4009 | Grok document, statistical (type E) claims, all 63 phrases | ~40 |
| L4013 | Perplexity 10-26 and 10-7, all type A–D claims | ~50 |
| L4017 | Perplexity 10-6 (reciprocal audits), as a **control** (it was itself an audit) | ~50 |
| L4021 | write-up: "Cross-LLM numerical claims: a stratified verification audit", a section of the protocol/methods paper | — |

**Tooling:** phone option 8 (the claims inbox) runs type-A checks on a pasted reply. Lead T-4 extends it to types B and C, so Gary can quarantine-test on the phone.

## Summary
- Quarantine becomes a measurement programme: freeze, extract every claim, pre-register, test by type, commit, then grade.
- The first pilot passed 20/20 on simple Grok arithmetic. Past failures were interpretive and statistical claims, so the plan stratifies by claim type and tracks how many claims are Gary's own inputs echoed back.
- Only PASS rows of testable types can enter a manuscript.

## Potential leads for future research
- **[Q-1, L4005]** The first full-section batch (removes the pilot's selection bias).
- **[Q-2]** The type-E batch: every p-value and σ in the Grok document.
- **[Q-3]** The echo-rate measurement against Gary's own earlier messages (needs the master list; lead L1895).
- **[Q-4]** Claims inbox v2 for types B and C (T-4).
- **[Q-5]** A methods-paper section built on the stratified results.
