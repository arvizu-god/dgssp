# Chosen framing for the revision (WP-R0, 2026-12-13)

The author chose **Framing A with the opening sentence of Framing C**, and
decision **D1 = A** (no "first" claim anywhere). This note holds the agreed
text for the packages that write it into the paper:

- WP-R1 uses the three positioning sentences (§3).
- WP-R6 uses the abstract (§1), C1–C3 (§2) and the Introduction note (§4).

Every number below is a placeholder for a macro. Numbers written as digits
(463, 14–16 %, 1–2 %, 340, 0.504, 0.329, 0.723) must become macros from
`numbers_auto.tex` or `numbers_manual.tex`; add a macro through
`make_numbers.py` where none exists. Later packages may change the values
(WP-R3 estimator table, WP-R3b repeated simulations, WP-R4 distribution
baseline, WP-R5 scorecard): use the values the paper then holds, not these.

## 1. Abstract (249 words by `wc -w`)

We ask three questions of one arithmetic Grover oracle on hardware: how much
signal survives, whether a noise model scaled from the device calibration
predicts later runs, and when zero-noise extrapolation (ZNE) gives an
informative number. The oracle marks Subset Sum solutions with signed items,
using a Draper (quantum Fourier transform) adder and a constant offset for
negative items. We simulated 463 instances and ran three jobs on IBM's Heron
processor ibm_fez, the third pre-registered. At the noiseless-optimal iteration
count, the device retained 14–16 % of the noiseless excess over random guessing
at n = 3 items and 1–2 % at n = 4. Our model multiplies every calibrated gate,
readout and reset error by a factor, [AlphaHatAll]; fitted to the first job, it
predicted the second to a root-mean-square deviation of [JobTwoRmsAllPlanCal]
but failed its pre-registered test on the third (deviation [QOneOosRms]). For
ZNE of the success probability, we report a fit only if every scale factor lies
above random guessing. This rule withholds fits whose value is set by the rate
cap or the bound, not by the data. It does not improve accuracy: on 340
simulated instances its mean absolute error is 0.504, against 0.329 for a raw
fit clipped between random guessing and 1, and 0.723 without extrapolation.
Independent per-string fits of the distribution collapsed onto one string when
no solution existed. Gate counts are closed forms for the circuit as built,
except a multi-controlled-X term measured on one synthesis. Code and data are
open.

## 2. Contributions C1–C3

- **C1.** The cost of the oracle: closed-form gate counts for the circuit as
  built, with g(w) measured on the Qiskit synthesis used and all
  [ResCircuitsChecked] built circuits in agreement. Signed items add no
  two-qubit gate at fixed b, and transpiled circuits carry
  [RoutingMin]–[RoutingMax] times the reference two-qubit count (WP-R2 renames
  this the compiled-to-reference ratio; use the new macro names).
- **C2.** Answers to the first two questions on ibm_fez. At r_opt, 14–16 %
  (n = 3) and 1–2 % (n = 4) of the noiseless excess over random guessing
  remained; the best observed count is given separately ([n3 best r],
  [n3 best-r kept] %). A calibration model scaled by α̂ = [AlphaHatAll]
  predicted job 2 (RMS [JobTwoRmsAllPlanCal]) and failed its pre-registered
  test on job 3 (RMS [QOneOosRms]).
- **C3.** An answer to the third question. Scalar ZNE of the success
  probability gives an informative number only when its value is not set by
  the rate cap or the bound, and the reporting gate withholds the other fits at
  a cost in bias relative to a clipped raw fit (MAE 0.504 vs 0.329 on 340
  simulated instances). Independent per-string fits of the distribution
  collapsed onto one string at M = 0.

## 3. Positioning sentences (D1 = A; keys are placeholders)

- **Sect. 2 (long).** Gilliam, Pistoia and Gonciulea ran Grover search for the
  subsets of the signed array [1, −1, 1] with a negative sum on a trapped-ion
  processor, with values encoded by controlled phase rotations and an inverse
  QFT, and without error mitigation [gilliam2020binomial]; their zero-sum
  example was simulated [gilliam2020canonical]. Grover adaptive search with the
  same encoding ran on an IBM device for a two-variable polynomial
  [gilliam2021gas]. The present paper treats the decision problem with a target
  and items of either sign, gives gate counts for the circuit as built,
  characterizes the circuit on an IBM Heron processor, and tests a
  calibration-scaled noise model in a pre-registered job.
- **Introduction (short).** Grover search over the subset sums of a small
  signed array has run on trapped-ion hardware [gilliam2020binomial]; we add
  gate counts, a characterization on a Heron processor and a pre-registered
  noise-model test for an oracle that compares the sum with a target.
- **Discussion (short).** Earlier hardware runs of Fourier-encoded subset-sum
  search reported output distributions [gilliam2020binomial, gilliam2021gas];
  this paper adds a pre-registered test of whether a calibration-scaled noise
  model transfers to a later job, and a record of when scalar ZNE gives an
  informative number.

The GAS clause depends on the author confirming Sect. 4.2 of the 2021 paper
(see `prior_work_gilliam.md` §4).

## 4. Introduction: the three questions

The Introduction already asks three questions. Its third question, "whether ZNE
helps an algorithm whose output is a distribution", becomes "when ZNE gives an
informative number", so that it matches the abstract and C3.
