# 00 · INDEX — Deep Scan of `constantterm/gln`

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**What this is:** a structured intake of the GitHub repository `constantterm/gln` (Lean 4 library claiming Langlands reciprocity for GL_n over number fields, the grand Riemann hypothesis and related results), prepared from the repository's path tree, its statement file `Challenge.lean`, its build files and entry modules, and public audit pages. **Not downloaded:** the ~129,000 proof files (the kernel export alone is 99.7 GB). **Not done:** compiling or checking any proof (no Lean toolchain in this workspace).

## Files
| file | contents |
|---|---|
| `00_INDEX_and_overview.md` | this page |
| `01_repository_facts_and_build.md` | identity, README, toolchain, lakefile, comparator, Sutherland's verification table, hashes, reproduction steps, context |
| `02_file_inventory.md` | all 129,503 paths: top-level and second-level counts, folder readings |
| `03_the_29_headline_theorems.md` | the 29 `Results.*` statements verbatim, index with line numbers and entry modules, plain-language glosses |
| `04_key_definitions_verbatim.md` | 35 key definitions copied from the file (local Langlands data, Rep/Fam, completed L, grand Riemann, Ramanujan, Maass 1/4, Sato–Tate, section conjecture, shtukas …) |
| `05_declaration_inventory.md` | counts of declarations by kind and namespace root (72), cross-checks, all 733 structures/classes by namespace |
| `06_audit_and_open_questions.md` | digest of the public fidelity audits (issues #155, #179, #186, #231, #235), the atlas, independent checks, open questions |
| `07_DCF_relevance_and_leads.md` | integration assessment, reusable parts, what not to do, labelled leads |
| `08_formula_sheet_standard_math.md` | formulas found in the file (Laplace bound (n³−n)/24, Casimir, degree/conductor, RH definitions) and standard statements of each headline conjecture |

## Key numbers [VERIFIED unless marked]
| quantity | value |
|---|---|
| paths in commit tree | 129,503 (129,497 `.lean`, 6 other) |
| top-level source directories | 15 (largest: AnabelianGeometry 42,847; GaussianModel 26,908; ArtinConjecture 24,666) |
| `Challenge.lean` | 37,779 lines, 1,927,468 bytes, SHA-256 `7192667d…b54e1d` (matches published) |
| headline theorems | 29 (24 `Results.Main`, 3 `Results.Definitions`, 2 `Results.Beyond`) |
| comparator theorem names | 3,858 (29 + 3,829) [from `comparator.json`] |
| `sorry` / `axiom` / `native_decide` in challenge | 516 / 0 / 0 |
| declarations found by my parser | 5,223 (3,367 def, 689 structure, 438 theorem, 377 abbrev, 292 instance, 44 class, 10 lemma, 6 inductive) |
| structures + classes | 733 (equals the figure in audit issue #235) |
| distinct numeric literals in challenge | 22 (mostly 0, 1, 2) |
| Lean / Mathlib | v4.34.1 / rev `d13f23b7…` |
| lines of Lean (Sutherland) | 18,164,373 [SOURCED] |
| independent checks (29 Dec, 15:31 UTC) | 5 of 8 passed, 1 running, 2 no verdict, 0 rejected [SOURCED] |

## Ten-line summary
1. The repository exists, is Apache-2.0, anonymous, with a 393-byte README pointing to `Challenge.lean`.
2. It is a challenge/solution pair: 29 headline theorems stated with `sorry` in `Challenge.lean`; the proofs are in 129,496 other Lean files.
3. The headlines cover Langlands reciprocity for GL_n, Ramanujan/Selberg, grand Riemann (ending in Mathlib's `RiemannHypothesis`), Sato–Tate, Artin, Fontaine–Mazur, weight–monodromy, the section conjecture and Grothendieck–Katz p-curvature; five headlines restate others.
4. The challenge file is 37,779 lines of definitions on Mathlib (5,223 declarations, 733 structures/classes) with no extra axioms.
5. Independent kernel checks so far (Sutherland, MIT): none rejected, comparator unfinished; they establish proof-versus-statement match, not that statements mean what their names say.
6. Public audits find the audited statements faithful (13 of 15 names) with two flags (shtukas definition; projectivity in the Hasse–Weil clause) and 14 headlines still unaudited.
7. The file contains very few formulas: the Selberg-type bound (n³−n)/24 on GL_n eigenvalues (n=2 gives 1/4), a Casimir value, and the degree/conductor of Selberg-class functions.
8. It contains none of the DCF framework numbers.
9. Useful for DCF as a verification template, a formal RH target and as a model for formalising our own proved results.
10. Authorship is unconfirmed; status is *claimed, partially machine-checked, fidelity under review*.

## Sources
Sutherland verification page (math.mit.edu/~drew/gln/); GitHub: constantterm/gln (README, Challenge.lean, lakefile.toml, comparator.json, Results/*, issues #155 #179 #186 #206 #231 #235); KokunoYumeto/gln-atlas; moralomonte/rhexas-gln; press and aggregators (metavert.io, ai.info, officechai.com, vlsi.kr, ai-tldr.dev, mlq.ai); earlier-release context (arXiv 2611.38553, 2612.08225, zeli.app/HN thread on Sutherland's 41-statement check).

## Potential leads for future research
- **[I-1]** Re-read Sutherland's page when the comparator finishes. **[I-2]** Statement-fidelity review of the 14 unaudited headlines by a specialist. **[I-3]** Lean statements for DCF's own proved results (see `07`). **[I-4]** Obtain the solution proofs only if a specific module is needed (a sparse checkout of one directory is feasible; the whole export is not).
