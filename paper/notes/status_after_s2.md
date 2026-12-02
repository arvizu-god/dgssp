# Status after writing session 2 (Section 6, Simulation results), 2026-11-30

Section 6 is drafted in full (6.1–6.7) in `paper/tex/sections/simulation.tex`.
Decisions D1–D7 of `paper/prompt_s2_ch6.md` are applied. Nothing is committed.

Clean build (`latexmk -C`, then `latexmk -pdf`): 0 errors, 0 overfull boxes,
0 undefined references, 0 multiply defined labels; only the four TODO-verify
citations are undefined. The two older appendix warnings remain (family_table
float too tall by 44.7 pt; duplicate hyperref id `table.1`).
`make_numbers.py --check` passes (727 macros); `tests/test_paper_plotting.py`
passes (10 tests).

## 1. What Section 6 now claims

Population and grid are named in every sentence; every reference value is the
exact ideal; every flag is rule v2.

- **6.1 Grid** (round 1): resolved and identifiable fits per n, odd grid vs
  planned grids vs fallback grid, instances with signal (Table 2, Fig. 1).
- **6.2 Recovery** (round 1): R defined (Eq. 6); median R per n and grid;
  resolved fits under-correct (Table 3).
- **6.3 The reporting rule** (sec:sim-rule). On the 340 instances with signal
  in the planned run, the median of P_rep − P_ideal is −0.44 (gate), −0.34
  (relaxed: report P_ZNE when identifiable), −0.17 (raw fit; mean +16.7).
  The gate's median mostly measures the 154 λ = 1 values it reports when it
  declines (their median bias −0.89); odd grid −0.77 / −0.76 with 299
  declined. Argument for the gate (TRAP 10): no fit that passed the gate
  stopped at the rate cap (0 of 41 odd, 0 of 13 odd7, 0 of 186 planned run);
  28 of the 102 unidentifiable fits did; of the 52 fits the relaxed rule
  would add, 51 are closer to the ideal than λ = 1 after clipping and 1
  stopped at the cap (fitted 298). Out-of-range counts are given only as
  fitted values (19 / +7 / 71); after clipping the range does not separate
  the rules.
- **6.4 Model choice** (sec:sim-models). odd7, 137 instances with M ≥ 1,
  exact ideal: exponential 0.113 on 75, linear 0.551 on 75, quadratic 0.324
  on 30, Richardson 0.059 on 13. Richardson is identifiable only when all four
  scale factors are informative, i.e. on exactly the 13 instances where the
  exponential is resolved; there the exponential's median error is 0.021.
  "More selective, not more accurate." The forward sentence at the end of 6.1
  is now live.
- **6.5 Pointwise at M = 0** (sec:sim-pointwise). The 116 instances with
  M = 0 on the odd grid {1, 3, 5} and the fallback grid {1, 1.5, 2} (every
  M = 0 instance of the planned run ran on the fallback). Every instance gets
  worse; median D_TV 0.023 → 0.861 (clip) → 0.9375 (simplex) on both grids.
  Mechanism rewritten per TRAP 7 (unweighted per-string fits; random
  amplification e^{ĉ_x} up to e^{c_max}; shot-noise excess at M = 0):
  100 / 102 instances have a capped string, median D_TV after clip 0.869 /
  0.868 vs 0.028 / 0.039 without; simplex output is one string on 76 %.
  The 60 odd7 rows are not used.
- **6.6 Mitiq** (sec:sim-mitiq). Written as a comparison of two pipelines
  (TRAP 3): Mitiq folded its own circuits and fitted its asked-for scales.
  Median |difference| on resolved fits 0.016 (odd, 41) and 0.061 (planned
  run, 186). Mitiq has no gate and returned a value on every declined fit
  (299, 154); median error 0.69 / 0.86; 40 / 47 fitted values outside [0, 1].
- **6.7 Sweep** (sec:sim-sweep). P-n3-M1-17: noisy peak at r = 1 (0.560) vs
  r_opt = 2 (analytic 0.945, noisy 0.524); ZNE resolved at r = 1–3
  (0.736, 0.922, 0.412 vs 0.781, 0.945, 0.330), largest at r = 2.
  P-n4-M1-10: noisy falls 0.230 → 0.133; analytic peak 0.961 at r = 3; only
  r = 1 resolved (0.437 vs 0.473).

All 6.3 and 6.6 numbers that came from `hw_results.md` §7–§8 were recounted
against `p_ideal_exact` from `sim_per_instance.csv` (rule v2) and match; their
`% src:` comments say so. The 6.4 model errors changed slightly with the exact
ideal (Richardson 0.057 → 0.059, linear 0.549 → 0.551), so new macros carry
the exact values; the old `\SimModel*MedianError` macros (sampled ideal) are
not used.

## 2. Decisions applied (style.md D8–D11)

- **D1 → D8**: Methods 5.3 now defines the planner in plain steps, the
  fallback grid next to it, and "the planned run". Section 6 no longer
  defines them (its opening and 6.1 were trimmed; the "planned run" TODO is
  gone).
- **D2 → D9**: P_rep in style.md; its TODO removed.
- **D3 → D10**: recovery stays in 6.2; C18 TODOs removed (methods.tex ×2,
  simulation.tex ×1, the last turned into a plain comment).
- **D4 → D11**: `\newcommand{\Ssurv}{S_{\mathrm{surv}}}` in main.tex; used in
  methods.tex (P_est, the planner), simulation.tex (6.1), the resources.tex
  stub header, style.md, and the y label of fig_alpha_depth. C5 TODO removed.
- **D5 figures**: see §5 below.
- **D6 budget**: see §4.
- **D7**: no fig_sim_dtv or fig_sim_sweep in the main text; 6.5 and 6.7 each
  have one forward pointer to Sect. 7.

## 2b. Correction found while checking 6.6 (Arturo approved, 2026-11-30)

Methods 5.7 said Mitiq "returns no value when a point lies on the wrong side
of P_u", following the `mitiq_extrapolate` docstring. Mitiq 1.1.0 does not:
`PolyExpFactory.extrapolate` raises `sign * (y − asymptote)` to a floor
(eps = 1e-6) before the log-linear fit. In simulation 198 of the 299 declined
odd-grid fits and 86 of the 154 declined planned-run fits had a Mitiq point at
or below P_u, and Mitiq returned a value for all of them; no bootstrap
resample failed in any of the 1146 records with a Mitiq block. Fixed:
methods.tex 5.7 (the floor; and "none was" after the sentence on failed resamples), simulation.tex 6.6 (both
reasons: no gate, fits through points below P_u), the docstring in
`src/dgssp/mitigation/mitiq_baseline.py` and
`docs/modules/mitigation.mitiq_baseline.md`. No number changed.

## 3. New macros

`numbers_auto.tex` (make_numbers.py; 19 new, 1 reformatted):

- M = 0 (zne_theory.json:pointwise_m0): `\SimOddMZeroAnyCap` (100),
  `\SimOddMZeroTvClipAnyCap` (0.869), `\SimOddMZeroTvClipNoCap` (0.028),
  `\SimOddMZeroSingleStringPct` (76), and the `Planned` versions (102, 0.868,
  0.039, 76).
- Sweep (sim_sweep_fake): `\SimSweepNThree{Analytic,Noisy}{ROne,RTwo,RThree}`,
  `\SimSweepNThreeZne{ROne,RTwo,RThree}Rep`,
  `\SimSweepNFourAnalytic{ROne..RFour}`, `\SimSweepNFourZne{ROne..RFour}Rep`,
  `\SimSweepNoisyShots` (10 000).
- Changed format: `\SimOddMZeroTvClip`, `\SimPlannedMZeroTvClip` now 3 dp
  (0.861; style.md §5: D_TV at 3 decimals). Not used elsewhere.

`numbers_manual.tex` (new block "Sect. 6.3–6.6", counts/medians from data
files, each with its definition):
`\SimDeclinedPlanned` (154), `\SimDeclinedOdd` (299),
`\SimDeclinedMedianBiasPlanned` (−0.89), `\SimNotIdentifiablePlanned` (102),
`\SimNotIdentifiableAtCapPlanned` (28), `\SimIdentNotResolvedPlanned` (52),
`\SimIdentNotResolvedBetterPlanned` (51), `\SimIdentNotResolvedAtCapPlanned`
(1), `\SimModelExpErrorExact` (0.113), `\SimModelRichardsonErrorExact`
(0.059), `\SimModelQuadraticErrorExact` (0.324), `\SimModelLinearErrorExact`
(0.551), `\SimModelExpOnRichardsonFits` (0.021).

Unused now (kept, no edits): `\SimMitiqDeclinedPlanned`, `\SimMitiqDeclinedOdd`,
`\SimMitiqResolved*` (same values as `\SimDeclined*`, `\SimResolvedFits*`),
`\SimSweepNThreeNoisyPeak`, `\SimSweepNThreeZne*`, `\SimSweepNFourZneROne`
(note-sourced; superseded by the auto sweep macros), `\SimModel*MedianError`
(sampled ideal), `\SimStrictFits`, `\SimPlannedRecoveryPooled` (TRAP 5).

## 4. Word count (prose only; macros and inline math count as one word)

| Part | Words |
|---|---|
| Opening | 86 |
| 6.1 Grid | 388 |
| 6.2 Recovery | 337 |
| 6.3 Reporting rule | 272 |
| 6.4 Model choice | 130 |
| 6.5 M = 0 | 200 |
| 6.6 Mitiq | 132 |
| 6.7 Sweep | 125 |
| **Total** | **1 670** |

About 70 words over the 1 600 budget. Proposed supplement moves (none
changes a claim):

1. 6.1, the sentence on identifiable fits per n on the odd grid (≈ 30 words):
   Table 2 carries the same counts.
2. 6.1, the per-n odd7 resolved counts (≈ 35 words): keep "13 of 130" and
   move the per-n split to the supplement.
3. 6.2, the per-n coverage range sentence (≈ 25 words): Table 3 carries it.

## 5. Figures (D5)

- **Style** is set once in `paper/scripts/plotting.py` (`PAPER_RCPARAMS`),
  which both make_figures.py and alpha_robustness.py import: font.family
  serif, font.serif ["cmr10"], mathtext.fontset "cm",
  axes.formatter.use_mathtext True, axes.unicode_minus False (cmr10 has no
  U+2212), no usetex. The prompt said "set once in make_figures.py (and in
  alpha_robustness.py)"; the repository already had one shared style module,
  so the change went there. A new test checks the font settings.
- **Titles**: every `ax.set_title` removed from make_figures.py (11) and
  alpha_robustness.py (2, the "(a)"/"(b)" letters; no caption refers to them
  yet). There was no suptitle. No test asserted on titles.
- **fig_sim_grid** redrawn from `sim_per_instance.csv`: instances with signal;
  three series (odd grid / planned grid / fallback grid); (a) resolved
  (filled, solid) and identifiable (open, dotted); (b) median
  P_rep − P_ideal with the exact ideal, IQR bars. Panel letters (a), (b) sit
  above the axes because the caption refers to them. Caption rewritten; the
  F1 TODO is gone.
- **cmr10 underscore**: cmr10 draws "_" as a dot accent. The record names on
  the y axis of fig_hw_zne now use mathtext `\_`. Any future label with an
  underscore needs the same treatment.
- All 14 figure PDFs regenerated (`--set sim`, `--set hw`, alpha_robustness
  `--figure-only`); each was looked at. No data file changed.

What Sect. 7 captions must now carry (panel titles that were removed):
fig_hw_folding (record key, 2Q count and ZNE status per panel),
fig_hw_grid_samejob (record key per panel), fig_hw_example (record, n, M,
2Q count), fig_sim_dtv (family P / family S panels), fig_sim_psol and
fig_sim_sweep (panel identity), fig_sim_models (left: residuals on odd7;
right: identified fits only), fig_alpha_depth (two panels, no letters).

Labels still off the style sheet (not changed, outside D5): "P(solution)"
(style D4: P_sol), "P_unif" (D3: P_u), "noise scale λ" (D2: scale factor),
"WP5" in fig_hw_signal's legend. One pass over the axis labels before
Sect. 7 would fix them.

## 6. Open TODO(Arturo) items

New this session: none open. The 6.3 argument for the gate was confirmed as
written (Arturo, 2026-11-30): it rests on the capped tail alone (1 of the 52
relaxed additions in simulation, and the one hardware addition), with the
relaxed rule's lower median bias (−0.34 vs −0.44) stated beside it; no
pre-registration argument. The TODO is now a plain comment recording this.

Carried over (unchanged): simulation.tex TRAP-1 cross-tab note; methods.tex
C7 (a_k and k), C14 (3+ vs M3p), x vs z for strings, F_cl, N_{2q},
record-name macro, P_1 notation, k vs C7 in the gate, \AlphaFitSimSeed
grouping, α_r subscript, runtime twirling citation, the rule-grid survival
wording (comment updated to say the planned grid's planner uses S_surv^λ).

Open conflicts touched by 6.3–6.7: none of C7 or C14 appears in the new
prose, so no new TODO was added for them.

## 7. Unverified citations

No new ones. Still undefined: `TODO-verify-sabre`, `TODO-verify-duchi2008`,
`TODO-verify-qiskit-aer`, `TODO-verify-qiskit` (all in Methods). 6.5 does not
cite Liu and Cai; zne_theory.md §5 links to them if Sect. 8 wants it.

## 8. Claims that still need evidence

- 6.5 "the estimate for a string is close to 2^{−n} + (p_1(x) − 2^{−n})
  e^{ĉ_x}": exact only when the fitted curve passes through the λ = 1 point;
  the fits are unweighted least squares, so it is an approximation. The
  capped-string counts that follow are measured.
- 6.3 "no fit that passed the gate stopped at the rate cap" is a count over
  this campaign (0 of 240 resolved fits), not a property of the gate.

## 9. Not done, for Arturo

- `tex/sim_table_{odd,odd7,planned}.tex` were not `\input` (TRAP 13): they
  were written before later zne.py changes, use the sampled ideal and family
  means. Regenerate with `aggregate.py` before using any of them.
- The clean build ran in a copy of `paper/tex` (a PDF viewer held
  `main.pdf` for most of the session); the result is copied to
  `paper/tex/main.pdf` and to `Claude outputs/main_s2_ch6.pdf`.
- Cumulative patch against HEAD (5a32a0b), figure PDFs included as binary:
  `Claude outputs/paper_s2_ch6_cumulative.patch` (checked: applies to a
  clean checkout of HEAD and reproduces the working tree).

## 10. What Sect. 7 (Hardware) must build on

- Forward pointers it must honor (one per subsection of §6):
  6.1 → odd and gentle grid on ibm_fez; 6.2 → intervals of the resolved
  hardware fits; 6.3 → the one hardware fit the relaxed rule would add
  (P-n4-M2-02, at the cap, 376.6); 6.5 → a figure with the simulated M = 0
  distances and the hardware M = 0 records (fig_hw_dtv); 6.6 → Mitiq on the
  same hardware counts (fit-only comparison); 6.7 → the sweep on ibm_fez
  beside the simulation (fig_hw_sweep).
- Terms fixed here and in Methods: the planner, the planned run, the fallback
  grid, P_rep, R, S_surv; "with signal" vs "feasible".
- §6 states that simulated bootstrap intervals of resolved fits under-cover
  (39–64 %); §7 should report hardware intervals as observations (n = 4), not
  as a coverage rate (style.md "resolved interval").
