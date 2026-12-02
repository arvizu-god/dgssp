# Prompt: writing session 2, Simulation results (2026-11-24)

Built from session 1 (Methods, drafted 2026-11-22 to 2026-11-24) and from what
that session found in the code and data. Where this prompt and the repository
disagree, the repository wins: say so and follow it. Copy the block below into a
new session in the Paper A project.

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for EPJ Quantum Technology
(Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, and three ibm_fez
jobs (the third pre-registered), archived on Zenodo.

State at the start of this session:
- Section 5 (Methods) is committed: nine subsections, tab:hw-protocol.
- Section 6 round 1 is committed in paper/tex/sections/simulation.tex:
  6.1 (sec:sim-grid, tab:sim-grid, fig:sim-grid) and 6.2 (sec:sim-recovery,
  eq:recovery, tab:sim-gap). Build is clean (only TODO-verify citations).
- Round 1 decisions: <paste my answers to items 1-6 here>.
- THIS SESSION: round 2 = 6.3 (reporting rule) and 6.4 (model choice, odd7,
  label sec:sim-models; add the forward sentence left as a comment at the end
  of 6.1). Then stop and wait for my OK. Rounds 3 (6.5, 6.6) and 4 (6.7 +
  status_after_s2.md) follow.

USE THE WRITING SKILL. Load the scientific-prose skill (anthropic-skills:
scientific-prose) before writing a line, and follow it for every sentence:
one claim per paragraph, claim first, then the number with its uncertainty
and conditions; no inflated significance, no interpretive -ing tails, no
"rather than"/"not X but Y" unless a real reader holds X, no recap closers,
one name per object, em dashes at most about one per page. Run its self-audit
checklist and its grep on simulation.tex before every hand-off.

Rules (unchanged from session 1, plus what session 1 added):
1. No QPU, no IBM service call, no new analysis. Raw records are never edited.
   Counting or looking up values in existing data files is allowed; say so in
   the macro's source comment.
2. Every number in prose is a macro. Machine-readable source: add it to
   paper/scripts/make_numbers.py and regenerate (run --check afterwards).
   Source only in a .md note, or a count you made from data files: add it to
   paper/tex/numbers_manual.tex with "% src: <file> §<section>" or the count's
   definition. Never estimate. Before adding a macro, grep both numbers files:
   session 1 hit a duplicate (\JobTwoPredictionLeadMinutes) and the build
   failed. List every new macro in the hand-off.
3. Citations: soa-draper-thesis.bib is the main pool (my MSc thesis
   bibliography), refs.bib holds the arXiv entries from the notes. Cite only
   keys from those two files. Anything else: \cite{TODO-verify-<topic>} and
   list it. Do not stack citations. Duplicates in the pool: Preskill_2018 and
   Preskill2018quantumcomputingin are the same paper; use one.
4. Keep my notation (paper/notes/style.md) and the skill's terminology list.
   Open conflicts stay as "% TODO(Arturo): Cn ..." comments in the .tex, not
   resolved silently.
5. Prose is about the science. No commit hashes, clock times, file stamps or
   "the script wrote X" in the text. Provenance goes in "% src:" comments
   only. (I rejected a Methods paragraph for reading like a commit report.)
6. I commit and push myself. Hand back files and a cumulative patch.

Working protocol:
- Two subsections per round. After each round: rebuild from clean
  (latexmk -C, then latexmk -pdf in paper/tex) and check the log: 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; the
  only undefined citations may be TODO-verify keys; make_numbers.py --check
  passes. Report the result in one line, then give me, outside the LaTeX:
  (a) open \todo items and new macros, (b) unverified citations, (c) claims
  that still need evidence. Then wait for my OK.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the % so sentences do not run together.
- Record names in prose: \mbox{P-n3-M1-17}, and \_ inside names with an
  underscore.

----------------------------------------------------------------

TASK: Writing phase, session 2 of 9 — Section 6, Simulation results.

Read first:
- paper/tex/sections/methods.tex (all of it: §6 uses its definitions and must
  keep its promises).
- paper/notes/style.md (notation, terms, §6 open conflicts),
  paper/notes/paper_outline.md Part 2 "6 Simulation results".
- paper/notes/sim_results.md (generated; numbers per grid) and
  paper/notes/hw_results.md §7 (the six WP5 paragraphs) and §8 (Mitiq).
  Treat the quoted paragraphs there as raw material with known errors (see
  TRAPS), not as text to paste.
- paper/notes/zne_theory.md §5 (pointwise failure) and §7.4 (simulation
  SE and coverage).
- Data: paper/data/sim_summary.json, sim_per_instance.csv, sim_cells.csv,
  sim_models.csv, sim_pathology.csv, zne_theory.json, sim_sweep_fake/.
- Macros already available: grep "\\Sim" paper/tex/numbers_*.tex (about 90,
  including the per-n resolved/identifiable percentages, recovery, strict,
  relaxed and raw rule numbers, model comparison, Mitiq, sweep, fallback-grid
  counts, \SimRuleVTwoChanged).

Scope. Section 6 reports what came out of the simulation campaign. It does
not redefine anything Methods defines, and it does not quote hardware numbers
(at most one forward pointer to Sect. 7 per subsection).

Proposed structure (the outline's order; adjust if the data argue otherwise
and say why):
  6.1 Fold grid and resolution (odd vs planned vs fallback; Fig S-grid)
  6.2 What the reported value recovers (recovery per n; the under-correction)
  6.3 The reporting rule (strict vs relaxed vs raw; the rate cap)
  6.4 Choice of extrapolation model (odd7)
  6.5 Pointwise extrapolation on infeasible instances (M = 0; Fig S-dtv)
  6.6 Mitiq comparison
  6.7 Grover-iteration sweep
Word budget in the outline: about 1 100. Draft to the content; if it goes past
about 1 600, stop and propose cuts or a move to the supplement.

PROMISES METHODS MADE THAT SECTION 6 MUST KEEP
1. §5.3: the odd7 grid exists "to compare four extrapolation models with a
   degree of freedom to spare (Sect. 6)". 6.4 must do that comparison.
2. §5.4: "Sects. 6 and 7 report where the extrapolation misses the ideal."
   6.2 must report the simulation under-correction from zne_theory.md §7.4
   (on resolved fits the median standardized error (value − ideal)/SE is
   about −2.6 on odd/odd7 and −1.6 on planned; median bias −0.063, −0.021,
   −0.094; bootstrap-interval coverage 0.39, 0.46, 0.64). These are not
   macros yet (gap G15): add them to make_numbers.py from zne_theory.json.
   The cause ("folds scale gate noise but not readout or idling") is a
   hypothesis that was not tested; label it so or leave it to Discussion.
3. §5.5: rule v2 changed the reported value of \SimRuleVTwoChanged{} of
   \SimFitsTotal{} simulated fits. Methods already says it; §6 does not repeat
   it, but every §6 number must be the v2 number (sim_per_instance.csv
   columns without _v1).
4. §5.6: "In simulation we summarize these quantities over the 116 instances
   with M = 0." 6.5 must use exactly that population.
5. §5.7: Methods says that in simulation Mitiq folded its own circuits, so the
   simulation comparison mixes folding and fitting. 6.6 must be consistent with
   that (see TRAP 3).
6. §5.2 defines kept, D_TV, F_cl and H with the EXACT ideal as reference, and
   says so for "every metric below". Anything §6 introduces (recovery) must
   follow that or Methods must change (see TRAP 2).

TRAPS FOUND IN SESSION 1 (each one changes a sentence the notes propose)
1. The "planned" grid is two grids. For 277 of 463 instances the planner
   admitted fewer than two scale factors, and the instance ran on the
   fallback grid {1, 1.5, 2}: all 123 without signal and 154 with signal
   (\SimPlannedFloorTotal, \SimPlannedFloorNoSignal, \SimPlannedFloorSignal,
   \SimPlannedOnGrid = 186). Cross-tab of the planned-grid records (session
   1, from sim_per_instance.csv and the records' grid_source): of the 186 on
   a true planned grid, 177 resolved; of the 154 fallback instances with
   signal, 9 resolved. So the planned-grid "resolved" fraction mostly records
   whether the planner admitted a grid. Any planned-grid percentage must say
   which population it covers; preferably report the true-planned and the
   fallback populations separately. Add the cross-tab counts as manual
   macros with their definition.
2. The planner saw the simulation's noise. plan_scales chose each planned
   grid from the survival estimate S and P_ideal in hardware_subset.json,
   which come from the fake_marrakesh calibration (S is built from its
   median gate errors and each circuit's physical gate counts:
   hardware_subset.json:backend, median_gate_errors, policy), the same
   calibration the simulation's noise model is built from. So "odd vs planned at equal shots"
   compares a blind grid with one tuned on the same device model. State this
   where the grid result is stated (it is a condition of the result, not a
   flaw), and keep any claim about grid choice in general for Discussion.
3. Mitiq in simulation is not "the same counts". The note (hw_results.md §8)
   says "only the extrapolation differs". That is true on hardware only. In
   simulation Mitiq's fold_gates_at_random folded the same ISA circuit,
   sampled in the same job, with λ = 1 shared; its folded points differ from
   ours (e.g. P-n3-M1-00 on its planned grid {1, 1.25, 1.5}: Mitiq 0.186
   vs ours 0.186 at λ ≈ 1.25, 0.171 vs 0.165 at λ = 1.5), and its fit uses the
   scale factors it asked for, not the ones it realized. So "where our gate resolves the fit, the two agree (median
   difference 0.016 odd, 0.061 planned)" compares two pipelines, not two fit
   codes. Write it that way.
4. Recovery uses the sampled ideal. sim_results.md §1 defines recovery as
   (P_reported − P(λ=1)) / (P_ideal − P(λ=1)) with P_ideal from the sampled
   ideal run (hw_results.md §7 ¶1). Methods says every metric uses the exact
   ideal. Only n = 3 has an exact-ideal macro (\SimRecoveryPlannedNThreeExact
   = 0.886 vs 0.90 sampled). sim_per_instance.csv has both columns, ideal
   (sampled) and p_ideal_exact, so compute the exact variant for every n and
   grid (a median over existing columns, allowed under rule 1; record the
   definition in each macro's source comment) and use it.
   Do not mix the two. Recovery is also the subject of conflict C18 (style.md
   §6): define it once, in §6.2 or as one sentence added to Methods §5.2, and
   say which you chose.
5. Do not quote the pooled planned-grid recovery (0.25 over 347 feasible
   instances, \SimPlannedRecoveryPooled): it mixes n = 2–4 with n = 5–6,
   where nothing resolves. Quote per n.
6. "With signal" is not "feasible". 347 instances are feasible; 340 have
   signal; the 7 with M = 2^{n−1} are feasible but have P_ideal = P_u. The
   per-n tables use "with signal". Say which one each number uses.
7. The pointwise mechanism sentence is wrong as written. hw_results.md §7 ¶4
   says "weights that grow as the folded points approach the asymptote".
   The pointwise fits are unweighted (_pointwise_raw_matrix passes S = None).
   The mechanism is the amplification: each string's estimate is
   2^{−n} + (p_1 − 2^{−n}) e^{ĉ} with its own fitted rate, so the effective
   overhead e^{ĉ} is random and can reach e^{c_max}; at M = 0 every string's
   excess is shot noise (zne_theory.md §5). Rewrite on that basis.
8. "On both grids" for M = 0 means the odd grid {1, 3, 5} and the fallback
   grid {1, 1.5, 2}: every M = 0 instance on the planned grid ran on the
   fallback. Name the grids. sim_pathology.csv also has 60 odd7 rows; Methods
   promised the 116, so odd7 is supplementary at most.
9. The strict-rule median bias (−0.44 planned, −0.77 odd) is over instances
   with signal and mostly measures the λ = 1 values reported when the gate
   declines, not the extrapolations. Say so in the sentence that quotes it.
10. Why the strict rule, after clipping: hw_results.md §7 ¶3 "Open (Step 5)".
    Since reported values are clipped, "admits values outside [0, 1]" no
    longer separates strict from relaxed. Argue from what an unresolved fit's
    value is: at the rate cap it equals P_u + (P_1 − P_u) e^{c_max} (zne_theory
    §4, Methods §5.4), set by the cap, not by the data. Keep the range counts
    only as fitted-value counts, labelled as such.
11. The outline's "every n ≥ 3 λ = 5 point at P_u (|z| ≤ 2.3)" is false (P-n4-M2-02
    at λ = 5 has z = 2.8). Methods states 18 of 20. Do not reuse the outline
    wording anywhere.
12. fig_sim_grid plots all-instance fractions (sim_results.md §2) while the
    text quotes with-signal fractions, and its "planned" includes the
    fallback instances. Either the caption says exactly that, or the figure is
    regenerated (that is a code change: propose it, do not run it). The
    outline also places a combined sim + hardware M = 0 figure (Fig 10) in
    Sect. 7; decide with me whether §6 shows fig_sim_dtv or points forward.
13. The sim tables (tex/sim_table_{odd,odd7,planned}.tex) were written at
    04fcce4, before later zne.py changes (writing_scaffold.md §1). Before
    \input-ing one, check that it reflects rule v2 and the clip convention;
    if not, list it as a regeneration step for me.
14. Rounding (style.md, G12): numbers_auto.tex rounds half-up and keeps
    0.9375 at 4 dp. Use the macro as is; never retype a number.

Notation and terms to reuse exactly (from Methods; do not vary):
- P_sol, P_ideal (exact), P_u = M/2^n, P_ZNE, kept (Eq. eq:kept), D_TV
  (eq:dtv), F_cl (eq:fcl), H; index-register strings x (not z; C6).
- λ is the noise scale factor, then "scale factor"; realized λ is what was
  fitted.
- Grids: odd, odd7, planned, gentle, rule; plus "the fallback grid"
  {1, 1.5, 2}. Methods §5.3 describes the fallback but does not name it:
  add the name there in the same round in which §6 first uses it.
- informative scale factor, identifiable, resolved (Methods §5.5); "the
  reporting gate"; "reported value" = P_ZNE if resolved and identifiable, else
  the λ = 1 value, marked as not extrapolated.
- Exponential model Eq. eq:exp-model, amplitude A, rate c, cap c_max =
  \ExpRateMax.
- Families P and S; cells (family, g, n, class); classes M = 0, 1, 2, 3+.
- "Signal": P_ideal ≠ P_u.
Open conflicts that §6 touches: C5 (S survival vs family S), C14 (3+ vs
M3p), C18 (kept / recovery), C7 (k). Leave TODO comments; do not resolve.

Specific requirements:
1. Every claim in 6.1 and 6.2 is per n, with the population named (all /
   with signal / true-planned / fallback) and the grid named.
2. 6.2: report the under-correction (promise 2) next to the recovery, so the
   reader sees both how much of the gap the reported value closes and how far
   the resolved fits still sit from the ideal relative to their own SE.
3. 6.4: Richardson's lower median error is on 13 of 137 candidate fits; say
   it is more selective, not more accurate, with the counts as macros.
4. 6.6: one sentence on why Mitiq returns values where our gate declines
   (no gate), and the counts of values outside [0, 1] as fitted values.
5. 6.7: the n = 3 and n = 4 sweep, noisy vs ZNE-scalar vs analytic
   sin^2((2r+1)θ); one forward pointer to Sect. 7 for hardware.
6. Figures: write captions with \label{fig:sim-grid} etc.; each caption says
   grid, population, shots per scale factor (\SimZneShots) and noise model.
7. No "quantum advantage", "speedup", "robust" (unless to a named
   perturbation), "systematically", "consistently" unless every case agrees.

Hand-off at the end of the session:
- simulation.tex, the updated numbers files and make_numbers.py, any Methods
  edits (fallback-grid name; recovery definition if placed there), a
  cumulative patch, the compiled main.pdf.
- A status note paper/notes/status_after_s2.md: what §6 now claims, every
  new macro, open TODO(Arturo) items, unverified citations, and what §7
  (Hardware) must build on from §6.
```

## What changed from the outline and the notes

- The planned-grid population split (trap 1), the planner-saw-the-noise
  condition (trap 2), the Mitiq-folding difference (trap 3) and the
  unweighted pointwise fits (trap 7) are new from session 1. The notes still
  carry the old wording.
- Recovery must use the exact ideal or say why not (trap 4); Methods already
  commits to the exact ideal.
- The journal is EPJ Quantum Technology; main.tex comments and
  status_after_s0.md still say Quantum Information Processing.
- References come from soa-draper-thesis.bib first.
- The working protocol (two subsections per round, clean compile check,
  three lists, wait for OK) and the ban on commit-report prose are Arturo's
  instructions from session 1.
