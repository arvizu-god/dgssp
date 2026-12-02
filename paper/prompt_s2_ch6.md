# Prompt: writing session 2, finish Section 6 in one session (2026-11-30)

Replaces `paper/prompt_s2_simulation.md` and `paper/prompt_s2_round2.md` for the
rest of Section 6. Round 1 (6.1, 6.2) is committed; this session drafts 6.3 to
6.7, applies the round-1 decisions and writes the status note, with one review
at the end instead of three. Where this prompt and the repository disagree, the
repository wins: say so and follow it. Paste the block below into a new Claude
Code session at the repository root.

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for EPJ Quantum Technology
(Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, and three ibm_fez
jobs (the third pre-registered), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...`. Run latexmk through Git Bash
(MiKTeX's latexmk needs Perl), in paper/tex.

State at the start of this session:
- Section 5 (Methods) is committed: nine subsections, tab:hw-protocol.
- Section 6 round 1 is committed in paper/tex/sections/simulation.tex:
  6.1 (sec:sim-grid, tab:sim-grid, fig:sim-grid) and 6.2 (sec:sim-recovery,
  eq:recovery, tab:sim-gap). Clean build: only four TODO-verify citations
  are undefined. Two older appendix warnings (family_table too tall by
  45 pt; duplicate hyperref id table.1) are not this session's job.
- Already done in round 1, do not redo: the planned/fallback population
  split and its cross-tab macros, the "planner saw the simulation's noise"
  condition, exact-ideal recovery at every n and grid, the under-correction
  macros (standardized error, bias, coverage), the per-n populations of
  6.1 and 6.2.

USE THE WRITING SKILL. Load the scientific-prose skill (anthropic-skills:
scientific-prose) before writing a line, and follow it for every sentence:
one claim per paragraph, claim first, then the number with its uncertainty
and conditions; no inflated significance, no interpretive -ing tails, no
"rather than"/"not X but Y" unless a real reader holds X, no recap closers,
one name per object, em dashes at most about one per page. Run its self-audit
checklist and its grep on simulation.tex and on every Methods paragraph you
change.

Rules:
1. No QPU, no IBM service call, no new analysis. Raw records are never edited.
   Counting or looking up values in existing data files is allowed; say so in
   the macro's source comment. Redrawing a figure from existing data files is
   allowed (D5).
2. Every number in prose is a macro. Machine-readable source: add it to
   paper/scripts/make_numbers.py and regenerate (run --check afterwards).
   Source only in a .md note, or a count you made from data files: add it to
   paper/tex/numbers_manual.tex with "% src: <file> §<section>" or the count's
   definition. Never estimate. Before adding a macro, grep both numbers files
   (a duplicate macro breaks the build). List every new macro in the hand-off.
3. Citations: soa-draper-thesis.bib is the main pool (my MSc thesis
   bibliography), refs.bib holds the arXiv entries from the notes. Cite only
   keys from those two files. Anything else: \cite{TODO-verify-<topic>} and
   list it. Do not stack citations. Preskill_2018 and
   Preskill2018quantumcomputingin are the same paper; use one.
4. Keep my notation (paper/notes/style.md) and the skill's terminology list.
   Open conflicts stay as "% TODO(Arturo): Cn ..." comments in the .tex, not
   resolved silently (C5 and C18 are now resolved: D4, D3).
5. Prose is about the science. No commit hashes, clock times, file stamps or
   "the script wrote X" in the text. Provenance goes in "% src:" comments only.
6. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol for this session (whole chapter in one go):
- Do all of it in this session: decisions D1-D7 first, then 6.3, 6.4, 6.5,
  6.6, 6.7, then the status note. Do not stop between subsections.
- After each subsection, check it yourself: make_numbers.py --check, a
  latexmk build, the skill's grep. Fix what fails before moving on. Do not
  report to me between subsections.
- Stop and ask me only if (i) a data file contradicts this prompt in a way
  that changes a claim, or (ii) Section 6 passes about 1 600 words of prose
  and the cut is not obvious. Any other judgment call: make it, leave a
  "% TODO(Arturo): ..." comment, and list it at the end.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py passes. Report that in one line, then give
  me, outside the LaTeX: (a) open TODO(Arturo) items and new macros,
  (b) unverified citations, (c) claims that still need evidence, (d) prose
  word count of Section 6 per subsection, with proposed supplement moves if
  over budget.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the % so sentences do not run together.
- Record names in prose: \mbox{P-n3-M1-17}, and \_ inside names with an
  underscore.

----------------------------------------------------------------

DECISIONS (Arturo, 2026-11-30). Apply these first.

D1 Terms. "The planned run" stays as the name for the 463 grid = planned
   instances (on a planned or the fallback grid). Methods 5.3 describes the
   planned and the fallback grid, but "the planner" and "the planned run" are
   used in 6.1 without being defined, and the planned-grid sentence is too
   dense. In Methods 5.3: (a) say in plain steps how a planned grid is chosen
   and call that procedure "the planner" once; (b) define "the planned run";
   (c) keep the fallback grid's definition next to them. Section 6 then uses
   the three terms without defining them again. Add all three to
   paper/notes/style.md.
D2 Keep P_rep for the reported value; add it to style.md and remove its TODO.
D3 Recovery stays defined in 6.2 (C18 closed that way); record it in
   style.md and remove the C18 TODO comments.
D4 C5: rename the survival estimate, not family S (record names and the
   Zenodo data use S-...). Define one macro in main.tex,
   \newcommand{\Ssurv}{S_{\mathrm{surv}}}, use it wherever the survival
   estimate appears (methods.tex, simulation.tex, the resources.tex stub,
   the style.md table), and remove the C5 TODO comments.
D5 Figures. Regenerate fig_sim_grid, and change the style of every figure:
   - fig_sim_grid: fractions over instances WITH SIGNAL (as tab:sim-grid),
     the fallback grid as its own series (odd / planned grid / fallback),
     bias against the EXACT ideal. Data only from existing files. Rewrite
     its caption to match and remove the F1 TODO.
   - Style, set once in make_figures.py (and in alpha_robustness.py, which
     draws fig_alpha_depth): no titles on any axes (remove every
     ax.set_title and suptitle; the caption carries that text), and a font
     that matches the paper body, Computer Modern: rcParams font.family =
     "serif", font.serif = ["cmr10"], mathtext.fontset = "cm",
     axes.formatter.use_mathtext = True (no usetex). Panel letters (a), (b)
     only where a caption refers to them.
   - Rerun make_figures.py --set sim and --set hw, and alpha_robustness.py's
     figure step if it has a figure-only path (do not rerun its analysis).
     Look at every regenerated PDF. Fix any test in
     tests/test_paper_plotting.py that asserted on titles.
D6 Word budget for Section 6: about 1 600 words of prose. Round 1 is about
   960. Keep 6.3-6.7 tight; if the total goes over, finish the drafting and
   propose supplement moves at the end (protocol (d)), unless the cut changes
   a claim.
D7 Figures in 6.5 and 6.7 (default; I may override at review). The outline
   places a combined simulation + hardware M = 0 figure in Sect. 7, and
   make_figures.py --set hw draws the sweep and M = 0 with hardware points.
   So 6.5 and 6.7 point forward to those Sect. 7 figures (one pointer each)
   and do not include fig_sim_dtv or fig_sim_sweep in the main text. If a
   6.5 or 6.7 claim cannot be read without a simulation-only figure, include
   it and say why in the hand-off.

----------------------------------------------------------------

TASK: Writing phase, session 2 of 9 — finish Section 6, Simulation results.

Read first:
- paper/tex/sections/methods.tex (all of it: §6 uses its definitions and must
  keep its promises) and paper/tex/sections/simulation.tex (round 1).
- paper/notes/style.md (notation, terms, §6 open conflicts),
  paper/notes/paper_outline.md Part 2 "6 Simulation results".
- paper/notes/sim_results.md (generated; numbers per grid) and
  paper/notes/hw_results.md §7 (the six WP5 paragraphs) and §8 (Mitiq).
  Treat the quoted paragraphs there as raw material with known errors (see
  TRAPS), not as text to paste.
- paper/notes/zne_theory.md §4 (rate cap), §5 (pointwise failure).
- Data: paper/data/sim_summary.json, sim_per_instance.csv, sim_cells.csv,
  sim_models.csv, sim_pathology.csv, zne_theory.json, sim_sweep_fake/.
- Macros already available: grep "\\Sim" paper/tex/numbers_*.tex (strict,
  relaxed and raw rule numbers, model comparison, Mitiq, sweep and more).

Scope. Section 6 reports what came out of the simulation campaign. It does
not redefine anything Methods defines, and it does not quote hardware numbers
(at most one forward pointer to Sect. 7 per subsection).

Subsections to draft:
  6.3 The reporting rule (strict vs relaxed vs raw; the rate cap)
  6.4 Choice of extrapolation model (odd7), label sec:sim-models; then
      un-comment the forward sentence left at the end of 6.1
  6.5 Pointwise extrapolation on infeasible instances (M = 0)
  6.6 Mitiq comparison
  6.7 Grover-iteration sweep

PROMISES METHODS MADE THAT 6.3-6.7 MUST KEEP
1. §5.3: the odd7 grid exists "to compare four extrapolation models with a
   degree of freedom to spare (Sect. 6)". 6.4 must do that comparison.
2. §5.5: rule v2 changed the reported value of \SimRuleVTwoChanged{} of
   \SimFitsTotal{} simulated fits. Methods already says it; §6 does not repeat
   it, but every §6 number must be the v2 number (sim_per_instance.csv
   columns without _v1).
3. §5.6: "In simulation we summarize these quantities over the 116 instances
   with M = 0." 6.5 must use exactly that population.
4. §5.7: Methods says that in simulation Mitiq folded its own circuits, so the
   simulation comparison mixes folding and fitting. 6.6 must be consistent
   with that (TRAP 3).
5. §5.2 defines kept, D_TV, F_cl and H with the EXACT ideal as reference for
   every metric. Everything in 6.3-6.7 follows that.

TRAPS (each one changes a sentence the notes propose)
3. Mitiq in simulation is not "the same counts". The note (hw_results.md §8)
   says "only the extrapolation differs". That is true on hardware only. In
   simulation Mitiq's fold_gates_at_random folded the same ISA circuit,
   sampled in the same job, with λ = 1 shared; its folded points differ from
   ours (e.g. P-n3-M1-00 on its planned grid {1, 1.25, 1.5}: Mitiq 0.186 vs
   ours 0.186 at λ ≈ 1.25, 0.171 vs 0.165 at λ = 1.5), and its fit uses the
   scale factors it asked for, not the ones it realized. So "where our gate
   resolves the fit, the two agree (median difference 0.016 odd, 0.061
   planned)" compares two pipelines, not two fit codes. Write it that way.
5. Do not quote the pooled planned-grid recovery (0.25 over 347 feasible
   instances, \SimPlannedRecoveryPooled): it mixes n = 2–4 with n = 5–6.
6. "With signal" is not "feasible". 347 instances are feasible; 340 have
   signal; the 7 with M = 2^{n−1} are feasible but have P_ideal = P_u. Say
   which population each number uses.
7. The pointwise mechanism sentence is wrong as written. hw_results.md §7 ¶4
   says "weights that grow as the folded points approach the asymptote".
   The pointwise fits are unweighted (_pointwise_raw_matrix passes S = None).
   The mechanism is the amplification: each string's estimate is
   2^{−n} + (p_1 − 2^{−n}) e^{ĉ} with its own fitted rate, so the effective
   overhead e^{ĉ} is random and can reach e^{c_max}; at M = 0 every string's
   excess is shot noise (zne_theory.md §5). Rewrite on that basis.
8. "On both grids" for M = 0 means the odd grid {1, 3, 5} and the fallback
   grid {1, 1.5, 2}: every M = 0 instance in the planned run ran on the
   fallback. Name the grids. sim_pathology.csv also has 60 odd7 rows; Methods
   promised the 116, so odd7 is supplementary at most.
9. The strict-rule median bias (−0.44 planned, −0.77 odd) is over instances
   with signal and mostly measures the λ = 1 values reported when the gate
   declines, not the extrapolations. Say so in the sentence that quotes it.
10. Why the strict rule, after clipping: hw_results.md §7 ¶3 "Open (Step 5)".
    Since reported values are clipped, "admits values outside [0, 1]" no
    longer separates strict from relaxed. Argue from what an unresolved fit's
    value is: at the rate cap it equals P_u + (P_1 − P_u) e^{c_max}
    (zne_theory §4, Methods §5.4), set by the cap, not by the data. Keep the
    range counts only as fitted-value counts, labelled as such.
11. The outline's "every n ≥ 3 λ = 5 point at P_u (|z| ≤ 2.3)" is false
    (P-n4-M2-02 at λ = 5 has z = 2.8). Methods states 18 of 20. Do not reuse
    the outline wording anywhere.
13. The sim tables (tex/sim_table_{odd,odd7,planned}.tex) were written before
    later zne.py changes (writing_scaffold.md §1). Before \input-ing one,
    check that it reflects rule v2 and the clip convention; if not, do not
    input it, and list its regeneration as a step for me.
14. Rounding (style.md, G12): numbers_auto.tex rounds half-up and keeps
    0.9375 at 4 dp. Use the macro as is; never retype a number.
(Traps 1, 2, 4 were handled in round 1; trap 12 is settled by D5 and D7.)

Notation and terms to reuse exactly (from Methods; do not vary):
- P_sol, P_ideal (exact), P_u = M/2^n, P_ZNE, P_rep, kept (Eq. eq:kept),
  D_TV (eq:dtv), F_cl (eq:fcl), H, recovery R (eq:recovery); index-register
  strings x (not z; C6); survival estimate \Ssurv (D4).
- λ is the noise scale factor, then "scale factor"; realized λ is what was
  fitted.
- Grids: odd, odd7, planned, gentle, rule, and the fallback grid {1, 1.5, 2};
  "the planner"; "the planned run" (D1).
- informative scale factor, identifiable, resolved (Methods §5.5); "the
  reporting gate"; "reported value" = P_ZNE if resolved and identifiable,
  else the λ = 1 value, marked as not extrapolated.
- Exponential model Eq. eq:exp-model, amplitude A, rate c, cap c_max =
  \ExpRateMax.
- Families P and S; cells (family, g, n, class); classes M = 0, 1, 2, 3+.
- "Signal": P_ideal ≠ P_u.
Open conflicts that 6.3-6.7 touch: C14 (3+ vs M3p), C7 (k). Leave TODO
comments; do not resolve.

Specific requirements:
1. 6.3: name the population of every number (with signal / feasible / all)
   and the grid; TRAPS 9 and 10.
2. 6.4: Richardson's lower median error is on 13 of 137 candidate fits; say
   it is more selective, not more accurate, with the counts as macros.
3. 6.5: the 116 instances with M = 0, on the odd and the fallback grid
   (TRAPS 7, 8).
4. 6.6: one sentence on why Mitiq returns values where our gate declines
   (no gate), and the counts of values outside [0, 1] as fitted values
   (TRAP 3).
5. 6.7: the n = 3 and n = 4 sweep, noisy vs ZNE-scalar vs analytic
   sin^2((2r+1)θ); one forward pointer to Sect. 7 for hardware.
6. Captions: \label{fig:sim-...}; each caption says grid, population, shots
   per scale factor (\SimZneShots) and noise model.
7. No "quantum advantage", "speedup", "robust" (unless to a named
   perturbation), "systematically", "consistently" unless every case agrees.

Hand-off at the end of the session:
- simulation.tex, methods.tex (D1, D4), main.tex (\Ssurv), the numbers files
  and make_numbers.py, make_figures.py and alpha_robustness.py (D5), the
  regenerated figure PDFs, style.md, a cumulative patch against the current
  HEAD, and the compiled main.pdf.
- A status note paper/notes/status_after_s2.md: what §6 now claims, every
  new macro, open TODO(Arturo) items, unverified citations, the word count,
  and what §7 (Hardware) must build on from §6 (including the D7 forward
  pointers it has to honor).
```

## What changed from `prompt_s2_simulation.md`

- One session for 6.3–6.7 with self-checks per subsection and a single review
  at the end; stop only for a data contradiction or a budget cut that changes
  a claim.
- Round-1 decisions D1–D6 added; D7 (forward pointers for the M = 0 and sweep
  figures) is a default Arturo can override at review.
- Removed what round 1 already did: traps 1, 2, 4, promise 2 (under-correction
  macros), requirements on 6.1–6.2, the "name the fallback grid" note. Trap 12
  is settled by D5 and D7; C5 and C18 are closed.
- Environment line added (conda run, Git Bash for latexmk).
