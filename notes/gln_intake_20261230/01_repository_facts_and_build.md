# 01 · Repository Facts, Build Configuration and Verification Record

**Compiled for:** Gary NOMEREMORTAL Mason · Digital Cosmos Framework · 30 December 2026

**Labels:** [VERIFIED] I read it from the file or path list myself · [SOURCED] taken from a public page (Sutherland, GitHub issues, press) and not re-checked by me · [UNVERIFIED] not checked.

## 1. Identity
- Repository **`constantterm/gln`** on GitHub; account `constantterm` (pseudonymous), made public 29 Dec 2026 [SOURCED]. Licence: Apache License 2.0 (`LICENSE` read) [VERIFIED].
- Tip of `main` as I cloned it: commit `9924a353b78b2920c20fdf585ae0e302d6206451`, Tue 29 Dec 2026 01:49:26 −0500, message "README" [VERIFIED]. Sutherland's verification was run on commit `2e2c0bfdd88e` [SOURCED]; I did not compare the two trees.
- Authorship: README signed "anonymous"; no author, paper or model is named. Press and social media speculate about Levent Alpöge and Claude; neither Alpöge nor Anthropic has claimed it [SOURCED, UNVERIFIED].
- Reported GitHub stars at one aggregator: 1,172 [SOURCED].

## 2. The README, in full (393 bytes) [VERIFIED]
```
12/25/66–12/25/26,\
anonymous,\
Langlands reciprocity, Ramanujan, Selberg, etc. for $\mathrm{GL}_n$ over number fields, algebraicity of $\lambda = 1/4$ Maass forms, grand Riemann, Riemann and automorphy for motives, Fontaine–Mazur for abelian varieties, etc. may be found in [`Challenge.lean`](Challenge.lean). Eclectic fun, too: cusp forms as covers, and play with anabelian reciprocity.
```
The dates 12/25/66–12/25/26 are read by commentators as a sixtieth-anniversary nod to Langlands's Christmas-1966 work [SOURCED].

## 3. Contents at a glance [VERIFIED]
| item | value |
|---|---|
| paths in the tree | 129,503 (129,497 `.lean` + 6 other) |
| Lean source files other than `Challenge.lean` | 129,496 |
| lines of Lean (Sutherland's count for 2e2c0bf) | 18,164,373 [SOURCED] |
| `Challenge.lean` | 37,779 lines (`wc -l`; 37,779 per Sutherland), 1,927,468 bytes |
| headline theorems | 29 in `namespace Results`, plus 3,829 auxiliary theorem names in the comparator list |
| `sorry` | 516 in `Challenge.lean` only (comparator stubs) |

## 4. Toolchain and dependencies [VERIFIED]
- `lean-toolchain`: `leanprover/lean4:v4.34.1`.
- `lakefile.toml`: package `gln`; single `require`: **Mathlib** at git rev `d13f23b723b8a846827a245b89c10fc7d3f11612`; **53 `lean_lib` targets** with names like `s0_L0 … s22_one` (layered by build stage) and eight default targets `Top`, `Top2` … `Top8`.
- Typical options set per library: `autoImplicit=false`, `linter.all=false`, `maxHeartbeats` up to 4,000,000, `synthInstance.maxHeartbeats` 100,000–400,000, `maxSynthPendingDepth=3`, occasionally `--tstack=400000`. One library (`AbcConjecture.Preliminaries`) turns `autoImplicit` **on**.
- `lake-manifest.json` pins the Mathlib dependency chain: mathlib, plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries, Cli.
- Library roots collectively cover all fifteen top-level directories (`AnabelianGeometry`, `GaussianModel`, `ArtinConjecture`, …); see `02_file_inventory.md`.

## 5. The challenge/solution protocol [VERIFIED from `comparator.json`]
`comparator.json` keys: `challenge_module` = `Challenge`; `solution_module` = `Results.All`; `theorem_names` = list of **3,858** names (29 `Results.*` + 3,829 auxiliary); `permitted_axioms` = `propext`, `Quot.sound`, `Classical.choice`; `enable_nanoda` = false.
Meaning: a checker builds `Challenge.lean` (statements only, `sorry` as proofs) and the real solution (`Results.All`), and confirms that for every listed name the solution has the same statement and a kernel-valid proof depending only on those three axioms. [GLOSS of the tool's purpose]
Of the 3,829 auxiliary names, Sutherland says 3,337 are proofs Lean generates inside definitions (`…._proof_N`) [SOURCED].

## 6. Independent verification record (Sutherland, MIT) [SOURCED]
Page: `math.mit.edu/~drew/gln/`. Environment: Lean v4.34.1 / Mathlib tag v4.34.1 for the build; comparator on Lean v4.36.0; `con-leche`/`con-ron` on v4.37.0-rc2. Export made with `lean4export` tag v4.34.0, format 3.1.0.

| check | result (as of 29 Dec 15:31 UTC) |
|---|---|
| challenge export | pass |
| comparator (Lean v4.36.0) | still running; 105–132 GB kernel memory |
| con-leche --compare (v4.37.0-rc2) | pass |
| con-ron --compare (v4.37.0-rc2) | no verdict: export too large (accepted first 69% of declarations) |
| Lean "paranoid" kernel | pass |
| nanoda (v4.36.0) | pass |
| con-leche | pass |
| con-ron | no verdict: export too large |

Total: 5 passed, 1 running, 2 no verdict, **0 rejected**. A secondary article dated 30 Dec says 6 of 8 passed [SOURCED, not seen on the primary page].
v4.36.0 builds of con-leche and con-ron declined the export with a message about an unsupported inductive type (the page says this is not a rejection).

**Files published by Sutherland:** `Results-solution.ndjson.zst` 12.2 GB (sha256 `257599ce1ff67123c6f83d8e811325f8a4a8e78fc0b979e37ea6f631adcb9594`); `Results-solution.ndjson` 99.7 GB (sha256 `c3072ccce91fe4e6e9cd4019a5508ec39d721cca6058f24f0f20f2fb586dc5c7`); challenge export 1.08 GB (sha256 `8877c7ea795aab5af1b892d4075718b2ac6d5c36be3914a2c45814faa4363803`, "not yet posted"); `Challenge.lean` sha256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d` (**I reproduced this hash from the raw file**); `comparator.json` sha256 `ed38cb3f4b485b1110c11b77529d609d00f75b31283bc1e75ced2452e8e7b18e` (not recomputed by me).

**Reproduction recipe (his):** (1) `zstd -d Results-solution.ndjson.zst` and `sha256sum -c SHA256SUMS`; (2) kernel recheck of every declaration with `leanchecker --from-export`, `leanchecker-paranoid --from-export`, `nanoda_bin` or `con-leche` (expect ~70–90 GB RAM for con-leche/nanoda, 105–135 GB for Lean's kernel); (3) challenge comparison: `LAKE_NO_CACHE=1 lake build Challenge` with Mathlib v4.34.1, export with `lake env lean4export Challenge -- $(cat names-Results.txt) > Results-challenge.ndjson`, then `lake comparator --config comparator.json --challenge-from-export Results-challenge.ndjson --solution-from-export Results-solution.ndjson` under Lean v4.36.0.

**His stated caveats:** (a) the checks show proofs match the challenge statements and are kernel-valid, **not** that the statements mean what their names say; (b) comparator unfinished; con-ron incomplete; (c) five source lines (one `add_decl_doc`, four `#guard_msgs`) were removed to build; none adds or changes a declaration; (d) four `GaussianModel` modules printed simp-dispatcher panics but finished with exit code 0 and no `sorry` (the page argues that kernel rechecking makes panics irrelevant to soundness).

**Recheck 30 Dec 2026 (G-4):** the page still shows 'last update 2026-12-29 15:31 UTC', the same 5 passed / 1 running / 2 no verdict / 0 rejected, commit `2e2c0bfdd88e`. I saw a cached copy retrieved 30 Dec 08:52 UTC, so a later update could exist.

## 7. Context: the earlier releases [SOURCED]
- 20 Nov 2026: Levent Alpöge posted a 4-page note and a Lean archive for the Riemann hypothesis with Claude (175,187 files, 17,374,215 lines); Sutherland and Rubinstein re-checked; the Lean FRO and Mathlib Initiative issued a joint statement on 21 Nov; a readable edition `grh-lean` by Sernau and others was released 25 Nov (arXiv 2611.38553 and 2612.08225).
- 12 Dec 2026: Sutherland verified 15 projects / 41 statements / 14.58 million lines of Lean (the "Alpöge–Anonymous–Claude" releases), with a Hacker News thread observing that some were obfuscated.
- `gln` carries no attribution; a code comment reading "Alpöge–Anonymous–Claude" is reported by commentators [UNVERIFIED; I did not search the 18 million lines].

## 8. What I did not obtain
The **solution proofs** (about 129,000 Lean files; the kernel export alone is 99.7 GB) were not downloaded. I downloaded `Challenge.lean`, `README.md`, `LICENSE`, `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, `comparator.json`, `Results/Main.lean`, `Results/Definitions.lean`, `Results/Beyond.lean`, `Results/All.lean`, `Results/Fronts/EigenvalueOneQuarter.lean` and one clause file, and listed all paths. No Lean toolchain is installed in this workspace, so **no proof was compiled or checked by me.**
