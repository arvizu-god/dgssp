# Status after writing session 6 (Section 2 and Table 1), 2026-12-03

Section 2 (`paper/tex/sections/background.tex`, 2.1–2.4) and Table 1
(`tab:positioning`, hand-written, in 2.1) are drafted. Decisions J1–J7 of
`paper/prompt_s6_ch2.md` are applied. Nothing is committed.

**State of the tree at the start.** HEAD `afceef7`; sessions 2–5 are
committed. The prompt asked for `paper/notes/thesis_soa_review.md` and the
updated `paper/prompt_s6_ch2.md` to be committed first; they were not (the
first untracked, the second modified). The cumulative patch therefore
includes both, so it applies to a clean HEAD. Two other untracked files,
`paper/prompt_s6_ch2_codex.md` and
`paper/referee_report_QIP_draper_grover_subset_sum_2026-12-03.md`, were not
read, used or touched, and are not in the patch.

Clean build (`latexmk -C`, then `latexmk -pdf`, in `paper/tex`): 0 errors,
0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
TODO-verify citations undefined (new: `abughanem2025`, `bravomontes2024`,
`gilliam`, `lancellotti2026`, `layer-fidelity`; as before: `boyer1998`,
`sabre`, `duchi2008`, `qiskit-aer`, `qiskit`). Older warnings unchanged:
family_table float too tall by 44.7 pt, duplicate hyperref id `table.1` (§9),
two "No positions in optional float specifier" in Sect. 7.
`make_numbers.py --check` passes (765 macros in `numbers_auto.tex`,
unchanged). `tests/test_paper_plotting.py`: 10 passed. No file went from
i/lf to w/crlf.

## 1. What Section 2 now claims and cites

(As first drafted. §12 lists the changes made the same day after the
referee report; where they differ, §12 holds.)

Sect. 2 describes earlier work; it reports no result of ours beyond pointers
to Sects. 3–8. Every claim about another paper is at the level the notes give
(`thesis_soa_review.md` levels: bib abstract, bib title, "thesis says").

**2.1 Grover oracles for Subset Sum** (`sec:bg-oracles`). Grover's O(√N)
queries (Grover1997, once; TRAP 6); the oracle computes Σ x_k a_k in
superposition, compares, uncomputes (outline Part 2 §1). Benoit, Schwartz and
Cytron: ripple-carry adder, positive items, gate counts, "report no hardware
data" (TRAP 1). Ripple-carry adders pass a carry bit by bit (Cuccaro2004); the
Draper adder of Sect. 3.1 needs no carry qubit (not redefined: J3).
Beauregard: a classical number added in the Fourier basis by phase rotations;
our item additions have this form, each controlled by one index qubit (J3(b),
"thesis says" level, TODO). Ruiz-Perez and Garcia-Escartin: QFT arithmetic in
general; Şahin: QFT arithmetic on signed integers, without saying how signs
are represented; Sect. 3.2 uses a constant offset (J3(c)). Second paragraph:
Zheng et al. 2021, amplitude amplification + QPE on n + t + 1 qubits (bib
abstract); Lancellotti et al., quantum walk search, fault-tolerant resource
counts; Bernstein et al., exponent below 0.25 (the only exponent; TRAP 7);
both "target fault-tolerant machines"; Gilliam et al., QFT arithmetic in Grover
adaptive search; Zheng et al. 2024, Ising model with variational optimization
(bib title). Table 1 is introduced at the end of the paragraph.

**Table 1** (`tab:positioning`). Columns: work, oracle, signed items,
hardware data, largest instance on hardware, mitigation. Rows:

| Work | Oracle | Signed | Hardware | Largest | Mitigation | Source |
|---|---|---|---|---|---|---|
| Benoit et al. | ripple-carry adder | no | none reported | — | — | outline §1.4 |
| Zheng et al. 2021 | AA with phase estimation | n.r. | two IBM devices | n.r. | n.r. | bib abstract (J2) |
| Tenev et al. | phase oracles | — | three IBM Heron generations | 6 qubits | n.r. | outline §1.4 |
| AbuGhanem | n.r. | — | IBM Eagle | 3 qubits | n.r. | outline §1.4 |
| This work | Draper adder (Sects. 3, 4) | yes (3.2) | ibm_fez (7) | n = 4 (7) | scalar ZNE behind a reporting gate (5.4, 5.5, 7.3) | — |

"n.r." is defined in the caption as "not reported in the source cited for the
row (for Zheng et al., its abstract)"; "—" as "does not apply" (no hardware
data, or no Subset Sum instance). For Tenev et al. and AbuGhanem the n.r.
cells (mitigation; AbuGhanem's oracle) mean "not in our notes"; a TODO asks
you to check them. Left out of the table (J2): Gilliam et al. and Lancellotti
et al. (the notes give the oracle column only); Liu and Cai, Miranskyy et al.
(no oracle; in 2.3); Chang2009, Anikeeva2021 (title only; TRAP 9); Sankar et
al. (TRAP 4). Typesetting: ragged-right cells through a local `\RR`
(`\raggedright`) and `\tabularnewline`, because the `array` package is not
loaded; widths 2.0/2.5/1.3/2.0/1.6/2.2 cm, `\tabcolsep` 4 pt, no overfull box.

**2.2 Grover search on hardware** (`sec:bg-hardware`). Three earlier works
with runs on IBM hardware, each described by what it used (TRAP 5: no "only
with simple phase oracles"): Tenev et al., phase oracles on 3–6 qubits on
three Heron generations, success peaked at fewer iterations than r_opt, at 6
qubits at the level of random guessing (TRAP 2: stated as theirs);
AbuGhanem, 3 qubits of an Eagle processor, 45 % on hardware against 77 % in
a noisy simulation; Zheng et al., their algorithm on ibmq_santiago and
ibmq_bogota, compared with brute force (bib abstract only, J7). Pointer to
Sect. 7 and to Sect. 8.4 for the comparison (J6).

**2.3 Zero-noise extrapolation and sampling** (`sec:bg-zne`). ZNE proposed by
Temme, Bravyi and Gambetta and by Li and Benjamin; Kandala et al. mitigated
energy expectation values on a superconducting processor (J4); digital ZNE by
gate folding (GiurgicaTiron2020, the pool key, as in Methods; the refs.bib
duplicate `giurgicatiron2020folding` is not used), implemented in Mitiq
(LaRose2022), recommended practice in `zne2023bestpractices` (title level,
TODO); Richardson (Temme2017) and exponential (Cai2023) models, as Methods
cites them; Miranskyy et al. bound the model physically (same claim as 8.4);
Schultz et al. studied time-correlated noise and ZNE (title level, TODO).
Second paragraph: these uses extrapolate expectation values, Grover search
samples; Liu and Cai write p(z) = Tr(Π_z ρ) so a method with coefficients
fixed before the experiment mitigates every probability at once, in
simulation (TRAP 3); our scalar estimator (5.4, behind the gate 5.5) and
pointwise estimator (5.6) named, results left to Sects. 6–8.

**2.4 Noise models of a device** (`sec:bg-models`). Bravo-Montes et al.
select and adjust noise models through emulators (title); Díaz Agreda et al.
ran the quantum Volunteer's Dilemma on NISQ hardware and compared it with a
digital twin; IBM's layer-fidelity benchmark (two-qubit gates in parallel
layers along a chain, EPLG), compared with α in Sect. 8.2. Closing sentence
(J5, J7): "To our knowledge, no earlier work, in Table 1 or above, reports
hardware data for Grover search on Subset Sum with a Draper-adder oracle
together with a test of one error factor on later jobs; Sect. 7 gives both,
including a pre-registered test that did not hold." With the TODO to read
Zheng2021 and Chang2009.

"To our knowledge" appears once in Sect. 2 and once in 8.4, for the same
claim. AbuGhanem's 77 %/45 % in 2.2 gives 2.4 its motivation without a
sentence of ours on calibration optimism (that comparison stays in 8.2/8.4).

## 2. Earlier paragraphs changed (and why)

- `algorithm.tex` 3.1, line 17 (J3(b)): `\cite{beauregard2003}` after "a set
  of rotations controlled by one index qubit". The sentence says what
  Beauregard's adder does for a classical number; no word changed. The
  claim is at "thesis says" level; the TODO sits in background.tex.
- `discussion.tex` 8.4 (J7): "with an arithmetic oracle" → "with a
  Draper-adder oracle"; the error-factor part kept; `% TODO(Arturo): read
  Zheng2021 (and Chang2009) in full; confirm the narrowed claim.` added.
- **J6 recheck of 8.4.** The four works 8.4 names are introduced in Sect. 2
  first, with the same claim: Tenev et al. (2.2: peak below r_opt, phase
  oracles, Heron), Benoit et al. (2.1: adder-based oracle, gate counts, no
  hardware data), Liu and Cai (2.3: bitstring projectors, simulation),
  Miranskyy et al. (2.3: physically bounded model). No Sect. 2 sentence makes
  8.4's comparisons (our gate count at the best r, our nonlinear per-string
  fit on hardware, the gate's report/decline decision); the J5 closing
  sentence is the one deliberate overlap. 8.4's own descriptions are short
  and carry its comparisons, so they were left as they are.

## 3. New macros

`numbers_manual.tex`, new block "Related work, Sect. 2 and Table 1", each
from a note that quotes another paper:
`\TenevQubitsMin` (3), `\TenevQubitsMax` (6) (outline §1.4, Tenev et al.);
`\AbuGhanemQubits` (3), `\AbuGhanemSimPct` (77), `\AbuGhanemHwPct` (45)
(outline §1.4, AbuGhanem); `\BernsteinExponentBound` (0.25)
(thesis_soa_review.md §3, bib abstract). `numbers_auto.tex` unchanged.

Not a macro: "n = 4" in our row of Table 1, an instance parameter written as
a literal, as Sects. 7 and 8.5 write it.

## 4. Open TODO(Arturo) items

New in background.tex:
- beauregard2003: check against the paper (thesis-says level) and the
  paper's own name for the gate.
- Zheng2021 and Chang2009: read in full (whether the phase-held sum counts
  as an arithmetic oracle; whether Chang2009 reports an NMR experiment);
  confirm the narrowed claim. Twice in background.tex, once in 8.4.
- Table 1: every n.r. cell of Tenev et al. and AbuGhanem (mitigation;
  AbuGhanem's oracle) is "not in our notes"; confirm.
- AbuGhanem: check that 77 % and 45 % are success probabilities of the same
  circuit.
- zne2023bestpractices: authors and title not in the notes; say what it
  recommends if a sentence needs it.
- Schultz2022: check against the paper (title level).

Judgment calls without a TODO: Jiang2023 left out (its title does not say
Subset Sum); Pascuzzi2022 left out (at title level it says nothing about the
fold grid; the J4 sentence was optional); Gidney2018 and Paler2022 not used
(no sentence needed them); Kandala2019 "energy expectation values" follows
J4; papers' constructions in the present tense, their experiments in the
past.

Carried over unchanged: everything in `status_after_s5.md` §5.

## 5. Unverified citations

TODO-verify keys (no bib entry; one line each with the claim it carries):
- `TODO-verify-abughanem2025` (Sci Rep 15, 1281 (2025)): Grover search on 3
  qubits of an IBM Eagle processor, 45 % on hardware vs 77 % in a noisy
  simulation (2.2; Table 1 row).
- `TODO-verify-bravomontes2024` (EPJ Quantum Technol. 11, 71 (2024)): select
  and adjust noise models through emulators (2.4).
- `TODO-verify-gilliam`: QFT-based arithmetic inside Grover adaptive search
  for constrained binary optimization (2.1).
- `TODO-verify-lancellotti2026` (IEEE Trans. Comput. 75(1), 2026): Subset Sum
  by quantum walk search, fault-tolerant resource counts (2.1).
- `TODO-verify-layer-fidelity` (IBM layer fidelity / EPLG): two-qubit gates
  in parallel layers along a chain, error per layered gate (2.4).

refs.bib keys (all UNVERIFIED), one claim each:
- `benoit2024oracle`: ripple-carry oracle, positive items, gate counts, no
  hardware data reported (2.1, Table 1; also 8.4).
- `tenev2026grover`: phase oracles, 3–6 qubits, three Heron generations,
  peak below r_opt, 6 qubits at random (2.2, Table 1; also 8.4).
- `liu2025sampling`: p(z) = Tr(Π_z ρ), fixed-coefficient methods, simulation
  (2.3; also 8.4).
- `miranskyy2026bounded`: physically bounded extrapolation model (2.3; also
  8.4).
- `diazagreda2026volunteer`: Volunteer's Dilemma on NISQ hardware, compared
  with a digital twin (2.4).
- `zne2023bestpractices`: recommended practice for digital ZNE (2.3, title
  level).
- `giurgicatiron2020folding`: not used; duplicate of the pool key
  `GiurgicaTiron2020`.

Pool keys (soa-draper-thesis.bib), at the level of thesis_soa_review.md:
Grover1997 (O(√N) queries), Cuccaro2004 (ripple-carry, title), beauregard2003
(thesis says), RuizPerez2017 (title), Sahin2020 (title), Zheng2021 (bib
abstract), Bernstein2013 (bib abstract), Zheng2024 (title), Temme2017, Li2017,
Kandala2019, GiurgicaTiron2020, LaRose2022, Cai2023 (as Methods uses them),
Schultz2022 (title).

## 6. Claims that still need evidence

- 2.1 Beauregard (thesis says) and the matching citation in 3.1.
- 2.1 Zheng2021 "n + t + 1 qubits, t of which store eigenvalues": bib
  abstract, as the note words it.
- 2.2 Tenev et al. "at 6 qubits at the level of random guessing": outline
  §1.4's "6 qubits at random".
- 2.2 AbuGhanem 45 % vs 77 %: what the two numbers measure.
- 2.3 Kandala2019 "energy expectation values": J4, not a note.
- 2.4 closing sentence: depends on Zheng2021 and Chang2009 in full.
- Table 1 n.r. cells for Tenev et al. and AbuGhanem.

## 7. Word count (prose only; macros and inline math one word; citations and the table not counted)

| Part | Words | Budget (J1) |
|---|---|---|
| 2.1 Grover oracles for Subset Sum | 279 | ~200 |
| 2.2 Grover search on hardware | 132 | ~150 |
| 2.3 Zero-noise extrapolation and sampling | 179 | ~200 |
| 2.4 Noise models of a device | 125 | ~150 |
| **Sect. 2** | **715** | **~700** |

Within budget overall; 2.1 is over its share. Cuts for 2.1, none changing
Table 1: (A) the Gilliam / Zheng 2024 sentence (≈ 30 words); (B) the
Lancellotti / Bernstein sentence (≈ 40); (C) "Other quantum approaches differ
in the algorithm or in the machine they target." (≈ 12) if (A) and (B) go.

## 8. Fig. hw-dtv placement

Sect. 8 starts on page 25; Fig. hw-dtv (Fig. 7) is on page 27 (32 pages in
all). It is now two pages past the Section 8 heading (one page in session 5):
Sect. 2 added two pages before it. Not fixed (decision of 2026-12-01:
revisit once Sect. 9 has text).

## 9. Duplicate hyperref id `table.1`

Table 1 does not fix it. The warning comes from the appendix
(`appendix.tex` → `family_table.tex`): the appendix restarts the table
counter, so Table A1 gets the anchor `table.1`, which now collides with
Table 1 (before this session it collided with the resources table, then
Table 1). A fix for session 8: give the appendix tables their own anchor
names (e.g. `\renewcommand{\theHtable}{A\arabic{table}}` inside
`appendices`), not applied here.

## 10. Related-work sentence for the Introduction

Built from Sect. 2 as drafted; every number a macro; each claim at the level
of Sect. 2:

"Grover oracles for Subset Sum have been built from a ripple-carry adder and
counted gate by gate, with runs on IBM hardware mentioned but not
reported~\cite{benoit2024oracle}; Grover oracles for the knapsack problem
have been built from Draper (QFT) arithmetic and tested in
simulation~\cite{TODO-verify-hamitouche}; a Subset
Sum algorithm that combines amplitude amplification with phase estimation has
run on two IBM devices~\cite{Zheng2021}; and on IBM Heron processors Grover
search with phase oracles reaches its highest success probability at fewer
iterations than $r_{\mathrm{opt}}$~\cite{tenev2026grover}."

Followed by the narrowed novelty sentence (J7), the one "to our knowledge"
of the Introduction:

"To our knowledge, Sect.~\ref{sec:hardware} gives the first hardware data for
Grover search on Subset Sum with a Draper-adder oracle, with one error factor
tested on later jobs, including a pre-registered test that did not hold."

## 11. Files

background.tex (new prose, Table 1); algorithm.tex, discussion.tex (§2);
numbers_manual.tex (§3); main.pdf; this note; `paper/prompt_s7_ch19.md`.

Patch (`git diff --binary --no-textconv` against HEAD `afceef7`, new files
via `--no-index`), checked by applying to a `git archive` export with
`core.autocrlf=false` and comparing every file byte for byte:
`Claude outputs/paper_s6_ch2_cumulative.patch`. It contains this session's
files plus the two session-6 inputs you had not committed
(`paper/notes/thesis_soa_review.md`, `paper/prompt_s6_ch2.md`). The compiled
PDF is `paper/tex/main.pdf`, copied to `Claude outputs/main_s6_ch2.pdf`.

## 12. Changes after the referee report (same day)

Arturo asked for Sect. 2 to be updated with the leads in
`paper/referee_report_QIP_draper_grover_subset_sum_2026-12-03.md` (it
reviewed an earlier PDF in which Sect. 2 was empty; its §10 lists sources).
Its claims are used at "referee says" level, each with a TODO. No web search,
no .bib edit.

- **Benoit et al.** (2.1, Table 1, 8.4): "report no hardware data" became
  "mention runs on IBM hardware without reporting their results". Matches
  outline §1.4 ("disappointing" IBM results mentioned, none reported) and
  the report's R1 (their introduction and conclusion mention noisy IBM
  hardware). Table cell: "IBM runs mentioned, results not reported".
- **Tenev et al.** (2.2, Table 1): "with and without dynamical decoupling",
  from the full title in R3 ("... without and with topological dynamical
  decoupling"). Mitigation cell: "dynamical decoupling, with and without"
  (was n.r.). The refs.bib title is cut short; complete it.
- **Hamitouche et al.** (new, 2.1 and Table 1): Grover oracles for the
  knapsack problem from Draper (QFT) arithmetic, tested in simulation (R5).
  Key `TODO-verify-hamitouche` (no bib entry; proceedings date unclear).
  "Subset Sum is a special case of knapsack": horowitz1974 bib abstract.
  Row: Draper (QFT) arithmetic | n.r. | none (simulation) | --- | ---. The
  novelty sentence still holds: it is about hardware data.
- **Leads not cited**, in a TODO next to the Zheng2021 one: arXiv:2310.06623
  (0-1 knapsack, QFT arithmetic + amplitude amplification, hardware unknown)
  and the purported arXiv:2610.33139 (Grover oracle on hardware; existence
  not confirmed). Read both before the novelty sentence is final.
- **zne2023bestpractices**: the TODO now names the authors from R7
  (Majumdar, Rivero, Metz, Hasan, Wang); the refs.bib entry needs them.
- **Not done** (decisions for you): Liu and Cai and Miranskyy et al. stay out
  of Table 1 (J2), so the report's "distribution estimator" and "model
  validation" columns are not added; 8.4 is not shortened or moved into
  Sect. 2 (the report asks for that). R6 (Boyer et al. 1998) and R8 (Aer
  NoiseModel docs) can replace `TODO-verify-boyer1998` and
  `TODO-verify-qiskit-aer` once you add bib entries (Methods, not Sect. 2).
- **§10** Introduction sentence updated to match (Benoit, Hamitouche).
  `prompt_s7_ch19.md` now tells session 7 to read this section.

Build after these changes: clean (`latexmk -C`, `-pdf`), 0 errors, 0
overfull boxes, 0 undefined references; undefined citations are the
TODO-verify keys only (new: `hamitouche`). 33 pages; Sect. 8 starts on
page 26, Fig. hw-dtv on page 27 (now one page past the heading).
`make_numbers.py --check` passes (765). Word count of Sect. 2: 2.1 311,
2.2 137, 2.3 179, 2.4 125, total 752 (≈ 50 over; 2.1 cuts A–C of §7 still
apply, ≈ 80 words).
