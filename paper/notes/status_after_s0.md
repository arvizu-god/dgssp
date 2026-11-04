# Status after writing session 0: scaffold (2026-11-03)

Session 0 of 9 of the writing phase. It built the frame the paper is written
in. No prose was drafted. Commits: `8860cf2` (scaffold), `2f51a72` (Zenodo
files, licenses, README), `fa44d1b` (DOIs); this note and the decisions below
are not yet committed.

Details behind every line here: `writing_scaffold.md` (inventory,
pre-registration facts, gaps, template conflicts) and `style.md` (notation,
terms, tense, rounding, decisions).

## 1. What exists now

| Piece | Where | State |
|---|---|---|
| Manuscript | `paper/tex/main.tex`, `paper/tex/sections/*.tex` | Springer Nature `sn-jnl`, style `sn-mathphys-num` (numbered, square brackets). Nine section stubs with the outline's headings and word budgets, appendices A–H, Declarations before the references. Compiles: 5 pages, no undefined macro or reference |
| Build | `paper/tex/.latexmkrc` | `latexmk -pdf main.tex` in `paper/tex/`. Needs Perl: run it from Git Bash, not PowerShell |
| Numbers | `paper/tex/numbers_auto.tex` (643 macros), `paper/tex/numbers_manual.tex` (76) | Auto: written by `paper/scripts/make_numbers.py`, one lookup per macro, source key on each line; `--check` says if stale. Manual: numbers found only in notes or git, each with its source |
| References | `paper/tex/refs.bib` | 7 arXiv entries from the notes, all marked UNVERIFIED. Checked in a later session |
| Style | `paper/notes/style.md` | Notation table, terms, macro names, tense and voice, rounding, decisions D1–D7, open conflicts |
| Archive | Zenodo, GitHub release `v0.1-update` at `2f51a72` | Version DOI 10.5281/zenodo.23933951 (`\ZenodoDOI`), concept DOI 10.5281/zenodo.23933950 (`\ZenodoConceptDOI`). Code MIT (`LICENSE`), data CC BY 4.0 (`LICENSE-data`). Creators: name only |
| Reproduction | `README.md`, "Reproducing the paper" | Which script regenerates which figure, table and number file |

The planned tag `v0.9-evidence` was not used: the evidence freeze is the
`v0.1-update` release (same commit). The submission release replaces
`\ZenodoDOI` with its own version DOI under the same concept DOI.

## 2. Checked in this session

- **Figures and tables are current.** The 12 `make_figures.py` figures, the
  family table and all hardware tables regenerate byte-identical to the
  committed files. The rest were not rerun; their scripts and inputs are older
  than the outputs.
- **The pre-registration holds.** Commit `198346d` at 2026-10-30 04:48:44 UTC;
  job 3 created 04:59:01 UTC. The pre-registration, design, manifest, circuits
  and calibration are unchanged since. The frozen analysis code is unchanged.
  The scorecard was made from a clean tree and has no deviations.
- **The notes still match the data.** `check_claims.py` after today's symbol
  change: 106 claims, 0 mismatch.

## 3. Decisions (Arturo, 2026-11-03)

| Id | Decision |
|---|---|
| D1 | "Pre-registered" means job 3 only. The α = 1 survival test is "a priori"; the `plan_scales` grid is "planned" |
| D2 | λ is the "noise scale factor" |
| D3 | Random guessing is P_u |
| D4 | P_sol in equations, "success probability" in words |
| D5 | The exponential's amplitude is A; Liu–Cai's overhead becomes γ. `zne_theory.md` changed to match |
| D6 | The discarded plan of 2026-10-29 is not mentioned |
| D7 | No push time is quoted. Methods gives the commit time and says the submit script required the commit on GitHub before submitting |

Earlier decisions, unchanged: journal Quantum Information Processing; C3
carries "a resolved ZNE interval does not guarantee coverage of the ideal value
(2 of 4 on job 3)", as an observation, never a coverage rate; Methods cites
`198346d` as a verifiable timestamp.

## 4. Still open

| What | For which session | Where it is written up |
|---|---|---|
| AI-use statement (Arturo writes it) | Methods, any time | placeholder in `sections/methods.tex` |
| 14 notation conflicts (C3–C8, C11–C15, C18–C20) | the section that first needs each | `style.md` §6 |
| Job 2's out-of-sample RMS: 0.060 (execution calibration) or 0.058 (plan calibration) | Hardware | `writing_scaffold.md` G9 |
| α_r range: notes say 2.18–3.76, the data give 2.18–4.44 | Hardware / Discussion | G11 |
| Methods outline out of date: twirling 32 × 384 on jobs 2–3, bootstrap B = 500 for hardware ZNE, QPU 220 s | Methods | G6–G8 |
| Table 1 (positioning) does not exist; Table 3 is three files; Table 5 has two candidates | Related work, Methods, Hardware | G1, G2, G5 |
| Figures with no slot: `fig_hw_grid_samejob`, `fig_zne_grid_theory`, `fig_alpha_depth`, `fig_sim_psol` | Hardware, Simulation | G3 |
| Fig 4 legend says "ZNE limit on ibm_fez", not "odd grid" | Resource model | G4 |
| Citations with no DOI or arXiv ID in the notes | Citation check | G13 |
| ORCID, affiliation, co-authors, funding, competing interests | before submission | `main.tex`, `sections/declarations.tex` |
| Whether to gitignore `paper/tex/main.pdf` | any time | — |
| Submission format: flat upload, `Fig1.eps` …, class and `.bst` beside `main.tex` | submission | `writing_scaffold.md` §4 |

## 5. Next: session 1, Methods

About 1 200 words, Fig 3 (`fig_pipeline`), Table 3 (protocol). Draft from
`paper_outline.md` Part 2 §5, in its pipeline order, with every number as a
macro. Use `writing_scaffold.md` §2 for the pre-registration facts and D1, D6
and D7 for how to state them. Fix G6–G8 in the text, not in the outline.
