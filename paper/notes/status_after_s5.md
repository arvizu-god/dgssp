# Status after writing session 5 (Sections 3 and 4), 2026-12-01

Section 3 (`paper/tex/sections/algorithm.tex`, 3.1–3.3) and Section 4
(`paper/tex/sections/resources.tex`, 4.1–4.4) are drafted in full. Decisions
H1–H9 of `paper/prompt_s5_ch34.md` are applied. Nothing is committed.

**Sessions 2–4 were still not committed when this session started** (HEAD
`5a32a0b`). As before there are two patches: one cumulative against HEAD
(sessions 2–5) and one with session 5 alone, against a tar snapshot of
`paper/tex`, `paper/scripts`, `paper/notes`, `paper/figures` and the prompts
taken before the first edit. No ref or branch was touched.

Clean build (`latexmk -C`, then `latexmk -pdf`, in `paper/tex`): 0 errors,
0 overfull boxes, 0 undefined references, 0 multiply defined labels; only
TODO-verify citations undefined (`boyer1998` new; `sabre`, `duchi2008`,
`qiskit-aer`, `qiskit` as before). Older warnings unchanged: family_table
float too tall by 44.7 pt, duplicate hyperref id `table.1`, two "No positions
in optional float specifier" in Sect. 7. `make_numbers.py --check` passes
(765 macros). `tests/test_paper_plotting.py` and `tests/test_resource_model.py`:
58 passed. No file went from i/lf to w/crlf.

## 0. The one finding to decide first: what the guard bit protects

The notes (`resource_model.md` §7b, the `encoding.py` docstring, the
`encoding_without_guard_bit` docstring) and the prompt (H1, TRAP 8: "no
wrap-around in the modular adder") say that without the guard bit an encoded
sum could alias a different reachable sum. The arithmetic says otherwise:
`b − 1 = ⌈log₂(a₊ − a₋ + 1)⌉` bits already give `2^(b−1) ≥ a₊ − a₋ + 1`, so
every encoded sum `Σ x_k a_k + ω ∈ [0, a₊ − a₋]` fits without wrapping, and the
Fourier-basis additions are exact modulo the register size anyway. What the
guard bit does protect is the **target comparison** for a target outside
`[a₋, a₊]`: `_oracle_gate` compares the `b` low bits of `encoded_target`, and
with the guard bit a target up to one range-length outside the interval
cannot wrap onto a reachable sum. Every target in this paper lies inside
`[a₋, a₊]` (`instance_family.md` §1.3: M = 0 targets are gaps strictly inside;
M > 0 targets are reachable sums). So for these instances the guard bit,
29–168 reference two-qubit gates per iteration, changes no outcome.

Sect. 3.2 states this in two sentences. No claim with a number changes, so I
did not stop (protocol (i) is about a note contradicting the prompt; here the
code arithmetic contradicts both).

**Decided 2026-12-01 (Arturo): keep both sentences**, including "Every target
in this paper lies in [a₋, a₊] … Sect. 4.3 gives its cost". The TODO in
algorithm.tex is replaced by a comment recording the decision. Still open: the
notes and docstrings that say "alias" (`resource_model.md` §7b, the
`encoding.py` module docstring and `build_encoding` comment, the
`encoding_without_guard_bit` docstring) should be corrected; I did not edit
them (no code change beyond the figure label was in scope).

## 1. What Sections 3 and 4 now claim

**3.1 Registers and one Grover iteration.** Index register (n qubits) and sum
register (b qubits), no ancilla, n + b qubits. Hadamards, r iterations,
measure the index register. Four blocks: add (Draper adder: QFT without the
final swaps, controlled phases θ_j = 2π a_k/2^{j+1} from x_k onto s_j, the
offset by uncontrolled phases, inverse QFT), the target comparison O_t̃, the
inverse addition, the diffuser D. Four QFT blocks; the middle pair does not
cancel because the comparison is diagonal in the computational basis, not the
Fourier basis (TRAP 14); marking |0…0⟩ moves X gates and keeps four blocks.
Fig. 1 placed at \textwidth, label `fig:circuit`, not regenerated (H6).

**3.2 Signed encoding and the guard bit.** a₋, a₊ (not S₋, S₊: D11); offset
ω = −a₋, encoded sum in [0, a₊ − a₋]; t̃ = T + ω. Eq. (b):
b = ⌈log₂(a₊ − a₋ + 1)⌉ + 1, from `build_encoding` (TRAP 12); a₊ − a₋ = Σ|a_k|,
so a sign flip changes neither the range nor b. Guard bit: §0 above.

**3.3 Iteration count.** sin²((2r+1)θ) (TODO-verify-boyer1998); Eq. (ropt)
with max(1, ·) and r_opt = 1 for M ≥ 2ⁿ (TRAP 13); M from the classical count,
characterization not a solver (H8); M = 0 points to Methods.

**4.1 Gate counts per iteration.** Every closed form agrees with all 144
circuits (Table 2, `tab:resources`, \input unchanged, H7); grid 2 ≤ n ≤ 8,
3 ≤ b ≤ 8, 36 cells, odd items and powers of two, positive and one item
negated. n₊, ω, z defined; n₊ = n for every instance of the paper. QFT
2b(b−1), adder n₊b per block, offset 2b phases, two MCZs. 2π multiples counted
(TRAP 6, one sentence; the sparse-minus-dense range left out). Reference:
Qiskit 2.5.2, ancilla-free, optimization level 0, {cx, u}; g(w) with g(1) = 0,
g(2) = 1, g(3…7) = 6, 14, 36, 84, 140, Eq. (gw) for w ≥ 8, checked to 15
controls; "measured on this synthesis, not derived" (TRAP 5, H3). Eq.
(n2q-ref): N_2q^ref(n, b, r) = r[4b(b−1) + 4n₊b + g(b) + g(n)].

**4.2 Asymptotic scaling.** Θ(n²) per iteration and Θ(2^{n/2} n²/√M) for the
circuit, under both conditions stated in the claim (TRAP 4). On the grid the
controlled phases exceed the diffuser's g(n) in all 36 cells (480 vs 220 at
n = b = 8; closest n = 8, b = 5: 240 vs 220, checked from Eq. gw); the
diffuser overtakes them from n = 10, 11, 13 at b = 6, 8, 10 (TRAP 3).

**4.3 Routing and measured overheads.** 432 transpilations on fake_fez,
fake_marrakesh, fake_torino (qiskit-ibm-runtime 0.49.0), level 3, SABRE seeds
0–31, layout with the lowest summed calibrated two-qubit error, ties by fewer
gates (TRAP 11; `find_best_seed` sums the calibrated error over every
two-qubit gate application); "not executed, no noise". Two ratios, neither
multiplied (TRAP 1): transpiled/reference 1.25–2.08, median 1.64, which
contains the borrowing saving; default synthesis/reference 0.63–1.00, median
0.78, so the reference is an upper bound over the grid and the hardware does
not pay g(n) in full (TRAP 4's 4.3 half). Signed: no two-qubit gate in the
closed form, 2b phases (6–16), b unchanged; transpiled −15 to 0, median 0,
216 pairs (TRAP 7; no "free"). Guard bit: one qubit, 12–44 CP, 29–168
reference 2Q per iteration (TRAP 8; no ratio). Fig. 4 (`fig:resources`):
the band is described "for comparison with Sect. 7.2" only; no hardware result
is reported in Sect. 4 (rule 6).

**4.4 Survival estimate.** Eq. (ssurv) with N_2q, N_1q (H2); virtual Z
excluded from count and median; "an estimate, not a bound", optimistic
(idling, crosstalk, leakage, readout ignored), every gate error fatal
(TRAP 9). One example: n = b = 8, fake_marrakesh, 1382 2Q, ε₂ = 3.29 × 10⁻³,
S_surv = 5.2 × 10⁻³. Uses: Methods (tenth instance, planner), compared with
job 1 in Sect. 7.2. The outcome is not reported here.

All six items "left for Sections 3 and 4" are answered: Methods' "b (Sect. 3)"
reads right (Eq. b); \Ssurv pointers now go to Eq. ssurv (Methods 5.1, 5.3;
Sect. 6.1); the Methods N_{2q} TODO is closed (D12); Sect. 8.1's recheck TODO
is closed (§3 below); G4 legend redrawn (§2); the C1 sentence is rewritten
(§9).

## 2. Fig. 4 redraw (H5)

`resource_scaling.py`: legend "ZNE limit on ibm_fez (71–194 2Q)" → "odd-grid
ZNE limit, job 1 (71–194 2Q)". Two further label fixes in the same redraw:
the en dash is now mathtext `\endash` (the house font cmr10 has no en-dash
glyph; the first redraw showed a box), and the colorbar reads
log₁₀ S_surv, not log₁₀ S (D11). Redrawn with `--figure-only` into the
scratchpad first: `resources_table.tex` came out **byte-identical**; the
closed-form check printed 144/144 on every row. The redrawn figure uses the
Computer Modern house style of the current `plotting.py` (the old PDF
predates it); every plotted number is the stored data.

Cells outlined in panel (c) (one iteration at most 194 2Q, fake_fez, odd
all-positive items): (n, b) = (2, 3), (2, 4), (3, 3). The same three cells
pass on fake_marrakesh and fake_torino (counted from `resources.json`).

## 3. Earlier paragraphs changed (and why)

- `methods.tex` 5.1 and 5.3: "the survival estimate of Sect. 4" → "of
  Eq. (ssurv)" (H9). The `% TODO(Arturo): N_{2q}` line replaced by a plain
  comment: the symbol matches D12; j is also the local sum-qubit index of
  Sect. 3 and Fig. 1.
- `simulation.tex` 6.1: pointer to Eq. (ssurv); wording already matched
  (median one- and two-qubit errors of fake_marrakesh, physical gate counts of
  each transpiled circuit).
- `discussion.tex` 8.1 (H9): TODO removed. Takeover from n = 10 at b = 6: holds.
  Guard bit: "adds 29–168 reference two-qubit gates per iteration" (Sect. 4
  counts it in the reference, not transpiled). Routing sentence: "the
  transpiled circuits have 1.25–2.08 times the two-qubit gates of the
  ancilla-free reference, median 1.64", because Sect. 4.3 shows the ratio also
  contains the borrowing saving, so "routing multiplies … by" overstated it.
  Pointers now go to 4.2 and 4.3.
- `style.md`: D12 (N_2q, N_1q, N_2q^ref, g(w); f(k) not in the paper), D13
  (a₋, a₊, t̃); notation rows updated.
- `resources.tex` header: n₂, n₁ → N_{2q}, N_{1q}; one comment line on the
  effective exponents (H4).

## 4. New macros

`numbers_auto.tex` (make_numbers.py, 11 new, 765 in all; new section
"Resource model"; `walk` gained a `("find", {dotted keys})` step to select one
record of `resources.json` by nested keys):
`\ResOptLevel` (3), `\ResSeedMin` (0), `\ResSeedMax` (31) from
`resources_fits.json`; `\GwThree`–`\GwEight` (6, 14, 36, 84, 140, 220) from
`resources_fits.json:mcx_noaux_cx_cost` (g(w) = cost with w − 1 controls);
`\ResMarrakeshTwoQNEightBEight` (1382) and `\ResMarrakeshSurvNEightBEight`
(5.2 × 10⁻³) from `resources.json`.

`numbers_manual.tex` (resource block): `\ArithNEightBEight` (480;
`resource_model.md` §8 item 1), `\GwCheckedControls` (15; §5.2).

Note: `resource_model.md` §10 prints S(r = 1) = 0.0053 at n = b = 8; the
stored value is 0.005248, which rounds to 0.0052. The macro follows the data;
the note should be corrected. Also: `resources.json` provenance says
2026-09-14, the prompt says "the resource sweep of 2026-09-06"; nothing in the
prose carries a date.

## 5. Open TODO(Arturo) items

New:
- algorithm.tex 3.1: C7 (k is the item index).
- algorithm.tex, Fig. 1 symbol: panel (a) labels the registers "items" and
  "sum" (text: index register, sum register); panel (c) is titled "Oracle"
  (text: target comparison); panel (b) writes θ_j with a_k (the code uses
  a_k mod 2^b, the same rotation). The caption names the labels; the figure
  is kept (H6).
- resources.tex 4.1: C6 (z: zero bits here, z-score in Sects. 5, 7).
- resources.tex 4.1: TRAP 6, the sparse-minus-dense range (−272 to +90,
  median −40, recounted this session from `resources.json`: 108 pairs, same
  values) left out; add it if a referee asks.
- resources.tex 4.3: C8 (Table 2 writes ΔCP, Δ2Q; the prose avoids Δ).

Judgment calls without a TODO: "optimization level 0" of the reference is
written as a digit, like Methods' "level 3" (a setting, not a result; comment
in the source); the hardware band appears in Sect. 4 only as "for comparison
with Sect. 7.2" and in the caption; Sect. 3.3 states sin²((2r+1)θ), which the
outline did not ask for, because Sects. 5–7 use the ideal curve.

Settled: Methods N_{2q} (D12); Sect. 8.1 recheck; the guard bit (§0, both
sentences kept). Carried over unchanged:
everything in `status_after_s4.md` §4 except those two.

## 6. Unverified citations

- New: `TODO-verify-boyer1998` (Boyer, Brassard, Høyer, Tapp, the success
  probability sin²((2r+1)θ) with M solutions; 3.3).
- Reused: `TODO-verify-sabre` (4.3).
- Pool keys used: `Draper2000` (the Draper adder, no carry qubit),
  `Grover1997` (the diffuser). No refs.bib key is used in Sects. 3–4.
  `Coppersmith2002` and `Barenco1995` are not cited (no sentence needed them).

## 7. Claims that still need evidence

- 3.2, the guard-bit sentences (§0): derived from `build_encoding` and
  `_oracle_gate`, not from a note or a test.
- 4.3, "borrows index qubits during the target comparison and sum qubits
  during the diffuser": `resource_model.md` §5.1's reading of
  HighLevelSynthesis; the data show the ratio, not which qubits were borrowed.
- 4.1, "the transpiled counts … are what remains after optimization": true by
  construction; how many identity rotations the transpiler removes is not
  quoted (TRAP 6).
- 4.4, "virtual Z rotations are error-free frame changes": the note's and
  `physical_gate_counts`' convention.

## 8. Word count (prose only; macros and inline math one word, displayed equation one word)

This session's counter gives 1 096 for Sect. 8 (status_after_s4: 1 099), so
it is within a few words of the earlier one.

| Part | Words | Budget (H1) |
|---|---|---|
| 3.1 Registers and one Grover iteration | 387 | ~300 |
| 3.2 Signed encoding and the guard bit | 227 | ~250 |
| 3.3 Iteration count | 65 | ~150 |
| **Sect. 3** | **679** | **~700** |
| 4.1 Gate counts per iteration | 331 | ~300 |
| 4.2 Asymptotic scaling | 115 | ~150 |
| 4.3 Routing and measured overheads | 306 | ~250 |
| 4.4 Survival estimate | 129 | ~200 |
| **Sect. 4** | **881** | **~900** |
| **Both** | **1 560** | **~1 600** |

Both sections are within budget; 3.1 is over its share and 3.3 under. Cuts
for 3.1 if you want it at ~300, none changing a claim: (A) the sentence
"Because each item is a classical number … no carry qubit" (≈ 25; the
Introduction will say it); (B) the "Marking |0…0⟩ …" sentence (≈ 20; TRAP 14
asked for it, so only if you drop that point); (C) the first sentence's
definition of a solution (≈ 15) if Sect. 2 defines SSP.

## 9. Fig. hw-dtv placement

Still after the Section 8 heading: Sect. 8 starts on page 24, Fig. hw-dtv
(Fig. 7) is on page 25 (30 pages in all). It moved two pages later with the
Sect. 3–4 text but kept its position relative to the heading. Not fixed
(decision of 2026-12-01: revisit once Sect. 9 has text).

## 10. Contribution C1 for Sect. 9, the abstract and the Introduction

Rewritten against Sect. 4 as drafted; every number exists as a macro.

1. **Resource model of the Draper-oracle Grover circuit for signed Subset
   Sum** (C1). Exact gate counts per iteration, checked on 144 circuits. On
   three heavy-hex fake backends the transpiled circuits have 1.25–2.08
   (median 1.64) times the two-qubit gates of the ancilla-free reference, a
   factor that already contains Qiskit's ancilla borrowing (default synthesis
   at median 0.78 of the reference). Negative items cost no two-qubit gate in
   the closed form (2b phase gates per iteration; transpiled change −15 to 0,
   median 0). The guard bit costs 29–168 reference two-qubit gates per
   iteration and is not needed for any target inside the reachable interval,
   which holds every target of this paper (§0). The controlled phases of the QFT blocks and the Draper
   adder outweigh the ancilla-free diffuser in every cell of the grid
   (n ≤ 8); the diffuser overtakes them from n = 10 at b = 6.

Changed against status_after_s4 §8 item 1: "heavy-hex routing ×1.25–2.08"
→ "transpiled/reference", since that ratio includes borrowing; "signed items
at zero two-qubit cost" → "no two-qubit gate in the closed form" with the
transpiled range (TRAP 7); "up to n = 9" → "in every cell of the grid
(n ≤ 8)", the measured statement; the guard bit is "reference" 2Q.

## 11. Files

algorithm.tex, resources.tex (new prose); methods.tex, simulation.tex,
discussion.tex (§3); numbers_auto.tex (regenerated), numbers_manual.tex,
make_numbers.py; resource_scaling.py and figures/fig_resources.pdf (+ .png);
style.md (D12, D13); main.pdf; this note; `paper/prompt_s6_ch2.md`.

Patches (figures as binary, `git diff --binary --no-textconv`, new files via
`--no-index`), both checked by applying to a `git archive` export with
`core.autocrlf=false` and comparing every file byte for byte:

- `Claude outputs/paper_s5_ch34_cumulative.patch`: against HEAD `5a32a0b`,
  sessions 2–5, including the untracked notes and prompts.
- `Claude outputs/paper_s5_ch34_only.patch`: session 5 alone, against the
  start-of-session snapshot.

The compiled PDF is `paper/tex/main.pdf`, copied to
`Claude outputs/main_s5_ch34.pdf`.
