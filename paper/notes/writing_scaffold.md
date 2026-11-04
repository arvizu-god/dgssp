# Writing phase, session 0: scaffold (2026-11-02)

What the LaTeX scaffold rests on: the figure and table inventory, the
pre-registration facts Methods may state, the gaps the notes leave, template
conflicts, and the Zenodo preparation. No prose was drafted. HEAD at the start
of the session: `e15c14d` (= `origin/main`).

## 1. Figure and table inventory

"Current" means regenerated in this session into a scratch folder and found
byte-identical to the tracked file (make_figures.py `--set hw` and `--set sim`,
family_table.py, hw_aggregate.py for all three dates). "Not regenerated" means
the script and its inputs are older than the output's commit; it was not rerun.

| Item (outline) | Section | Script | Output | Status |
|---|---|---|---|---|
| Fig 1 circuit | §3 | `build_diagrams.py` (TikZ `tex/diagrams/fig_circuit.tex`) | `figures/fig_circuit.pdf` | exists; not regenerated (script and source 77b24cc, output 087433e) |
| Fig 2 worked hardware example | supplement | `make_figures.py --set hw` | `figures/fig_hw_example.pdf` | current |
| Fig 3 pipeline | §5 | `build_diagrams.py` (`tex/diagrams/fig_pipeline.tex`) | `figures/fig_pipeline.pdf` | exists; not regenerated (as Fig 1) |
| Fig 4 resources + hardware band | §4 | `resource_scaling.py` | `figures/fig_resources.pdf` | exists; not regenerated (inputs 51289d9, script 77b24cc, output 087433e). Band label reads "ZNE limit on ibm_fez", not "odd grid" (gap G4) |
| Fig 5 signal kept vs 2Q (hardware, model, α̂) | §7 | `make_figures.py --set hw` | `figures/fig_hw_signal.pdf` | current (includes job 3 points) |
| Fig 6 folding curves | supplement or merged | `make_figures.py --set hw` | `figures/fig_hw_folding.pdf` | current |
| Fig 7 ZNE vs Mitiq | §7 | `make_figures.py --set hw` | `figures/fig_hw_zne.pdf` | current |
| S-grid odd vs planned | §6 | `make_figures.py --set sim` | `figures/fig_sim_grid.pdf` | current |
| Fig 9 sweep, sim + hardware | §7 | `make_figures.py --set hw` | `figures/fig_hw_sweep.pdf` | current (sim-only variant `fig_sim_sweep.pdf`, current) |
| Fig 10 M = 0 pathology, sim + hardware | §7 | `make_figures.py --set hw` | `figures/fig_hw_dtv.pdf` | current (sim-only variant `fig_sim_dtv.pdf`, current) |
| S1 model comparison | supplement | `make_figures.py --set sim` | `figures/fig_sim_models.pdf` | current |
| (not in outline) P(solution) per cell | — | `make_figures.py --set sim` | `figures/fig_sim_psol.pdf` | current; unplaced (gap G3) |
| (not in outline) same-job grid fits, job 3 | — | `make_figures.py --set hw` | `figures/fig_hw_grid_samejob.pdf` | current; unplaced (gap G3) |
| (not in outline) ZNE error theory | — | `zne_theory_check.py` | `figures/fig_zne_grid_theory.pdf` | exists; not regenerated; `zne.py` changed after it (4028081, d84a6eb) |
| (not in outline) α depth | supplement (`alpha_robustness.md` §6) | `alpha_robustness.py` | `figures/fig_alpha_depth.pdf` | exists; output 0c4a7dd after script 89e8ac4 |
| Table 1 positioning (related work) | §2 | none (hand-written) | none | missing (gap G1) |
| Table 2 resource model | §4 | `resource_scaling.py` | `tex/resources_table.tex` | exists; not regenerated |
| Table 3 hardware protocol | §5 | `hw_aggregate.py` | `tex/hw_table_config.tex`, `_2026-10-28`, `_2026-10-29` | current; three files, no single protocol table (gap G2) |
| Table 4 hardware results | §7 | `hw_aggregate.py` | `tex/hw_table_results.tex`, `_2026-10-28`, `_2026-10-29` | current; three files |
| Table 5 odd vs gentle (promoted S2) | §7 | `hw_aggregate.py --grids 2026-10-28 --grids-prediction paper/data/hw_predict_plan_x3.176_2026-10-28`; `hw_aggregate.py --date 2026-10-29` | `tex/hw_table_grids.tex`; `tex/hw_table_grids_job3.tex` | both current (job 2 table differs only in the prediction folder's path when run from scratch) |
| §6 simulation table | §6 | `aggregate.py` | `tex/sim_table_{odd,odd7,planned}.tex` | exists; not regenerated (output 04fcce4 after script 4028081) |
| Appendix A family table | App. A | `family_table.py` | `tex/family_table.tex` | current |

Figure files are PDF with descriptive names. The journal wants `Fig1.eps`,
`Fig2.eps`, … (§4 below).

## 2. Pre-registration facts (git and saved files only; no service call)

1. **Pre-registration commit.** `198346d0cb884c8d104f4e85b9b227c6b29853d2`,
   committed 2026-10-29T22:48:44−06:00 = **2026-10-30 04:48:44 UTC**
   (`git show -s --format=%cI 198346d`; author date identical).
2. **What it holds.** Manifest, circuits, plan calibration, dry run,
   `preregistration_2026-10-29.{json,md}`, predictions. The pre-registration
   JSON was written 04:07:27 UTC from code commit `34a1d96` (clean tree); the
   manifest at 04:00:59 UTC; plan calibration stamp 2026-10-29T21:44:40−06:00.
3. **Job 3 times.** IBM's record: created **04:59:01.78 UTC**, running 06:18:44
   UTC, finished 06:22:23 UTC on 2026-10-30 (`paper/hardware/usage.json`);
   local record `submitted_utc` 04:59:03 UTC (`jobs_2026-10-29.json`, written
   at commit `376d50f`, clean tree). The commit precedes job creation by
   10 min 17 s.
4. **Pushed before submission (by the gate, not by a timestamp).** At
   `376d50f` the `--submit` gate runs `git fetch origin` and refuses unless
   `HEAD` is an ancestor of `origin/main` (`hardware_batch.py` lines
   2469–2476 at that commit). The submission went through with HEAD =
   `376d50f`, a child of `198346d`, so both were on GitHub before 04:59 UTC.
   The checklist (committed in `376d50f`, 04:57:00 UTC) records, as typed by
   Arturo, "pushed at 04:50 UTC" and the device check at 04:45 UTC.
5. **Unchanged since `198346d`.** `git diff 198346d HEAD` is empty for the
   pre-registration (.json, .md), design, manifest, circuits and plan
   calibration. The working-copy JSON's sha256 is
   `cee4f23f9999e8143bbe7d04c15ffc89f199cca8e3ac6d3adc10fd2934880816`, equal
   to the one recorded at submission and in the scorecard. That hash is of the
   Windows CRLF file; the LF blob GitHub serves hashes to
   `d7863a97ec1dfb4dd347ff212a014c632192da2f0e8e504f9a259d73426cf813`.
6. **Frozen code.** `src/` and `paper/scripts/` are identical at `34a1d96`
   and `198346d`. From `198346d` to HEAD the only code changes are
   `alpha_robustness.py`, `check_claims.py`, `make_figures.py`, the new
   `hw_crossjob.py` and `tests/test_paper_crossjob.py`; `src/dgssp/`,
   `preregister.py`, `score_preregistration.py`, `hw_aggregate.py`,
   `hardware_batch.py` and `noise_model_check.py` are unchanged.
7. **Scorecard.** Written 2026-10-30 17:42:38 UTC at `e0f405a` (clean tree),
   committed in `89e8ac4`, unchanged since; its deviations list is empty.
8. **The discarded unpushed plan of 2026-10-29.** No trace in the
   repository: no reflog entry, no stash, no unreachable commit from that day
   (`git fsck --unreachable`), and no file under `paper/` with a 2026-10-29
   manifest hash other than `8fcfe9bb…`. The untracked
   `paper/data/hw_dryrun_2026-10-29_collect/` belongs to the kept plan (same
   manifest hash, records identical to the committed dry run). The only
   indirect sign is that the runbook's rehearsal assumed 465 s remaining and
   the checklist records 456 s.

Open questions for Arturo: (a) the push time of `198346d` as GitHub records
it (the checklist's 04:50 UTC is self-reported); (b) what the discarded plan
was, when it was made and dropped, and whether Methods should mention it.

## 3. Gaps the notes do not cover

- **G1** No positioning table for §2 exists; it is hand-written work, not an
  analysis.
- **G2** Table 3 (protocol) exists only as three per-job config tables.
- **G3** The outline's figure list predates job 3: `fig_hw_grid_samejob`,
  `fig_zne_grid_theory`, `fig_alpha_depth` and `fig_sim_psol` have no slot.
- **G4** `hw_results.md` §3 asks Fig 4 to say "odd grid"; its legend says
  "ZNE limit on ibm_fez (71–194 2Q)".
- **G5** Table 5 has two sources: job 2's odd-vs-gentle table
  (`hw_table_grids.tex`, two jobs) and job 3's same-job table
  (`hw_table_grids_job3.tex`). The outline names one table; which one, or a
  merge, is undecided.
- **G6** Outline §5 item 9 gives twirling as 32 × 128; that is job 1. Jobs 2
  and 3 used 32 × 384 (`config.twirling_shots_per_randomization`).
- **G7** Outline §5 item 2 gives the bootstrap as B = 2000; the hardware ZNE
  intervals were made with B = 500 (`config.zne_bootstrap`, `zne_theory.md`
  §7), the cross-job error comparison with B = 2000.
- **G8** Outline §5 item 9 gives QPU as 75 + 51 + 7 = 133 s; with job 3 it is
  220 s (`hw_crossjob.json:qpu.total_seconds`).
- **G9** Two values for job 2's out-of-sample RMS at α̂: 0.060 (0.028 without
  P-n3-M2-17) on the execution calibration (`hw_results.md` §1,
  `alpha_robustness.json`), and 0.058 (0.027) on the plan calibration
  (`hw_results.md` §9.2, `hw_crossjob.json`). The paper must say which.
- **G10** Two values for P-n3-M2-17 on day 2: 0.246 (λ = 1 PUB alone,
  `hw_results.md` §4) and 0.247 (pooled with its drift copy, §9.2).
- **G11** `alpha_robustness.md` §2 gives per-circuit α_r as 2.18–3.76; the 12
  records in the trend in `alpha_robustness.json` span 2.18–4.44
  (S-n4-g1-M2-00, α_r 4.44 [2.24, 7.92], kept 0.008 ± 0.006). The prompts'
  "2.2–3.8" inherits this.
- **G12** Rounding: the same stored α_r 3.024999… is written 3.03
  (`alpha_robustness.md` §4) and 3.02 (scorecard, §7); its day-3 change
  −0.675 as −0.67. The simplex D_TV 0.9375 is written 0.937 and 0.94.
  `numbers_auto.tex` rounds half-up (3.03, −0.68, 0.9375 kept at 4 dp).
- **G13** Citations without a DOI or arXiv ID in the notes (so not in
  `refs.bib`): Grover; Draper; Ruiz-Perez; Gilliam et al.; Lancellotti et al.
  (IEEE Trans. Comput. 75(1)); AbuGhanem (Sci Rep 15, 1281); Bravo-Montes et
  al. (EPJ QT 11, 71); Temme–Bravyi–Gambetta; Li–Benjamin; Kandala et al.;
  LaRose et al. (Mitiq); IBM layer fidelity / EPLG; Qiskit; Aer;
  Sankar et al. (could not be found, outline §1.4). Authors of
  arXiv:2307.05203 are not in the notes.
- **G14** No note gives the word count actually allowed by the journal, the
  author list, affiliations, ORCIDs or funding.
- **G15** Numbers in `zne_theory.json` (Monte Carlo ratios, grid-rule
  accuracies, simulation coverage) are not yet macros; the Simulation and
  Methods sessions should add them to `make_numbers.py` as needed.

## 4. Template and journal conflicts

- **T1** The class and the `.bst` live in
  `paper/tex/springer_nature_template/sn-article-template/`, not beside
  `main.tex`. `paper/tex/.latexmkrc` adds that folder to `TEXINPUTS` and
  `BSTINPUTS` so the build works; at submission both files must sit beside
  the main file.
- **T2** Sections are in `paper/tex/sections/` and figures in
  `paper/figures/` (`\graphicspath`). Springer's submission system expects a
  flat upload; flatten at submission.
- **T3** Figures are PDF named `fig_*.pdf`; the journal asks for
  `Fig1.eps`, … (vector) and TIFF (raster). Conversion and renaming are a
  submission step, not done here. Colour-only distinctions were not checked.
- **T4** The template's Declarations list also has "Ethics approval and
  consent to participate", "Consent for publication" and "Materials
  availability", to be filled with "Not applicable" if not relevant. They are
  in `main.tex` as commented-out stubs.
- **T5** The template places Declarations, then appendices, then the
  bibliography. `main.tex` keeps that order, so the appendices sit between
  Declarations and the references.
- **T6** The template `.tex` is Windows-1252, not UTF-8. The scaffold is
  ASCII-only LaTeX; non-ASCII characters in later prose need care.
- **T7** The template folder is untracked. The build needs `sn-jnl.cls` and
  `bst/sn-mathphys-num.bst` tracked (LPPL 1.3c allows it).

## 5. Zenodo

Tracked files cover every claim: `paper/data/` (all records, summaries,
scorecard, raw job results), `paper/hardware/` (manifests, circuits,
calibrations, pre-registration, jobs, usage), `paper/scripts/`, `src/`.
Untracked or ignored and **needed**: only the template class and style (T7).
Untracked or ignored and not needed: `paper/data/hw_dryrun_*_collect/`
(copies of committed dry runs; 404 KB, 116 KB, 176 KB),
`paper/hardware/account_snapshot.json` (4 KB, account details, keep out),
`paper/hardware/layer_fidelity_2026-10-29.json` (100 KB, a post-run value no
note quotes as a result), `paper/figures/*.png` (4.8 MB previews), `runs/`
(local job log; job ids are in the tracked `jobs_*.json`).
