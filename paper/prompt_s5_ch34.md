# Prompt: writing session 5, Sections 3 and 4 (algorithm, resource model) in one session (prepared 2026-12-01)

Drafts Section 3 (`paper/tex/sections/algorithm.tex`) and Section 4
(`paper/tex/sections/resources.tex`), with one review at the end, in the
format of `prompt_s4_ch8.md`. Built from `paper/notes/status_after_s4.md`, from
`resource_model.md` and from what sessions 1–4 left pointing at Sects. 3
and 4. Where this prompt and the repository disagree, the repository wins:
say so and follow it. Commit sessions 2–4 before starting, so this session's
patch is against a clean HEAD. Paste the block below into a new Claude Code
session at the repository root.

Why Sections 3 and 4 together: both are contribution C1 and share one
notation (n₊, ω, b with its guard bit, g(w)). Methods, Sect. 7 and Sect. 8
already point to Sect. 4 for the survival estimate, the routing factor, the
guard-bit cost and the diffuser takeover. About 1 600 words in all, the size
of Sect. 7.

Proposed plan for the sessions left (the prompt for each is written at the
end of the session before it):

| Session | Work |
|---|---|
| 5 | Sects. 3 and 4 (this prompt) |
| 6 | Sect. 2, Background and related work, with Table 1 (gap G1) |
| 7 | Sect. 1 (Introduction), Sect. 9 (Conclusion), the abstract |
| 8 | Appendices, declarations, one full read-through, submission files |

```
PROJECT CONTEXT — Paper A (Draper–Grover Subset Sum on heavy-hex hardware)

I am Arturo Arvizu. I am writing a journal paper for EPJ Quantum Technology
(Springer Nature, sn-jnl, sn-mathphys-num), US English, from my repository
github.com/arvizu-god/dgssp (package dgssp, Qiskit 2.x). The evidence is
frozen: a 463-instance simulation campaign on fake_marrakesh, three ibm_fez
jobs (the third pre-registered), and the resource sweep of 2026-09-06
(paper/data/resources.json), archived on Zenodo.

Environment: Windows, repo root C:\Users\Arturo Arvizu\python\dgssp. Run
Python as `conda run -n dgssp-paper python ...` (write multi-line Python to a
script file; conda run refuses arguments with newlines). The base `python`
on PATH has no dgssp: tests and scripts must use the dgssp-paper env. Run
latexmk through Git Bash (MiKTeX's latexmk needs Perl), in paper/tex. If a
PDF viewer locks paper/tex/main.pdf, build in a copy of paper/tex and
paper/figures in the scratchpad and copy the PDF back when the lock is gone.
Line endings: the repo has core.autocrlf=false, the system gitconfig true.
Edit files with the Edit tool or with Python that writes bytes as read
(`newline=""`); Path.write_text on Windows turns LF files into CRLF. Check
`git ls-files --eol -m` before the hand-off: no file may go from i/lf to
w/crlf.

State at the start of this session:
- Sections 5 (Methods), 6 (Simulation), 7 (Hardware) and 8 (Discussion) are
  drafted. Sections 1-4 and 9 are stubs (headers and %% notes, no prose).
- algorithm.tex and resources.tex hold their %% header notes and TODO lines
  only. Fig. 1 (figures/fig_circuit.pdf), Table 2 (tex/resources_table.tex)
  and Fig. 4 (figures/fig_resources.pdf) exist and are not yet placed in the
  text.
- Clean build: only four TODO-verify citations undefined (sabre, duchi2008,
  qiskit-aer, qiskit). Older warnings that are not this session's job:
  family_table float too tall by 45 pt, duplicate hyperref id table.1, two
  "No positions in optional float specifier" in Sect. 7. Fig. hw-dtv floats
  past the Section 8 heading; I decided to leave it until Sects. 4 and 9
  have text: check where it lands after this session and report, do not fix.
- Read paper/notes/status_after_s4.md first, then status_after_s0.md and
  writing_scaffold.md (gaps G1-G12).

USE THE WRITING SKILL. Load the scientific-prose skill (scientific-prose:
scientific-prose) before writing a line, and follow it for every sentence:
one claim per paragraph, claim first, then the number with its conditions;
no inflated significance, no interpretive -ing tails, no "rather than"/"not X
but Y" unless a real reader holds X, no recap closers, one name per object
("Draper adder" every time, never "QFT adder" or "Fourier adder"), em dashes
at most about one per page. Run the skill's self-audit checklist and its
grep on algorithm.tex, resources.tex and every paragraph you change
elsewhere.

Headings: subsection titles are plain noun phrases, like Methods'
("Instances", "Metrics", "Noise scaling"). No questions, no "What X is and
what it is not", no "Why ...", no titles that tell a story.

Rules:
1. No QPU, no IBM service call, no new analysis, no new simulation, no new
   transpilation. Raw records are never edited. Counting or looking up
   values in existing data files is allowed; say so in the macro's source
   comment. Redrawing a figure from stored data (resource_scaling.py
   --figure-only) is allowed for H5 only.
2. Every number in prose is a macro. Machine-readable source: add it to
   paper/scripts/make_numbers.py and regenerate (run --check afterwards).
   Source only in a .md note, or a count you made from data files: add it to
   paper/tex/numbers_manual.tex with "% src: <file> §<section>" or the
   count's definition. Never estimate. Before adding a macro, grep both
   numbers files (754 auto macros, about 200 manual); the resource macros
   exist already (see NUMBERS). List every new macro. Closed-form
   expressions (2b(b-1), g(w) = 8w^2 - 32w - 36) are math, not macros.
3. Citations: soa-draper-thesis.bib is the main pool, refs.bib holds the
   arXiv entries from the notes. Cite only keys from those two files. Every
   refs.bib entry is marked UNVERIFIED: attribute to it only what the notes
   say it shows, one claim per citation, and list each one you use. Anything
   not in either file: \cite{TODO-verify-<topic>} and list it. Keys you will
   likely need: Draper2000 (the Draper adder), Grover1997, Coppersmith2002
   (QFT), Barenco1995 (multi-controlled gates), Bellman1954503 (already used
   in Methods for the DP count). Boyer et al. (r_opt for M solutions) is in
   neither file: TODO-verify-boyer1998 if you cite it. Do not stack
   citations.
4. Keep my notation (paper/notes/style.md, D1-D11) and the skill's
   terminology list. Open conflicts stay as "% TODO(Arturo): Cn ..."
   comments. These sections touch C3 (α), C6 (z), C7 (k), C8 (Δ), C11 (code
   names n_sum, n_ind never appear in prose), C13 (n as a sample size).
5. Prose is about the science. No commit hashes, job IDs, clock times, file
   stamps, function names or "the script wrote X" in the text. Name the
   software and its version once where a number depends on it (Qiskit
   2.5.2, H3). Provenance goes in "% src:" comments only.
6. Sect. 4 is a model plus a measurement on transpiled circuits. It never
   reports a hardware result: the survival estimate's outcome on ibm_fez is
   Sect. 7's (TRAP 9). Every measured number in Sect. 4 is from the
   transpile-only sweep on three fake backends, and the text says so.
7. I commit and push myself. Never commit. Hand back files and a cumulative
   patch.

Working protocol (both sections in one go):
- Decisions H1-H9 first, then Sect. 3, then Sect. 4, then the Sect. 8 and
  Methods rechecks (H9), then the status note. Do not stop between
  subsections.
- After each subsection: make_numbers.py --check, a latexmk build, the
  skill's grep. Fix what fails before moving on.
- Stop and ask me only if (i) a note or data file contradicts this prompt in
  a way that changes a claim, (ii) the H5 redraw changes
  tex/resources_table.tex or any number drawn in Fig. 4, or (iii) the two
  sections together pass about 1 750 words of prose and the cut is not
  obvious. Any other judgment call: make it, leave a "% TODO(Arturo): ..."
  comment, and list it at the end.
- At the end: rebuild from clean (latexmk -C, then latexmk -pdf): 0 errors,
  0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
  TODO-verify citations may be undefined; make_numbers.py --check passes;
  tests/test_paper_plotting.py and tests/test_resource_model.py pass. Report
  that in one line, then give me, outside the LaTeX: (a) open TODO(Arturo)
  items and new macros, (b) unverified citations, (c) claims that still need
  evidence, (d) prose word count per subsection, with proposed cuts if over
  budget, (e) where Fig. hw-dtv now lands.
- Write "% src:" after every sentence that carries a number or a claim from
  a file, with a space before the %.

----------------------------------------------------------------

DECISIONS (defaults; I may override at review). Apply these first.

H1 Structure. Section 3, about 700 words, three subsections:
     3.1 sec:alg-iteration  Registers and one Grover iteration (~300)
     3.2 sec:alg-encoding   Signed encoding and the guard bit (~250)
     3.3 sec:alg-count      Iteration count (~150)
   Section 4, about 900 words, four subsections:
     4.1 sec:res-counts     Gate counts per iteration (~300; Table 2)
     4.2 sec:res-asymptotics  Asymptotic scaling (~150)
     4.3 sec:res-measured   Routing and measured overheads (~250; Fig. 4)
     4.4 sec:res-survival   Survival estimate (~200)
   Keep each %% header block; replace the TODO lines. Section labels
   sec:algorithm and sec:resources stay.
H2 Two-qubit counts. Methods already writes N_{2q} for the two-qubit gates
   of a transpiled circuit (methods.tex, with a TODO asking Sect. 4 to
   match). Use N_{2q} and N_{1q} (physical single-qubit gates, virtual Z
   rotations excluded) for transpiled counts, and N_{2q}^{ref}(n, b, r) for
   the ancilla-free reference count. Then
   \Ssurv = (1 - ε_2)^{N_{2q}} (1 - ε_1)^{N_{1q}}, Eq. label eq:ssurv. The
   n_2, n_1 of style.md §1 and the resources.tex header read as "n at 2":
   replace them (header comment and style.md, as D12), and remove the
   Methods TODO once the symbols agree.
H3 Multi-controlled Z cost: write g(w) for the CX count of a width-w
   multi-controlled Z in the reference synthesis (g(1) = 0, g(2) = 1,
   g(w) = 8w^2 - 32w - 36 for w ≥ 8, the values for w = 3..7 from Table 2's
   comment or resource_model.md §5.2). Do not introduce f(k) (C7: k is the
   item index). Name the reference once: Qiskit 2.5.2's ancilla-free
   synthesis at optimization level 0 in the {cx, u} basis; it is a function
   of (n, b) alone and an upper bound on what the default synthesis does.
H4 Effective exponents (two_q ~ b^α, ~ n^β, resource_model.md §10): leave
   them out of the main text. α is the noise factor (C3), the fits are
   descriptive over 2 ≤ n ≤ 8, 3 ≤ b ≤ 8 only, and the n = 8 row is a
   fit-window artefact. One comment line in resources.tex says where they
   are (resources_fits.json) for the supplement.
H5 Fig. 4 legend (gap G4): it reads "ZNE limit on ibm_fez (71–194 2Q)".
   Change the label in resource_scaling.py (line ~885) to name the odd grid
   and job 1, e.g. "odd-grid ZNE limit, job 1 (71–194 2Q)", and redraw with
   `resource_scaling.py --figure-only` (reads the stored resources.json and
   hw_summary.json; no transpilation). Before and after, diff
   tex/resources_table.tex: it must come out byte-identical (else stop,
   protocol (ii)). Say in the status note which cells the redrawn figure
   outlines as fitting under the band.
H6 Fig. 1 (fig_circuit.pdf) is not regenerated. Place it in 3.1 at
   \textwidth or less, label fig:circuit, and check the caption and text
   against its symbols (x_k for index bits, ω for the offset, O_{\tilde t}
   for the target comparison, D for the diffuser; tex/diagrams/
   fig_circuit.tex). If a symbol in the figure disagrees with the text,
   keep the figure, leave "% TODO(Arturo): Fig. 1 symbol ..." and list it.
H7 Table 2 (tex/resources_table.tex, generated): place it in 4.1, label
   tab:resources, \input it unchanged. Its symbols (n_+, ω, z, g) are the
   ones the prose uses. z (zero bits of the encoded target) clashes with
   the z-scores of Sect. 7 (C6): keep z here, define it in 4.1, and leave
   "% TODO(Arturo): C6".
H8 Sect. 3 states once that M is known from the classical count (Methods
   sec:methods-instances): the paper characterizes the circuit on instances
   whose answer is known; it is not a solver that learns M. The M = 0 rule
   (r_opt evaluated at M = 1) is already in Methods: point to it, do not
   restate it differently.
H9 Rechecks once Sect. 4 exists:
   - Sect. 8.1 (discussion.tex) carries "% TODO(Arturo): recheck every
     Sect. 4 pointer and number once Section 4 is drafted." Check each of
     its Sect. 4 claims (arithmetic outweighs the ancilla-free diffuser over
     the grid, takeover at n = \DiffuserTakeoverBSix for b = 6, guard bit
     \GuardTwoQMin--\GuardTwoQMax, routing \RoutingMin--\RoutingMax, median
     \RoutingMedian) against what Sect. 4 now says. If all hold, delete the
     TODO; if not, fix 8.1 and say why.
   - Methods points to Sect. 4 for \Ssurv (sec:methods-instances,
     sec:methods-scaling) and simulation.tex 6.1 describes it; check that
     the wording matches Eq. eq:ssurv (median errors of the calibration,
     physical gate counts of the transpiled circuit).

----------------------------------------------------------------

TASK: Writing phase, session 5 of 9 — Section 3 (The algorithm and its
encoding) and Section 4 (Resource model).

Read first:
- paper/tex/sections/algorithm.tex and resources.tex (stubs and their %%
  headers), methods.tex (all: notation already fixed there), the first
  paragraph of hardware.tex 7.2 (the a priori survival test), discussion.tex
  8.1, main.tex preamble (\Ssurv).
- paper/tex/resources_table.tex; paper/tex/diagrams/fig_circuit.tex.
- paper/notes/resource_model.md (all of it: it is the source of both
  sections); style.md (all); paper_outline.md Part 2 §3 and §4;
  instance_family.md §1.1-§1.2 (register width, a_max); writing_scaffold.md
  §3 (G4); status_after_s4.md §8 item 1 (contribution C1 as Sect. 9 will
  state it).
- src/dgssp/encoding.py (build_encoding) and
  src/dgssp/solvers/draper_grover.py (optimal_iterations, build_circuit)
  only to check a statement; paper/scripts/resource_scaling.py for H5 and
  for how the transpiled count was chosen across seeds (find_best_seed).

Scope. Section 3 describes the circuit DGSSPSolver builds: registers, the
four blocks of one iteration, the signed encoding with its offset and guard
bit, and the iteration count, so that a reader can rebuild the circuit from
the text and Fig. 1. Section 4 counts it: closed forms per iteration
checked against every built circuit, the reference synthesis that makes a
closed form possible, the asymptotic statement as a limit, the overheads
measured on transpiled circuits (routing, ancilla borrowing, signed items,
guard bit), and the survival estimate as the a priori criterion that
Sects. 5-7 use. Neither section reports a hardware result.

WHAT EARLIER SECTIONS LEFT FOR SECTIONS 3 AND 4 (each must be answered)
1. methods.tex 5.1: "a sum-register width b ∈ {3,4,5} (Sect. 3)" -> Sect. 3
   defines b with the guard bit, so that sentence reads right.
2. methods.tex 5.1 and 5.3, simulation.tex 6.1: "\Ssurv, the survival
   estimate of Sect. 4" -> Eq. eq:ssurv in 4.4 (H2).
3. methods.tex 5.3: "% TODO(Arturo): N_{2q} ..." -> H2.
4. discussion.tex 8.1: the Sect. 4 recheck TODO -> H9.
5. writing_scaffold.md G4: Fig. 4 legend -> H5.
6. status_after_s4.md §8 item 1: the contribution C1 sentence ("exact gate
   counts per iteration, checked on 144 circuits; heavy-hex routing
   ×1.25–2.08 (median 1.64); signed items at zero two-qubit cost; the guard
   bit costs 29–168 2Q per iteration; the arithmetic outweighs the
   ancilla-free diffuser up to n = 9 at b = 6") -> Sect. 4 must support
   each clause, or the status note says which clause changes. "Signed items
   at zero two-qubit cost" needs TRAP 7's qualifier.

TRAPS (each one changes a sentence the notes or the outline propose)
1. "0.78 × 2.1 (routing) = 1.64 exactly" (resource_model.md §8 item 2): the
   2.1 has no source. The quoted routing factor is transpiled over the
   ancilla-free reference, \RoutingMin--\RoutingMax, median \RoutingMedian;
   borrowing is default synthesis over the same reference, median
   \BorrowMedian. Quote the two ratios; do not multiply or divide them.
2. "not the factor 3-5 that a naive all-to-all-to-heavy-hex argument
   suggests" (§10): no source. Leave it out.
3. Diffuser takeover. The arithmetic block (adder plus QFT blocks,
   4b(n + b - 1) at n_+ = n) exceeds one diffuser MCZ g(n) up to n = 9 at
   b = 6; the diffuser overtakes it from n = \DiffuserTakeoverBSix (b = 6),
   \DiffuserTakeoverBEight (b = 8), \DiffuserTakeoverBTen (b = 10), all past
   the grid's n ≤ 8. So "the arithmetic outweighs the diffuser over the
   measured grid" is right, and "the diffuser dominates" is a statement
   about the limit only. Write "from n = 10", never "up to n = 10".
4. The asymptotic Θ(n²) per iteration (whole circuit
   Θ(2^{n/2} n² / √M)) holds only (a) for items bounded by a polynomial in
   n, so b = Θ(log n), and (b) in the ancilla-free reference. State both
   conditions with the claim. The default synthesis borrows idle register
   qubits and lands below the reference (median \BorrowMedian), so the
   hardware does not pay the reference's g(n); say that in 4.3, not as an
   asymptotic claim.
5. g(w) is measured, not derived: Qiskit 2.5.2, translating a bare
   multi-controlled X; the quadratic form is exact for w ≥ 8 (checked to
   15 controls). A Qiskit upgrade moves it. Say "in this synthesis", not
   "the cost of a multi-controlled Z".
6. 2π multiples: the code emits the controlled phases whose angle is a
   multiple of 2π (resource_model.md §3.1); the closed forms count them,
   and optimization level 3 removes most of them. The sparse-minus-dense
   transpiled difference (§10: -272 to +90, median -40) is a measured range;
   quote it through new manual macros or leave it out. No "~5 %": no data
   file holds it.
7. Signed items. The offset adds 2b single-qubit phase gates per iteration
   and zero two-qubit gates in the closed form; transpiled, negating one item
   changed the count by \SignedDeltaMin{} to \SignedDeltaMax{} (median
   \SignedDeltaMedian) over \SignedPairs{} pairs. Do not write "free" or
   "no cost": it costs \SignedPhaseMin--\SignedPhaseMax{} phase gates.
8. Guard bit: \GuardTwoQMin--\GuardTwoQMax{} two-qubit gates and
   \GuardCpMin--\GuardCpMax{} controlled phases per iteration, one qubit.
   "An order of magnitude more than the signed overhead" (§10) compares
   against a two-qubit overhead of zero: give the two numbers, no ratio.
   The guard bit's job (no wrap-around in the modular adder) goes in 3.2;
   the closed form ΔCP = 4(b-1) + 2n_+ is in Table 2.
9. Survival estimate. \Ssurv is an estimate, optimistic, never a bound
   (style.md §2): it ignores idling, crosstalk, leakage and readout, and
   treats every gate error as fatal; virtual Z rotations are not counted.
   Its outcome on ibm_fez ("about twice too far out") is Sect. 7.2's: do not
   report it in Sect. 4. resource_model.md §10's table (fake_marrakesh,
   median 2Q error 3.29e-3) may give one example at n = b = 8 through
   manual macros; "nine orders of magnitude below useful" and "a sweep into
   a wall" stay out (inflated, skill pattern A).
10. The second tabular of Table 2 is dense, all-positive items at the
   listed widths, not the hardware instances (its own comment says "the
   register widths of the hardware job's instances"). Hardware gate counts
   come from Table hw-results only (e.g. P-n3-M1-17 at r = 1). Do not set
   a Table 2 row beside a hardware record.
11. Routing was measured on three fake backends (fake_fez, fake_marrakesh,
   fake_torino), one iteration, optimization level 3, SABRE seeds 0-31.
   find_best_seed keeps the seed with the lowest two-qubit error on the
   fake backend's calibration (ties broken by fewer two-qubit gates), not
   the fewest gates: say "the layout with the lowest calibrated two-qubit
   error", not "the best routing". Transpile only, no execution, no noise:
   never call it a hardware measurement.
12. b. The outline's "b = ⌈log2(range)⌉ + 1" is loose. Write it from
   build_encoding: with S₋ the sum of the negative items and S₊ that of the
   positive ones, offset = -S₋ and b = ⌈log2(S₊ - S₋ + 1)⌉ + 1, the +1 being
   the guard bit. The range S₊ - S₋ + 1 does not change when an item's sign
   flips, so b does not (TRAP 7 depends on it).
13. r_opt. The outline's ⌊π / (4 arcsin √(M/2^n))⌋ omits two rules of
   optimal_iterations: the result is at least 1, and it is 1 when M ≥ 2^n.
   The M = 0 rule is Methods' (H8).
14. Four QFT blocks per iteration, and the middle pair (the QFT† closing the
   addition and the QFT opening the uncompute) cannot cancel: the target
   comparison sits between them and is diagonal in the computational basis,
   so it does not commute with the QFT. Say why in one sentence; marking
   |0...0> instead of the target moves X gates and leaves the four blocks.
15. n is the item count (C13). The 144 circuits, 432 transpilations and 36
   cells are \ResCircuitsChecked, \ResRecords, \ResCells: write "on 144
   circuits", never "n = 144".

NUMBERS (existing macros; grep both files before adding any)
- \ResCircuitsChecked (144), \ResRecords (432), \ResCells (36).
- \RoutingMin, \RoutingMax, \RoutingMedian; \BorrowMin, \BorrowMax,
  \BorrowMedian.
- \SignedDeltaMin, \SignedDeltaMax, \SignedDeltaMedian, \SignedPairs,
  \SignedPhaseMin, \SignedPhaseMax.
- \GuardTwoQMin, \GuardTwoQMax, \GuardCpMin, \GuardCpMax.
- \DiffuserTakeoverBSix, \DiffuserTakeoverBEight, \DiffuserTakeoverBTen.
- Probably new (manual, src resource_model.md): g(8) - g(7) = 80 (§7), the
  arithmetic block at n = b = 8 (480 CX against 220 per MCZ, §8 item 1),
  the median ε_2 of fake_marrakesh (3.29e-3, §10), any \Ssurv example
  (§10 table), the sparse-minus-dense range (§10). Check
  numbers_auto.tex first: the hardware calibration medians may exist as
  auto macros under another name.

Notation and terms to reuse exactly (Methods, Sects. 6-8; do not vary):
n, b (guard bit included), M, r, r_opt, a_k, T, x_k; P_sol, P_ideal, P_u;
\Ssurv; N_{2q}, N_{1q} (H2); index register, sum register; the Draper
adder; target comparison; diffuser; "the a priori survival test" (Sect. 7
only); ancilla-free reference; ibm_fez, fake_marrakesh, fake_fez,
fake_torino as \texttt{fake\_...}.

Specific requirements:
1. 3.1: the two registers and their widths, the initial Hadamards, one
   iteration as add, mark, uncompute, diffuse, with Fig. 1; the four QFT
   blocks and why the middle pair stays (TRAP 14); no ancilla declared.
2. 3.2: offset and why every reachable sum is then non-negative; b with the
   guard bit (TRAP 12); the guard bit against wrap-around; b unchanged by
   sign flips; the encoded target T + offset.
3. 3.3: r_opt with its two rules (TRAP 13), M known (H8), point to Methods
   for M = 0.
4. 4.1: closed forms per iteration (Table 2), each checked on
   \ResCircuitsChecked{} circuits; n_+, ω, z defined; the ancilla-free
   reference and g(w) (H3, TRAP 5); the 2π multiples (TRAP 6);
   N_{2q}^{ref}(n, b, r) = r[4b(b-1) + 4n_+b + g(b) + g(n)].
5. 4.2: the limit statement with its two conditions (TRAP 4), and the
   measured grid is adder-dominated, takeover from n = 10 at b = 6
   (TRAP 3).
6. 4.3: routing and borrowing as two ratios (TRAP 1, TRAP 11), signed items
   (TRAP 7), guard bit (TRAP 8), Fig. 4 with the redrawn legend (H5).
7. 4.4: Eq. eq:ssurv (H2), what it counts and ignores (TRAP 9), that
   Methods uses it to choose the tenth hardware instance and the planned
   grid (pointers), and that Sect. 7.2 tests it.

Hand-off at the end of the session:
- algorithm.tex, resources.tex, every earlier paragraph you changed (say
  why), the numbers files and make_numbers.py, style.md (D12), the redrawn
  fig_resources.pdf and resource_scaling.py, a cumulative patch against the
  current HEAD (figures as binary: git diff --binary --no-textconv; new
  files via git diff --no-index; check it applies to a git archive export
  with core.autocrlf=false), and the compiled main.pdf.
- A status note paper/notes/status_after_s5.md: what Sects. 3 and 4 now
  claim, every new macro, open TODO(Arturo) items, unverified citations,
  the word count, where Fig. hw-dtv lands, and the C1 contribution
  sentence rewritten against what Sect. 4 now says. End it with the prompt
  for session 6 (Sect. 2) as paper/prompt_s6_ch2.md, in this format.
```

## Why these traps (found while closing session 4)

- **TRAPS 1–2** are `resource_model.md` §8 item 2 and §10 "Routing
  overhead": the 2.1 and the "3–5" have no data behind them.
- **TRAP 3**: `status_after_s4.md` §8 item 1 said "up to n = 10" (corrected
  to n = 9 on 2026-12-01); §8 item 1 of the resource note says the diffuser
  overtakes *at* n = 10. Check: at b = 6, g(9) = 324 < 336 = 4·6·14, and
  g(10) = 444 > 360.
- **TRAP 11**: `find_best_seed` keeps the "lowest-two-qubit-error layout"
  (its docstring; check how the error is aggregated), so the routing factor
  is for that layout, not for the fewest gates.
- **TRAPS 4–6** keep the limit, the synthesis and the version attached to
  every asymptotic or g(w) statement (`resource_model.md` §5.1, §5.2, §8).
- **TRAPS 7–8** are §10's own comparisons, which mix a zero with a range.
- **TRAP 9** follows D1, D11 and the corrections log E of `hw_results.md`
  (estimate, not bound) and keeps Sect. 7's result in Sect. 7.
- **TRAP 10** is the comment inside `resources_table.tex`; the hardware
  P-n3-M1-17 has 112 two-qubit gates at r = 1, the table's (3, 4) row 212.
- **TRAPS 12–13** are the outline's formulas checked against
  `encoding.build_encoding` and `optimal_iterations`.
- **H2** settles the Methods TODO on N_{2q} and drops n₂, n₁, which read as
  the item count n.
- **H5** is gap G4 of `writing_scaffold.md`.
