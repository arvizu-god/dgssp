# Kickoff: writing session 2, round 2 (2026-11-30)

Use with `paper/prompt_s2_simulation.md`: paste its code block into a new
session, but replace its "State at the start of this session" bullets with the
block below. Everything else there (rules, protocol, promises, traps) stands.

```
State at the start of this session:
- Section 5 (Methods) is committed: nine subsections, tab:hw-protocol.
- Section 6 round 1 is committed in paper/tex/sections/simulation.tex:
  6.1 (sec:sim-grid, tab:sim-grid, fig:sim-grid) and 6.2 (sec:sim-recovery,
  eq:recovery, tab:sim-gap). Clean build: only the four TODO-verify
  citations are undefined. Two pre-existing appendix warnings (family_table
  too tall by 45 pt; duplicate hyperref id table.1) are not this session's.

Round 1 decisions (Arturo, 2026-11-30). Apply them first, in this round:
D-r1.1 "The planned run" stays as the name for the 463 grid = planned
  instances (on a planned or the fallback grid). Methods 5.3 already
  describes the planned and the fallback grid, but "the planner" and "the
  planned run" are used in 6.1 without ever being defined, and the
  planned-grid sentence is too dense to read. Fix in Methods 5.3: (a) say in
  plain steps how a planned grid is chosen and call that procedure "the
  planner" once; (b) define "the planned run" there; (c) keep the fallback
  grid's definition next to them. Section 6 then uses the three terms
  without re-defining them. Add all three to paper/notes/style.md.
D-r1.2 Keep P_rep for the reported value; add it to style.md.
D-r1.3 Recovery stays defined in 6.2 (C18 closed that way); record in style.md.
D-r1.4 C5: rename the survival estimate, not family S (record names and the
  Zenodo data use S-...). Define one macro in main.tex, e.g.
  \newcommand{\Ssurv}{S_{\mathrm{surv}}}, use it everywhere the survival
  estimate appears (methods.tex, simulation.tex, resources.tex stub,
  style.md table), and remove the C5 TODO comments. Propose the symbol to me
  in the hand-off if you prefer another.
D-r1.5 Regenerate fig_sim_grid (F1), and change the figure style for every
  figure from now on:
  - fig_sim_grid: fractions over instances WITH SIGNAL (as tab:sim-grid),
    the fallback grid as its own series (odd / planned grid / fallback),
    bias against the EXACT ideal. Data only from existing files; no new
    analysis. Then rewrite the caption to match.
  - Style, set once in make_figures.py (and alpha_robustness.py, which
    draws fig_alpha_depth): no axes titles (remove every ax.set_title,
    suptitle; the caption carries that text), and a font that matches the
    paper body, Computer Modern: rcParams font.family = serif,
    font.serif = ["cmr10"], mathtext.fontset = "cm",
    axes.formatter.use_mathtext = True (no usetex dependency). Panel
    letters (a), (b) only where a caption refers to them.
  - Rerun make_figures.py --set sim and --set hw (figures regenerate from
    data/ alone) and check each PDF by eye. Tests: run
    tests/test_paper_plotting.py and fix any test that asserted on titles.
D-r1.6 Word budget for Sect. 6: up to about 1 600 words of prose. Round 1 is
  about 960. If 6.3 + 6.4 push past it, propose what moves to the
  supplement instead of cutting content silently.

THIS ROUND: apply D-r1.1 to D-r1.6, then draft 6.3 (the reporting rule:
strict vs relaxed vs raw, the rate cap; TRAPS 9 and 10) and 6.4 (choice of
extrapolation model on odd7, label sec:sim-models; requirement 3; un-comment
the forward sentence at the end of 6.1). Rebuild clean, report, give the
three lists, and wait for my OK. Rounds 3 (6.5, 6.6) and 4 (6.7 and
paper/notes/status_after_s2.md) follow.
```
