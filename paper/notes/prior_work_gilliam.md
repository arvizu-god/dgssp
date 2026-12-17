# Prior work: the Gilliam et al. papers

Full-text facts for Table 1 and Sect. 2. The three 2020 papers were read in full
from their arXiv PDFs (author's local copies, not in the repository). The 2021
paper was checked from a summary of its arXiv PDF only: confirm its Sect. 4.2
before quoting device, shots or mitigation.

Suggested bib keys are in brackets.

## 1. arXiv:2005.06468v2 [gilliam2020generalized]

Gilliam, Pistoia, Gonciulea, "Optimizing quantum search using a generalized
version of Grover's algorithm", arXiv:2005.06468 (v2, 26 May 2020).

- **Contribution.** A generalized Grover iterate G = B† M_B B O; replacing H by
  RX(π/2) removes the X gates around the mirror (Sect. III).
- **Hardware (Sect. IV C, App. B).** Set search only, with figures:
  n = 2, target 2, on IBM `ibmq_burlington`, three runs of 8192 shots
  aggregated (Figs. 8–9); n = 3 and n = 4, target 5, on IBM `ibmq_ourense`,
  8192 shots (Figs. 10–13). For array search the text says only that they
  "receive similar results"; no figure or number is given.
- **Mitigation.** None stated.
- **Problem.** Set search and array search over f(j) = j − 4. Not Subset Sum.
- **Use in our paper.** Optional, Sect. 2 text at most. Not a Table 1 row.

## 2. arXiv:2006.10656v1 [gilliam2020canonical]

Gilliam, Pistoia, Gonciulea, "Canonical construction of quantum oracles",
arXiv:2006.10656 (v1, 18 Jun 2020).

- **Contribution.** An oracle O = B† O_B B, where B maps the selected states to
  one value of a function (Quantum Dictionary) and O_B matches that value in
  the value register (Sect. III).
- **Subset Sum.** Zero-sum subset example for the array [2, 1, −5, 2] (Eq. 3,
  Sect. V A). The state in Fig. 5 was obtained "on a quantum simulator".
  Quantum counting with an oracle matching 0 is proposed, not run on hardware.
- **Hardware (Sect. V).** Honeywell System Model HØ, quantum volume 64, one
  execution of 1024 shots, "without any calibration or noise mitigation".
  Circuits run: a Bell state (Fig. 2), Fibonacci heuristic circuits at n = 2
  and n = 5 (Figs. 7, 9), the n = 3 Fibonacci encoding state (Fig. 11) and the
  dictionary of f(x) = x (Fig. 19). No Grover iteration ran on hardware.
- **Encoding (App. C).** Controlled phase rotations on the value register,
  read out by an inverse QFT; integers in two's complement.
- **Use in our paper.** Sect. 2 text: a signed Subset Sum oracle construction,
  simulated only.

## 3. arXiv:2007.10894v1 [gilliam2020binomial]

Gilliam, Pistoia, Gonciulea, "Optimizing quantum search with a binomial version
of Grover's algorithm", arXiv:2007.10894 (v1, 21 Jul 2020).

- **Contribution.** A binomial initial superposition (RY(ω) on every qubit)
  that pre-amplifies states by Hamming weight (Sect. III).
- **Hardware (Sect. V).** Honeywell System Model HØ, quantum volume 64, one
  execution of 1024 shots per experiment, "no calibration or noise mitigation".
  - Sect. V A: set search, 4 qubits, target 1101, 1 iteration (Figs. 5–6).
  - Sect. V B: array element retrieval. A Quantum Dictionary of the array
    [1, −1, 1] (3 index qubits, 2 value qubits in two's complement) holds the
    sum of every subset; the oracle marks index 110; 1 iteration (Figs. 7, 9).
  - Sect. V C: array element search on the same array: Grover search for the
    negative values, that is, the subsets with a negative sum, uniform and
    binomial versions (Fig. 8). The iteration count is not stated in the text.
- **Their claim.** "One of the earliest successful quantum search experiments
  on 4 and 5 qubits" (Sects. I and VI).
- **Use in our paper.** Table 1 row. The closest prior work: Grover search over
  the subset sums of a signed array, Fourier-basis value encoding, on hardware.

## 4. Quantum 5, 428 (2021) [gilliam2021gas] — to confirm

Gilliam, Woerner, Gonciulea, "Grover adaptive search for constrained polynomial
binary optimization", Quantum 5, 428 (2021), arXiv:1912.04088.

- From a summary of the arXiv PDF (unconfirmed): Grover adaptive search on the
  two-variable polynomial −2 + x₁ + x₂ on IBM `ibmq_toronto` (quantum volume
  32), with readout-error mitigation; shots not stated. Same Quantum Dictionary
  encoding family.
- **Use in our paper.** Table 1 row (IBM hardware, not Subset Sum), after the
  author confirms Sect. 4.2.

## Confirmed comparison with this paper

| Aspect | Gilliam et al. | This paper |
|---|---|---|
| Predicate | negative sum (2007.10894); zero sum, simulated (2006.10656) | sum equal to a target T |
| Negative items | two's complement | constant offset |
| Size on hardware | 3 items | n = 2–4 items; 463 instances simulated |
| Hardware | trapped ions, all-to-all (HØ); IBM for GAS | superconducting heavy-hex Heron (`ibm_fez`) |
| Mitigation | none (2020); readout (2021) | scalar ZNE behind a reporting gate |
| Statistics | one 1024-shot execution, histograms | three jobs, intervals, a pre-registered transfer test |
| Arithmetic | controlled phase rotations into a value register, inverse QFT | Draper adder (same Fourier-basis family) |

Describe their encoding in the words of the last row.
