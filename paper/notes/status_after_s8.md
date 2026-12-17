# Status after writing session 8 (appendices, read-through, submission files), 2026-12-12

Appendices A–H (`paper/tex/sections/appendix.tex`) are written, decisions
L1–L7 of `paper/prompt_s8_final.md` are applied (L5 only in part, §9), one
read-through from Sect. 1 to Appendix H is done, and the submission folder
`paper/submission/` is built. Nothing is committed.

**State of the tree at the start.** HEAD `df1e8b5`. The Sect. 2 rewrite and
session 7 were still uncommitted, so the repository wins over the prompt: the
cumulative patch against HEAD carries the Sect. 2 rewrite, session 7 and this
session; the session-only patch is against the tree as it was when this
session started (tree `6c231cdc1e5f8531238f6ef8d759ead552aa4705`, written from
a temporary index; it holds every tracked and untracked file of the working
tree at the start except `paper/tex/main_new.pdf`). `paper/tex/main_new.pdf`
and the two prompt files were not touched and are in neither patch.

## 1. Build and checks

Clean build (`latexmk -C`, then `latexmk -pdf`, in a scratch copy of
`paper/tex`, because a viewer locks `paper/tex/main.pdf`):

- 0 errors, 0 overfull boxes, 0 undefined references, 0 multiply defined
  labels, no duplicate hyperref id (L2), no "float too tall" (L3).
- Undefined citations: `TODO-verify-karp1972`, `TODO-verify-preskill2018`,
  `TODO-verify-qiskit-aer` only.
- Warnings left: three "No positions in optional float specifier" (the two
  Sect. 7 sidewaystables and the new sidewaystable D1; sidewaystable takes no
  position), and three hyperref "Difference between bookmark levels" from the
  `\bmhead` headings of the declarations (older).
- 44 pages: main text pp. 1–31 (declarations on p. 31), appendices A–H
  pp. 32–41 (about 10 pages, under L1's 12, so Appendix D stays), references
  pp. 41–44. Under the 45-page stop rule, by one page.
- `make_numbers.py --check`: current, 843 macros (765 before).
- `tests/test_paper_plotting.py`: passed.
- `git ls-files --eol -m`: every modified text file i/lf w/lf.
- `paper/submission/` builds from clean with the same result (44 pages, only
  the three TODO-verify citations undefined).

## 2. Decisions L1–L7

- **L1.** Appendices stay in the paper (about 10 pages). Each opens with a
  sentence saying what it holds and which section points to it.
- **L2.** `\counterwithin*{table,figure,equation}{section}` inside
  `appendices`, with `\theHtable`, `\theHfigure`, `\theHequation` set to
  `\Alph{section}.\arabic{...}`. Appendix floats are now A1, C1–C2, D1–D2,
  E1–E2, H1 and Fig. C1; the duplicate `table.1` id is gone.
- **L3.** `family_table.py` writes `\footnotesize` in place of `\small`
  (`conda run -n dgssp-paper python paper/scripts/family_table.py`); every row
  and the caption are kept, and the table fits. The output equals
  `paper/tex/family_table.tex` (converted from CRLF to LF on the way).
- **L4.** Read-through done (§5).
- **L5.** Declarations untouched; the web search on the QIP policy on
  AI-assisted writing waits for your approval (§9).
- **L6.** `paper/submission/` built (§10).
- **L7.** TODO-verify keys checked against the pools (§8).

## 3. What each appendix holds

| App. | Title | Holds | Pointed to from |
|---|---|---|---|
| A | Instance family | Table A1 (`family_table.tex`, 36 instances) | Sect. 5.1 |
| B | Resource-model derivations | QFT blocks; addition and its inverse (identity rotations, the skippable 2Σ(b−v₂)); offset; multi-controlled Z, H and X gates; guard bit (ΔCP = 4(b−1)+2n₊); asymptotic scaling (takeover n) | Sect. 4 (new pointer) |
| C | Calibration snapshots and the alpha fit | snapshots of jobs 2–3; Table C1 (fits of α: all, per scale factor, leave-one-out, CZ only, readout only); residuals at α̂ (Q9 reported); depth trend of α_r and of the exponent, Fig. C1; change between jobs, Table C2 (α_r per record, Q6) | Sect. 7.2 |
| D | Hardware per-record tables | Table D1 (sidewaystable, jobs 2 and 3, the existing `hw_table_results_2026-10-28/29.tex`); Table D2 (pointwise D_TV per record, jobs 1–2) | Sect. 7.1 (new pointer) |
| E | Drift tests and null results | Table E1 (drift tests, jobs 1–3: z, D_TV with interval and shot-noise null, p); Table E2 (null results of hw_results.md §6, rows 5–8 and 11–15; rows 9–10 not restored) | Sect. 7 |
| F | Reporting rule v1 and v2 | both rules; v2 adopted after job 1, before job 2; what changed under v2 | Sect. 5.5 (new pointer) |
| G | P-n3-M2-17 diagnostics | job 2 (random at every scale, marginals, D_TV to uniform, surplus on 001 and 000, qubit 98 shared with P-n2-M1-11) and job 3 (Q7 rule and verdict, the pre-registered sentence verbatim with its "day-2" = job 2 comment, post hoc qubits) | Sects. 7.2, 8.5 |
| H | Reproducibility | Zenodo and repository; Table H1 (job IDs, dates, creation and run times in UTC, commits, QPU seconds charged as integers, estimates); pre-registration commit and lead time; software versions and seeds | Sect. 5.9 (new pointer) |

Commit hashes, job IDs, run dates and package versions appear in prose only in
Appendix H, all as macros.

## 4. New macros

**numbers_auto.tex (78 new, via `make_numbers.py`).** Regenerate with
`conda run -n dgssp-paper python paper/scripts/make_numbers.py`. Every value is
a lookup in an existing data file; the script's `add_new()` skips names that
already exist.

- Drift tests, jobs 1–3 (26): `Job{One,Two,Three}Drift{NTwo,NThreeMTwo}{Tv,TvLo,TvHi,TvNull}`,
  `JobThreeDrift{NTwo,NThreeMTwo}P` (hw_*.json `drift`).
- Pointwise D_TV per record (37): `JobOne…Tv{Raw,Clip,Simplex}` for the job-1
  records with M ≥ 1 except P-n2-M2-03, and the four job-2 records
  (hw_*.json `records[].pointwise`).
- α per scale factor (11): `AlphaLambda{One,Three}{Lo,Hi,Pubs}`,
  `AlphaLambdaFive{,Lo,Hi,ChiSqRed,Pubs}` (fit.json `fits.lambda*`).
- Appendix G (4): `JobOneNThreeMTwoKeptModelAlpha`, `QSevenRandomK`,
  `QSevenFineThreshold` (preregistration_2026-10-29.json Q7 criteria),
  `NThreeMTwoItems`, `NThreeMTwoTarget` (hardware_subset).

Check: the coin-toss counts (5 lowered, 6 raised, max 0.998) recomputed from
the new per-record macros match `PointwiseCoinToss*`.

**numbers_manual.tex (15 new, each with `% src:`).** `JobOneNThreeMTwoQubits`,
`JobTwoNThreeMTwoQubits`, `NThreeMTwoSharedQubit`, `JobTwoNTwoQubits`
(manifests); `JobTwoNThreeMTwoMarginalMin/Max`,
`JobTwoNThreeMTwoProbZeroZeroOne` (1853/12288),
`JobTwoNThreeMTwoProbZeroZeroZero` (1645/12288), `JobTwoNThreeMTwoMaxAbsZ`,
`JobThreeNTwoLTwoOtherMin/Max`, `JobOneTvModelAlphaHatMeanDev`,
`JobOneTvModelAlphaHatP` (hw_results.md §4, §6, §9.3); `PythonVersion`,
`MatplotlibVersion` (requirements-lock.txt).

## 5. Read-through findings (L4)

Fixed (pointers and typos only):

1. Appendices B, D, F and H had no pointer from the main text. Added one
   parenthesis each in `resources.tex` (Table 2 sentence), `hardware.tex`
   (Table 6 sentence), `methods.tex` (Sect. 5.5, rule v2 sentence; Sect. 5.9,
   Table 3 sentence). No claim changed.
2. Appendix G pointed to `sec:disc-zne` for the limitation that is in
   `sec:disc-limits`; corrected.
3. The Q7 verdict in Appendix G now comes from `\QSevenLTwoCategory` and
   `\QSevenLOneCategory`; `hardware.tex` writes the same words as text
   ("L2 random, L1 fine"), so both say the same; left unchanged in the main
   text.

Not changed, TODO(Arturo):

4. Methods 5.5 says that under v1 "a point k standard errors below P_u also
   counted as informative". That is exact for "resolved"; for "informative" it
   holds only when the λ = 1 point was below P_u too (v1 took the side from the
   lowest scale factor). Comment in `appendix.tex` above Appendix F's "Rule v2
   replaced v1" sentence.

Checked, no finding:

- (a) Verdicts are in scorecard words everywhere (`\Q*Verdict` macros);
  "pre-registered" is said only of job 3 (D1) in every section and appendix.
- (b) One name per object: no "QFT adder", "Fourier adder", "data register",
  "comparator", "diffusion operator" anywhere. "Scalar ZNE" (the method, in
  two captions and Table 1) and "scalar estimator" (the object) both occur;
  "reporting rule" names the decision rule (v1, v2; Sect. 6.3, Appendix F) and
  "reporting gate" the step that applies it. Left as is.
- (c) Every number that appears in two sections uses the same macro.
- (d) "To our knowledge" occurs three times, in Sect. 1, Sect. 2.2 and
  Sect. 8.4, for the same narrowed claim.
- (e) No "advantage" or "speedup" in the prose (only in source comments).
- (f) All `\ref` resolve (0 undefined); each pointer read against its target.
- No two sections state different values or verdicts for the same thing
  (stop rule ii did not fire).

Prose grep (scientific-prose) over all of `paper/tex/sections` and `main.tex`:
only `---` in tables (empty cells) remains.

## 6. Earlier paragraphs changed, and why

- `resources.tex`, `hardware.tex`, `methods.tex` (two places): pointers to
  Appendices B, D, F, H (§5, item 1). Nothing else in the main text changed.

## 7. Open TODO(Arturo) items

New in this session (`appendix.tex`):

1. Exponents table: `resources_fits.json` effective exponents (42 fits per
   direction) are pointed to, not tabulated; a table needs about 80 new macros.
2. Table D1, job-3 half: the pooled fits (e.g. P-n2-M1-11_L1 0.922
   [0.885, 0.955]) differ from the per-grid fits of Table 8; they are flagged
   in the text. Keep or drop the job-3 half.
3. Pre-registration hash: the scripts record the sha256 of the CRLF file
   (`cee4f23f9999`); the LF blob on GitHub hashes differently (`d7863a97…`).
   Appendix H quotes no hash; if you add one, give both.
4. Python 3.11.16 and Matplotlib 3.11.1 come only from
   `requirements-lock.txt` (2026-10-03); qiskit, runtime, aer and mitiq are
   confirmed per job by `hw_table_config*.tex`.
5. Which script draws `fig_circuit` (`build_diagrams.py`?) and `fig_sim_grid`;
   name it in Appendix H.
6. Methods 5.5 v1 wording (§5, item 4).

Carried over (unchanged): title, authors and ORCIDs, keywords (`main.tex`);
funding, competing interests, author contributions, AI-use statement
(`declarations.tex`); Karp1972 and Preskill_2018 into `paper.bib`; Zheng2021,
Chang2009 and the two referee-report leads before the novelty sentence is
final; benoit2024oracle, beauregard2003, AbuGhanem and Tenev cells; and the
older items in `algorithm.tex`, `methods.tex`, `hardware.tex`,
`discussion.tex`, `resources.tex`, `simulation.tex`. Count of TODO(Arturo)
lines: algorithm 3, appendix 6, background 7, declarations 4, discussion 3,
hardware 4, introduction 5, methods 11, resources 3, simulation 1, main.tex 3.

## 8. Unverified citations (L7)

| Key in text | Claim | Pool entry |
|---|---|---|
| `TODO-verify-karp1972` | Subset Sum is NP-complete (Sect. 1) | `Karp1972`, `paper/tex/soa-draper-thesis.bib:863` (also `paper/soa-draper-thesis.bib:861`) |
| `TODO-verify-preskill2018` | NISQ term and regime (Sect. 1) | `Preskill_2018`, `paper/tex/soa-draper-thesis.bib:428` (also `paper/soa-draper-thesis.bib:425`) |
| `TODO-verify-qiskit-aer` | Aer simulator (Methods) | no entry in any pool; on the paper.bib "to add" list |

`TODO-verify-runtime-twirling` occurs only in a `methods.tex` comment, not in
a `\cite`. Keys still marked UNVERIFIED in source comments (in paper.bib, read
from notes only): `benoit2024oracle`, `tenev2026grover`, `liu2025sampling`,
`miranskyy2026bounded`.

## 9. Declarations (L5)

`declarations.tex` is unchanged: funding, competing interests, author
contributions and the AI-use statement remain TODO(Arturo). The comment with
the QIP policy (URL, date read) goes above the AI-use heading once you approve
the web search; it has not been run. Data and code availability unchanged
(the Zenodo DOI macro did not change).

## 10. Submission folder (L6)

`paper/submission/` (untracked; do not add it) is flat, because Editorial
Manager does not keep subfolders: `main.tex` with the sections inlined
(between `%% ---- begin/end <file>.tex` lines) and `\graphicspath` removed;
`sn-jnl.cls`, `sn-mathphys-num.bst`, `numbers_auto.tex`, `numbers_manual.tex`,
`paper.bib`, `main.bbl`; the seven generated tables it inputs
(`family_table`, `resources_table`, `hw_table_results`,
`hw_table_results_2026-10-28`, `hw_table_results_2026-10-29`,
`hw_table_grids`, `hw_table_grids_job3`); the eight figure PDFs it includes
(`fig_circuit`, `fig_resources`, `fig_sim_grid`, `fig_hw_signal`,
`fig_hw_sweep`, `fig_hw_zne`, `fig_hw_dtv`, `fig_alpha_depth`); and the
`main.pdf` built there from clean. The `% src:` comments are still in the
sources; strip them before upload if you do not want referees to see them.
Rebuild the folder with the scratch script `make_submission.py` (session 8)
or by hand after any change.

Checklist:

| Item | State |
|---|---|
| Class and .bst next to main.tex | done |
| Sources, macros, tables, .bib and .bbl | done |
| Only the figures used | done (8 PDFs) |
| Builds from clean in the folder | done |
| Title, keywords | open (TODO) |
| Authors, affiliations, ORCIDs, corresponding author | open (repo cannot supply) |
| Funding, competing interests, author contributions | open (yours) |
| AI-use statement and policy check | open (web search awaiting approval) |
| Karp1972, Preskill_2018, qiskit-aer in paper.bib | open |
| Cover letter | open (repo cannot supply) |
| Suggested (and excluded) reviewers | open (repo cannot supply) |
| Zenodo DOI live, repository public at the cited commit | to check |

## 11. Files and patches

Changed in this session: `paper/tex/sections/appendix.tex`,
`paper/tex/sections/{resources,hardware,methods}.tex` (pointers),
`paper/scripts/make_numbers.py`, `paper/scripts/family_table.py`,
`paper/tex/numbers_auto.tex`, `paper/tex/numbers_manual.tex`,
`paper/tex/family_table.tex`, `paper/tex/main.pdf` (in the patches; the file
on disk is locked), this note. `main.tex` and `declarations.tex` unchanged.

In `Claude outputs/`: `paper_s8_final_cumulative.patch` (against HEAD
`df1e8b5`: Sect. 2 rewrite, session 7, session 8, with
`paper/notes/status_after_s7.md`, `status_after_s8.md` and
`paper/tex/paper.bib` as new files), `paper_s8_final_only.patch` (against the
start-of-session tree), `main_s8_final.pdf`.

## 12. What is left

The TODO(Arturo) items of §7, the declarations, the QIP AI-policy check, the
three bibliography entries, and the submission items of §10 that the repository
cannot supply. No analysis, simulation or QPU work is open.
