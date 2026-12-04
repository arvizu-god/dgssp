# Referee report: Draper–Grover Subset Sum and zero-noise extrapolation

**Paper title:** Not supplied; the attached manuscript says “TODO: title.” “Draper–Grover Subset Sum and zero-noise extrapolation” is a descriptive label used only for this report.  
**Target journal:** Quantum Information Processing (Springer)  
**Review date:** 2026-12-03 (America/Mexico_City)  
**Reviewer:** Codex, GPT-6, acting as a pre-submission technical referee  
**Recommendation:** **Reject in its present form; a substantially completed and reframed benchmark paper could become suitable for QIP.**

**Review scope and verification limits.** This report concerns the attached 30-page `main.pdf`, not any earlier version. I read the entire available manuscript text in a first conceptual pass and revisited its equations, tables, claims, and cross-references in a second technical pass. Sections 1, 2 and 9 and Appendices B–H contain headings without substantive content; Appendix A has Table A1 on page 30. Those missing sections cannot be reviewed as though they existed. I independently recalculated the nine reference gate counts in Table 1, the analytic Grover probabilities in the iteration sweeps, several count totals, and the null tail probabilities discussed below. I checked relevant primary literature online. I did not execute the authors’ circuits, reproduce their simulator or hardware records, or authenticate the pre-registration. The repository and Zenodo links could not be retrieved through the available web interface; that is an access limitation, not proof that they are absent. PDF extraction provided text and figure labels but usable page pixels were not available, so color, typography, clipping, and actual printed figure legibility remain unverified. The figure review explicitly distinguishes content checks from visual checks requiring author verification.

Issue labels: **[FATAL]** likely prevents acceptance as submitted; **[MAJOR]** requires substantive revision; **[MINOR]** requires correction; **[NIT]** editorial detail. M1–M16 identify the principal revision tasks; m1–m25 identify additional corrections. Related comments elsewhere elaborate those tasks rather than count as independent defects.

## 1. Summary in your own words

The paper implements Grover search for integer Subset Sum using an index register and a sum register. Controlled Fourier-basis constant additions compute a subset sum, an equality phase oracle marks the target, inverse arithmetic cleans the sum register, and a diffuser acts on the index register. An offset supports signed items. The paper counts emitted logical operations and version-specific synthesized two-qubit gates, studies routing on three fake IBM backends, and benchmarks 463 small positive/signed instances under a device-derived simulator noise model. It then reports three jobs on `ibm_fez`, including an iteration sweep and later runs of saved circuits.

The experimental focus is how noise destroys the excess solution probability above uniform guessing, how a calibration-derived Aer model underpredicts that degradation, and when scalar exponential ZNE can recover part of it. A signal-based reporting rule declines many extrapolations; gentler folding grids retain more usable signal. Independent nonlinear extrapolation of each bitstring can instead amplify fluctuations catastrophically. The later hardware job tests previously fixed predictions and records several failures, including failure of a noise multiplier to transfer. This summary cannot be compared with the abstract or introduction: the abstract is a placeholder and the introduction is empty. Relative to the Discussion, the summary is deliberately narrower: the results concern particular estimators, selected small instances, and one device, and do not establish that distribution mitigation is generally inappropriate.

## 2. Main results and contribution

The concrete reported results are:

1. The emitted circuit uses `n+b` declared qubits; the logical and reference counts in Table 1 reportedly agree with 144 constructed circuits. The nine displayed reference-count examples agree with Eq. (4) when independently recalculated.
2. In the resource sweep, compiled/reference two-qubit ratios range from 1.25 to 2.08, while default pre-routing synthesis can be cheaper than the chosen ancilla-free reference. These are measured ratios for this sweep and toolchain.
3. Of 340 simulated instances with signal, 41 are resolved on `{1,3,5}` and 186 in the planned/fallback run. The planner admits 186 instances and resolves 177 of them; the remaining nine resolved fits come from fallback grids.
4. Resolved exponential fits remain systematically biased under the simulator model. Their unclipped intervals include the exact ideal on only 39%, 46%, and 64% of the selected fits for odd, odd7, and planned/fallback runs, respectively.
5. On job 1, the two-item instance reaches `Psol=0.600` versus `Pu=0.250`, while the selected four-item circuits at their stated iteration counts retain very little signal. The two swept circuits attain their largest measured success probability at one iteration.
6. Multiplying calibration error inputs by a fitted factor near 3.18 improves the job-1 match in sample. The subsequent pre-registered job does not support treating this multiplier as a stable device property.
7. A same-circuit, same-job comparison in job 3 changes the operational fit status from not resolved on the odd grid to resolved on the gentle grid. The resulting `0.659 [0.521,0.839]` still misses the exact ideal `0.945`.
8. Unprotected per-bitstring exponential fits can drive nearly uniform null outputs toward highly concentrated distributions; the reported simplex distances `0.8750` and `0.9375` equal the exact distances of point masses from uniform distributions on 8 and 16 strings.

**Single main contribution:** a controlled empirical characterization of signal loss, extrapolation instability, and imperfect calibration-model transfer for arithmetic-based Grover circuits. The most useful message is an experimentally grounded account of when apparently usable ZNE estimates remain unreliable.

| Contribution | Novelty classification | Verdict and closest comparison |
|---|---|---|
| Draper addition inside a compute–mark–uncompute Grover oracle | Reproduction of known results / incremental extension | The components and pattern are established. Combining their names does not establish a new algorithm. |
| Offset encoding of signed items | Incremental extension | Useful implementation detail; provide its proof and relation to complementing negative-item selection bits. No new general computational capability is demonstrated. |
| Detailed counts and routing sweep | New characterization or benchmark | Potentially useful version-specific evidence; not a synthesis lower bound or proven universal asymptotic cost. |
| Hardware records for this Subset Sum implementation | New experimental evidence | Plausibly new detailed quantitative evidence, but priority is not established. Benoit et al. explicitly mention IBM hardware attempts [R1]. |
| Signal-based reporting gate and grid planner | New method, in the limited sense of a proposed heuristic workflow | Its incremental value requires matched controls, risk/acceptance curves, and honest uncertainty language. It is not yet a validated reliability certificate. |
| Calibration multiplier and failed transfer | New experimental evidence / characterization | Useful precisely because later tests fail; avoid presenting a device-wide correction law. |
| Catastrophic distribution fits at null signal | New characterization or benchmark | Specific evidence about independent nonlinear fits with a rate cap; not a refutation of sampling QEM [R2]. |

**Does the paper present a genuinely new result?** Probably yes at the level of experimental evidence: the combination of measured arithmetic-oracle behavior, a same-job grid comparison, documented pathological fits, and later tests of a fitted noise model is potentially original. This judgment is conditional on the records and registration being accessible and matching the manuscript. I do not find an established new theoretical result, nor sufficient evidence of a generally superior mitigation method.

The closest works are Benoit, Schwartz and Cytron on Subset Sum oracle resource optimization [R1]; Tenev, Nedev and Vitanov on Grover iteration behavior on Heron hardware [R3]; Liu and Cai on mitigation of sampling distributions [R2]; and Miranskyy et al. on bounded extrapolation [R4]. This paper could add detailed hardware and failure diagnostics for an arithmetic workload. It must show that value directly, rather than rely on “first.” Related Draper-based knapsack oracle designs also exist [R5].

## 3. Relevance

QIP readers implementing reversible arithmetic, hardware Grover experiments, and mitigation for sampling tasks would care about the gap between a correct logical oracle and a usable experiment. The explicit differentiation of compilation overhead, signal loss, estimator failure, and calibration-model mismatch is relevant to protocol design. Neither a practical Subset Sum speedup nor large-scale feasibility is needed for this benchmark to be useful.

Generality is currently limited. The simulated family has total absolute item weight at most 15, the hardware subset deliberately selects shallow circuits, and all hardware data come from one processor over three jobs. Signed inputs are algebraically related to positive inputs, and several selected instances have simple solution structure. What can plausibly generalize is the diagnostic methodology and the warning about unconstrained nonlinear fits; the numerical gate thresholds, multiplier, and success rates cannot be exported to other circuits or devices.

**[MAJOR, M2/M5/M10]** Strengthen relevance through matched-budget estimator controls, one compact practical decision procedure, and a clearly delimited benchmark claim. A second processor is useful but not mandatory if the paper consistently claims a one-device case study. A strong additional result would be a stable shared-rate or jointly constrained distribution baseline that shows whether the observed collapse is avoidable with the same counts.

## 4. Claims audit (table)

The abstract, introduction, and conclusion contain no substantive claims to audit. The table covers the substantive claims in the available algorithm, resource, methods, results, and Discussion text. “Supported” means supported by the available argument or reported data, not independent authentication of raw records.

| Claim (quote or paraphrase) | Location | Evidence offered | Verdict | Required fix |
|---|---|---|---|---|
| The circuit uses `n+b` qubits without declared ancillas. | §3.1; Fig. 1; Table 1 | Register construction | Supported | Distinguish declared registers from synthesized workspace reuse. |
| Compute–mark–uncompute implements the Subset Sum phase predicate and cleans the sum register. | §3.1 | Circuit description | Supported | Add explicit operator identity and bit-order convention; test all basis inputs. |
| Four QFT blocks remain in the described iteration. | §3.1 | Comparator separates middle transforms | Supported | Keep as a statement about this construction, not a minimality theorem. |
| Negating items leaves the required range width unchanged. | §3.2 | `a+−a−=Σ|ak|` | Supported | Explain complement-bit equivalence. |
| Guard-bit construction covers “any target.” | §3.2, final sentence | Limited no-wrap argument | Overstated | Reject targets outside `[a−,a+]` classically; finite modular encoding cannot distinguish all integer targets. |
| Eq. (2) is the optimal iteration count. | §3.3 | Standard Grover formula | Partially supported | Restrict to the first amplification peak and the relevant marked fractions; do not force one iteration for all possible large M. |
| Every gate count is a closed form and agrees on 144 circuits. | §4.1 | Table 1 | Partially supported | Supply sweep coordinates and validation output; distinguish formula-derived from measured synthesis values. |
| Reference count depends on `(n,b)` alone. | §4.1 after Eq. (3) | Eq. (4) | Partially supported | True here because `n+=n`; general formula also depends on `n+`. |
| Quadratic diffuser asymptotically dominates. | §4.2 | Empirical Eq. (3), finite checks | Partially supported | Prove the synthesis formula/algorithmic bound or make this conditional on extrapolating the observed rule. |
| Routing raises counts by 1.25–2.08. | §4.3; Table 1 | Compiled/reference ratios | Partially supported | Call this net compilation overhead; isolate synthesis and routing before attributing costs. |
| Negating one item adds no reference two-qubit gates. | §4.3 | Formula, same magnitudes | Supported | Keep the scope; compiled changes are empirical, not a bound for arbitrary signed changes. |
| Guard bit costs 29–168 reference two-qubit gates. | §4.3 | Count difference | Supported | Provide all sweep cells; demonstrate practical cost of removing it on actual selected circuits. |
| `Ssurv` is a probability that no gate fails. | §4.4 | Product of median calibration errors | Partially supported | Describe as a heuristic retention proxy; infidelity is not generally an independent event probability. |
| Omissions make the estimate optimistic. | §4.4 | Missing noise mechanisms | Partially supported | Other approximations can act in the opposite direction; no sign guarantee. |
| Positive and signed families have the same width distribution at equal n. | §5.1 | Same magnitude drawing rule | Partially supported | True before conditioning; show empirical distributions after multiplicity conditioning and quotas. |
| The frozen family has 463 instances, 347 feasible and 116 infeasible. | §5.1; A1 | Cell counts | Supported | Table arithmetic agrees; supply exact generator/deduplication rules and payload. |
| Nine hardware instances are the shallowest per stated class. | §5.1 | Selection rule | Partially supported | Make ranking/tie-breaks, layout objective, and exact item sets available. |
| These are the easiest instances of the family. | §5.1; §7.1 | Lowest compiled depth | Overstated | Say “shallowest under the stated selection procedure”; depth does not order all forms of difficulty. |
| `M/2^n=1/2` gives a uniform ideal output at all r. | §5.1 | Grover symmetry | Supported | Retain as a particularly useful null control. |
| The r+1 point separates overrotation from decoherence. | §5.1 | Analytic reference curve | Partially supported | It helps identify the two effects; one point does not uniquely decompose the noise mechanisms. |
| Reported metric references are exact statevectors. | §5.2 | Explicit distinction from selection shots | Supported | Keep and supply validation against the analytic curve. |
| Partial folding realizes λ within `1/N2q`. | §5.3 | Nearest integer extra-fold count | Supported | Applies to two-qubit count; separately document physical one-qubit counts and duration scaling. |
| Exponential Eq. (9) is exact for global depolarizing noise growing with λ. | §5.4 | Assumed `e^(−cλ)` state mixture | Partially supported | Specify exponential retention, not arbitrary growth of depolarizing strength. |
| Hardware agrees with a uniform large-noise asymptote. | §5.4 | 18/20 points near `Pu` | Partially supported | Failure to resolve a difference is not equivalence; include nonuniform distribution diagnostics and asymptote sensitivity. |
| One informative point produces a flat rate fit capped at `cmax`. | §5.4 | Limiting fit behavior | Partially supported | Explain practical near-flatness and limiting approximation; not an exact finite-c identity for arbitrary other points. |
| “Identifiable” and “resolved” are established by pointwise signal tests. | §5.5 | Two/every informative points | Overstated | Treat them as operational labels; assess parameter identifiability and model fit separately. |
| Gate rejects every one-informative-point fit. | §§5.4–5.5 | Definition requiring ≥2 | Supported | Retain as a definitional property, not evidence of general reliability. |
| Clipping to `[Pu,1]` or `[0,Pu]` is physical-range clipping. | §5.5 | Known sign of ideal excess | Partially supported | This is model/ideal-side clipping; `[0,1]` is the unconditional probability range. |
| Simplex projection is closest in L2, not necessarily closest to ideal in TV. | §5.6 | Projection property | Supported | Cite projection method; specify all-zero clip fallback and numerical ties. |
| Mitiq is an independent cross-check. | §5.7 | Separate library fit | Supported | Cross-check implementation only; add matched constraints/gating to compare methods fairly. |
| One multiplier represents calibration/model mismatch. | §5.8; §7.2 | Job-1 fitted α | Partially supported | Define exact parameter transformation; keep α phenomenological and job-specific. |
| Job 3 was pre-registered with unchanged scoring rules. | §5.9 | Described manifests/scripts | Partially supported | Public timestamp, immutable files, hash, and full Q1–Q9 rules are needed for verification. |
| Planned grids resolve many more fits than the odd grid. | §6.1; Table 3 | Status counts | Supported | Compare total-budget risk as well as acceptance; planner used the evaluation noise model. |
| Resolved fits close most of the gap but are biased. | §6.2; Table 4 | Recovery and bias summaries | Supported | Show tails, paired errors, and results including declined fits. |
| Intervals have below-nominal 95% coverage. | §6.2 | Inclusion fractions across selected instances | Partially supported | Call these empirical ideal-inclusion fractions; repeated sampling is needed to measure conditional coverage. |
| Gate is justified by avoiding capped estimates. | §6.3 | Zero resolved fits at cap | Partially supported | Compare bounded-fit-only and gate-only controls; quantify the accuracy lost by abstaining. |
| Exponential is more accurate than Richardson. | §6.4 | Same 13 selected instances; 0.021 vs 0.059 | Supported | Limit to those cases and this metric; report all models on common cohorts. |
| Richardson is “more selective.” | §6.4 | Parameter-count-based status rule | Partially supported | Selectivity comes from the imposed reporting rule, not a property inherent to Richardson. |
| Every null bitstring excess is shot noise. | §§6.5, 8.3 | Ideal null distribution uniform | Unsupported | Noisy nonunital circuits need not remain uniform; separate true noisy bias from shot noise. |
| Pointwise estimator worsens every simulated null instance. | §6.5; Fig. 7 | Reported TV comparisons | Supported | Show paired records and sampling uncertainty; qualify to this estimator and grids. |
| Hardware n=4 signal is detectable but “useless for search.” | §7.1 | Small excess and z values | Overstated | Quantify search/query or cost performance, or say the measured advantage over guessing is small. |
| Calibration model overstates every unfolded signal record. | §7.2 | 11 job-1 / 4 job-2 records | Supported | Label records dependent and selected; do not generalize to the device. |
| A persistent defect in the day-2 layout is established. | §7.2, Q7 | Saved L1/L2 circuits in job 3 | Overstated | Establishes circuit/layout-associated failure; does not isolate a specific hardware defect. |
| The prior gate-count boundary was about twice too high. | §7.2 | Threshold brackets | Partially supported | Report brackets and small cohort; no precise universal factor is estimated. |
| Q3 cleanly shows grid changes resolution. | §7.3 | Same saved circuit and job | Supported | Preserve; account for shared baseline covariance and estimator bias. |
| Rule grid reduces SE by the predicted factor. | §7.3; Table 7 | 1.875 observed vs 1.739 predicted | Partially supported | Supply the unprinted prediction formula, exact numbers, ratio uncertainty, and paired resampling. |
| A z=2.8 folded point is “most likely” false signal. | §7.4 | Expected 0.5 threshold crossings | Unsupported | Expected false counts do not yield a posterior probability for this point; provide adjusted evidence without that inference. |
| Signal loss is caused by two-qubit gates. | §8.1 | Association with counts | Overstated | Two-qubit count correlates with duration, width, and other errors; causal attribution needs ablations. |
| Layered operation explains part but not most of excess α. | §8.2 | Ratios 1.43/1.49 vs α | Partially supported | Use comparable error definitions and circuit-local layers; otherwise present descriptive comparisons only. |
| Sampling algorithms should extrapolate a scalar, not a distribution. | §8.3, opening | One unstable pointwise estimator | Overstated | Restrict to this workload and estimator; test a stable distribution alternative. |
| First hardware data for Grover Subset Sum with arithmetic oracle. | §8.4 | Literature assertion | Unsupported | Priority not established; discuss earlier hardware remarks [R1] and qualify or remove “first.” |
| One scalar suffices without knowledge of M through candidate checking. | §8.5 | Untested proposal | Partially supported | Define fixed candidate event and independent evaluation; present only as future work. |
| Folding does not scale idling. | §8.3 | Proposed source of bias | Partially supported | Readout is unscaled; idle duration can grow when gates are folded. Determine actual schedules before stating this. |
| Truncation removes 22% of two-qubit gates at ≤6% ideal-success loss. | §8.5 | Two offline instances | Partially supported | Identify instances, truncation rule, relative/absolute loss and full table; otherwise remove the numerical aside. |
| Archive reproduces every figure, table and number. | Declarations | Links and lockfile claim | Partially supported | Archive could not be accessed here; verify clean-environment regeneration and include missing appendices. |

## 5. Internal consistency

**Checks that pass.** Table 1’s displayed reference counts recompute to 55, 72, 116, 140, 210, 252, 640, 496 and 920. The Grover curves give `0.781250, 0.9453125, 0.3300781` for n=3, M=1, r=1–3, and `0.4726563, 0.9084473, 0.96131897, 0.5817032` for n=4, M=1, r=1–4. These agree with the rounded values. Table 3 sums to 340 signal instances; planned groups sum to 186 and planned resolved fits to 177; adding nine fallback resolved fits gives 186, matching Table 4. The 116 M=0 plus seven half-marked feasible instances account for the 123 no-signal cases. Thus 347 feasible does not conflict with 340 carrying signal. Likewise 137 feasible odd7 instances versus 130 with signal is not an inconsistency.

Job 1 has 15 records ×3 scale factors plus two drift PUBs =47. The 11 records with signal ×3 plus two drift copies give 35 PUBs for the α fit. The QPU times `75+51+87+7=220 s` agree. Thirty-two twirling randomizations times 128 or 384 shots give 4096 or 12288. Table 5’s n=3 and n=4 point-mass TV values agree with `1−2^(−n)`.

The following require correction or clarification:

1. **[FATAL, M1] Missing content versus cross-references.** Pages 1, 27–28: title/abstract/§§1–2/§9 and most appendices are empty, yet the main text relies on C, E, F and G for important evidence. Populate them before submitting.
2. **[MINOR, m1] Reused `g`.** §4 uses `g(w)` for synthesis cost; §5.1 and A1 use g for number of negative items. Rename the latter `n−` or `nneg`.
3. **[MINOR, m2] Meaning of `n+`.** §4.1 uses it for nonzero items, although “+” conventionally suggests positive items and `a+` already denotes a positive sum. Use `n_nz`.
4. **[MINOR, m3] Scope of reference dependence.** §4.1 says `(n,b)` alone; Eq. (4) contains `n+`. Add “for the all-nonzero instances studied here.”
5. **[MAJOR, M7] Logical counts are not all at the same representation level.** Table 1 counts two multi-controlled Z operations and extra Hadamards used to realize those operations through MCX. State explicitly which components have been expanded for each row and avoid interpreting their sum as a single-basis gate total.
6. **[MAJOR, M7] Finite measured `g(w)` versus asymptotic proof.** Eq. (3) is fitted/observed and checked to a finite width/control count; §4.2 uses it as an asymptotic identity. Supply a derivation or qualify the extrapolation.
7. **[MINOR, m4] Width versus controls.** Eq. (3) defines w as total gate width, then says checked “up to 15 controls.” Specify whether that means w=16 or w=15; use the same convention in the validation table.
8. **[MINOR, m5] Sweep cardinality.** The rectangular ranges n=2–8 and b=3–8 contain 42 pairs, whereas §4.1 reports 36. This may be intentional feasible-cell filtering; list the six excluded cells and why. Do not imply a full rectangle.
9. **[MINOR, m6] “432 transpilations” hides the seed search.** §4.3: 144×3=432 selected compiled outputs; searching 32 seeds per case requires more transpiler invocations. Distinguish selected results from calls.
10. **[MINOR, m7] Resource objective is described differently.** §5.1 says hardware selection uses two-qubit depth, while §§4.3/5.9 select seeds by summed calibrated two-qubit error. State the order: select seed by error, then rank resulting instances by depth, if that is what occurred.
11. **[MINOR, m8] Approximate SE versus actual SE.** §§5.4/7.3 and Table 7 call `(hi−lo)/3.92` `SEboot`. For skewed or capped distributions this is a normal-equivalent interval width, not the bootstrap standard deviation. Rename or compute the actual bootstrap SD.
12. **[MAJOR, M12] Figure 5 simulation values have different shot counts.** Caption: unmitigated noisy points use 10000 shots, ZNE points use 8192/scale, while §6.7 reports 0.560 and 0.524 and Table 5’s execution-calibration model gives 0.602 and 0.566. These need not conflict because they are different simulations; explicitly identify each dataset/calibration and which baseline is shared with ZNE. Do not let readers infer all plotted/model numbers are interchangeable.
13. **[MINOR, m9] Figure 3(b) label.** The caption describes reported-value bias, but the extracted legend includes “resolved” and “identifiable.” Make all line and marker encodings unambiguous, especially whether declined fits enter each median.
14. **[MINOR, m10] Appendix A table lacks aggregation definitions.** A1 lists fractional b and r, so these are summaries, not per-instance parameters; define mean/median for each column and D2Q. Restore its placement beneath Appendix A and before the bibliography.
15. **[MAJOR, M9] No “error formula” is specified.** §§7.3/8.3 refer to Q4a and predicted standard errors, but the required derivation and decision rule are not present. Add the formula and full registration scorecard.
16. **[MINOR, m11] Symbols and abbreviations.** Define `Prep` at first use, ISA, PUB, `χ²red`, dof, L1/L2, and the operational status abbreviations in the main text. State `SE` explicitly in every table; it changes meaning between linearized covariance and interval-width proxy.
17. **[MINOR, m12] Rate-cap language is overly exact.** The formula `Pu+(P1−Pu)e^cmax` is a limiting approximation for a fit dominated by λ=1, not a universal equality for weighted fitting of all points. Specify when it holds to displayed precision.
18. **[MINOR, m13] Scalar bounds.** §§5.5, 7.4: distinguish outside `[0,1]`, outside the presumed ideal side of Pu, and merely inaccurate. These are different failure conditions.

No definite numerical mismatch was found in the explicitly printed, independently recalculable totals above. Other rounded hardware values, fitted factors, uncertainty intervals, resource medians, 144/144 matches, and preregistration verdicts remain unverified without the underlying records.

## 6. Methodology, statistics, and reproducibility

### Algorithm and encoding

**[MAJOR, M6]** §§3.1–3.2 need a short correctness argument. Define `UΣ|x,0⟩=|x,Σ ak xk+ω mod 2^b⟩`; then show `UΣ† Ot̃ UΣ|x,0⟩=(−1)^[Σ ak xk=T]|x,0⟩` under the no-alias conditions. Specify whether s0 is the most or least significant computational bit and how the swap-free QFT orders its Fourier qubits. The phase-angle sequence can be correct with the appropriate convention; its unusual order is not itself an error. Validate all x for representative signed, repeated, power-of-two and zero-item inputs, and check that the ancilla/sum register is clean before diffusion in ideal simulation.

The guard bit is not necessary for any benchmark target. Its finite-range safeguard is mathematically reasonable, but the phrase “for any target” is false unless an external range check is part of the algorithm. For instance, with items `[1]`, Eq. (1) gives b=2; a target T=4 is congruent to the empty subset’s sum modulo 4. Reject T outside `[a−,a+]` before building the circuit. Present the guard as a retained implementation choice, and benchmark the minimal-width variant rather than imply intrinsic arithmetic overhead requires this extra qubit.

Signed instances have a useful exact relation to positive ones. If ak=−mk<0, then after adding ω their contribution is `mk(1−xk)`; positive items contribute `mk xk`. Defining yk=1−xk on negative positions gives `Σ ak xk+ω=Σ mk yk`. Thus an offset-signed instance is equivalent to a positive-magnitude instance with complemented index bits and target t̃. State this to prevent readers from mistaking signed inputs for an independent hardness claim. A paired compilation study can still reveal meaningful gate-angle and layout effects.

Eq. (2) is not erroneous for the displayed low-marked-fraction sweeps. For the first ideal amplification peak the real maximizer is `r*=π/(4θ)−1/2`; comparing the adjacent nonnegative integers yields the familiar floor rule, with ties. However, forcing r≥1 is not generally optimal for M>2^(n−1). For n=2, M=3, r=0 succeeds with 0.75, whereas r=1 gives zero. Restrict the stated rule to the studied domain or define it as an experimental schedule. M=0 is a deliberate null experiment, not a search procedure certifying infeasibility. No rerun of the existing sweeps is required merely to fix this wording.

### Resource accounting

**[MAJOR, M7]** Separate three objects: emitted logical operations including identities, a specific ancilla-free synthesized reference, and backend-native optimized/routed circuits. Eq. (4) is a useful accounting expression, but its empirical synthesis component is not a general complexity theorem. Supply the synthesis function/plugin, options, number and type of available dirty/clean workspace qubits, and gate-by-gate count output. Verify borrowed workspace is restored on arbitrary states; “idle” does not necessarily mean clean or unentangled.

For the routing claim, compare routed and unrouted circuits using the same synthesis and basis. A compiled/reference ratio combines synthesis savings with routing and native-basis transformations. Table 1 already recognizes this; the interpretation should follow that distinction throughout. The negative-item and guard-bit comparisons should be explicitly paired with the same magnitude vector, target convention, seed policy, and objective. The polynomial-size-item asymptotic discussion should identify its assumptions, including nonzero-item density and whether Eq. (3) remains the selected synthesis at all widths. It should also acknowledge that polynomially bounded magnitudes permit polynomial-time classical dynamic programming; this regime is not evidence of a generic hard-instance advantage.

### Noise model and folding

**[MAJOR, M8]** Give the exact transformation used to create the α family. Multiplying average gate infidelities before Aer constructs depolarizing-plus-relaxation channels is different from multiplying depolarizing parameters or rescaling the resulting channels. Readout errors are conditional assignment probabilities, potentially asymmetric; say which entries are multiplied and how the stochastic matrix is preserved. Specify reset handling, any capped entries, T2 truncation, temperature, and delay treatment. Aer’s public documentation confirms that the backend-derived model combines depolarizing, thermal, and readout components [R8], but that does not verify this paper’s custom transformation or its pinned version.

The product Ssurv treats median reported errors as independent failure probabilities. Average infidelity generally does not have that meaning. Keep it as a planning heuristic and test its predictive ordering, rather than interpret it as a survival law. The example `ε2=0.00329,N2q=1382` gives a two-qubit-only factor about 0.01052; the reported total 0.0052 is possible once one-qubit noise is included, but cannot be recalculated without N1q and ε1. Print those inputs.

**[MAJOR, M12]** Folding is described more carefully than in many hardware papers, but two-qubit count is only one coordinate of the effective noise change. Record physical one-qubit counts, duration, delays and active couplers for every realized scale. Translation of inverse native one-qubit gates can alter their noise exposure. One fixed nested folding permutation controls comparisons but does not establish robustness to fold location. On representative circuits repeat several folding seeds offline, and report whether the hardware conclusions plausibly depend on the chosen seed. Verify ideal equivalence of translated folded circuits numerically. Explain whether the simulator includes the extra twirling gates or averages an equivalent noise ensemble; simulating only the pre-service circuit can contribute to apparent calibration mismatch.

### Scalar estimation and reporting rule

**[MAJOR, M3]** “Resolved” does not mean accurate or statistically resolved to the ideal: Table 4 and the job-3 example show otherwise. Pointwise signal tests say nothing directly about whether the extrapolation model is correct. Distinguish operational signal eligibility, parameter identifiability, and model adequacy. For the two-parameter model, the local derivatives are `∂P/∂A=e^(−cλ)` and `∂P/∂c=−Aλe^(−cλ)`; nearly coincident λ values make their weighted columns nearly dependent. All points can exceed 2σ while the zero-noise intercept is poorly determined. Supply profile curves or information-matrix conditioning and a goodness-of-fit diagnostic, and validate any added rejection rule on held-out simulation rather than retroactively altering Q1–Q9.

Weighted least squares with smoothed empirical binomial variances is defensible, but fit sensitivity should be checked against the binomial likelihood and physically constrained fitting. The cap cmax=10 is an arbitrary numerical regularizer. Repeat offline analysis at, for example, cmax=5, 10 and 20, recording how often results, statuses and pathology sizes change. Avoid treating the spectacular values 376.6 and 2275.0 as physical effects: their magnitude largely reflects this regularization.

**[MAJOR, M4]** The bootstrap propagates counting variability through the fitted model; it cannot remove extrapolation bias. A label “95% CI” without qualification suggests uncertainty about the ideal probability, which the paper’s own inclusion fractions do not support. Use “95% shot-noise bootstrap interval conditional on the fitted model” until a repeated-sampling validation justifies more. For a manageable stratified set of circuits, first compute near-exact noisy probabilities, then generate at least hundreds of independent count datasets at each grid, refit and apply the reporting rule each time, and estimate acceptance, bias, RMSE, conditional interval inclusion, and unconditional decision risk. Separate selection-induced distortion from model mismatch. An exact-model synthetic control with Eq. (9) and a misspecified noise-model control would make that separation particularly clear.

Report paired improvement `|Prep−Pideal|−|P1−Pideal|`, its distribution, and RMSE at fixed total measurement cost. R is informative but becomes unstable when the denominator is small, and a median can hide severe accepted tails. Compare accepted fits and the complete population including fallbacks. In §6.3, 51 of 52 extra relaxed-rule estimates improve after clipping; that result deserves balanced treatment alongside the one capped failure. It directly motivates a risk–acceptance tradeoff rather than asserting the strict gate is intrinsically best.

### Distribution estimator and controls

**[MAJOR, M5]** The pointwise method extrapolates every observed string independently, without a reporting rule, with a separate nonlinear rate and with zero assigned to unseen strings. Its failure is credible but does not make a fair general comparison with a gated scalar estimator. The issue is not that the authors are forbidden to show a deliberately unprotected diagnostic: it is that §8.3 turns that diagnostic into a universal recommendation.

Use the same counts to compare (i) the current independent exponentials; (ii) linear/Richardson distribution extrapolation with shared weights across strings; (iii) a joint model `pλ=u+e^(−cλ)(q−u)` with shared c and q constrained to the simplex; and (iv) at least a bounded scalar fit without the strict gate. The joint model is a diagnostic control, not guaranteed correct under nonunital noise. Where its assumptions hold, normalization is automatic and arbitrary per-string rate amplification is absent. Consider a gated or regularized pointwise variant as well. Separate fitting from normalization by reporting raw negative mass, L1 corrections, entropy/effective support and TV before/after processing. Define the all-nonpositive clipping fallback.

At M=0, ideal uniformity follows exactly because the oracle marks no reachable state and Grover leaves the uniform index state invariant. Noisy uniformity does not follow: relaxation, readout bias, and imperfect compute–uncompute can produce genuine nonuniformity. Obtain the expected noisy output via high-statistics or density-matrix simulation, or use repeat runs, to separate those biases from sampling fluctuations. Preserve the useful finding that the particular fit can greatly worsen an already nearly ideal histogram.

### Hardware statistics, comparisons and registration

**[MAJOR, M11]** Hardware shots are grouped into only 32 twirling randomizations. If different randomizations yield different success probabilities, a pooled binomial bootstrap can underestimate uncertainty of the randomized protocol. This is a possibility requiring a check, not proof all error bars are wrong. If randomization-level counts exist, use a hierarchical/randomization bootstrap; if they do not, say the intervals are conditional on the realized randomization ensemble and obtain several independent PUB-level repetitions for the key claims. Two end-of-job copies test gross drift at two points; they cannot establish absence of within-job drift or remove clustering. Compare observed repeat variance with counting variance and avoid interpreting nonsignificant z tests as equivalence.

**[MAJOR, M9]** Include the full pre-registration and scorecard, public deposit timestamp relative to submission, analysis commit, nine questions, exact tolerances and multiplicity plan. “Confirmed,” “held,” and “indistinguishable” are not interpretable without their prespecified definitions. A failure to distinguish two α models is not an equivalence result unless an equivalence margin and adequate power were specified. Q4a’s “error formula” must be printed. Preserve all original verdicts; label exploratory reanalyses separately.

For same-job grid comparisons, λ=1 is shared, so fitted intercepts and their uncertainty-width ratios are correlated. Resample the common counts once per bootstrap replicate and feed that resample to both grids. For cross-job comparisons, propagate α uncertainty and simulator Monte Carlo uncertainty through the predictions, distinguish plan-calibration forecasts from execution-calibration fits, and account for pooled drift copies. The ad hoc √χ²red widening of an α percentile interval is not a demonstrated coverage correction; present it as heuristic and compare a residual/random-effects or predictive bootstrap. Monotone cubic interpolation through finite-shot simulator values needs a monotonicity check; ideally use substantially more simulator shots for the small α-fit circuits.

**[MAJOR, M13]** The count-based signal trend does not isolate two-qubit error as its cause. Duration, n, b, readout count, layout and gate count co-vary. Keep the descriptive association or add gate-only/relaxation/readout simulation ablations. Likewise, the L1/L2 experiment shows a persistent association with saved compiled circuits, not a diagnosed defective qubit. Layer benchmarking and isolated-gate infidelity must be converted to comparable conventions before contrasting their factors with α; α is not a direct layer-infidelity ratio.

### Selection and reproducibility

**[MAJOR, M10]** Family construction conditions on M, excludes T=0, fills cells to different quotas and exhausts a few small spaces. Specify ordered versus unordered item vectors, duplicate handling, rejection/resampling, target sampling and sign-position sampling. The “no draw rejected” remark applies to width, not necessarily the conditioned generator. A global statement that n=4 cases are best cases for the whole family should be replaced by the actual shallow-selection statement. Equal n does not imply equal post-selection b distributions.

The total magnitude cap makes the instances useful circuit tests, not evidence about computationally hard Subset Sum. Add an r=0 uniform benchmark, a simple classical dynamic-programming reference, and preferably a logically equivalent direct marked-state oracle for a few toy cases to quantify arithmetic overhead. The latter is a diagnostic with known answers, not a proposed solution method. No competitive classical speedup claim is needed. For mitigation comparisons allocate the same total shots or hardware time: compare ZNE against spending its full cost on the unfolded circuit. Across n, report both per-cell summaries and explicit weighting so the changing family composition is visible.

**[MAJOR, M16]** A reader currently cannot reproduce the paper from the PDF alone because appendices and several definitions are missing. The archive may resolve this, but I could not verify it. Require a clean-environment run with exact pinned versions, saved ISA circuits, layouts, counts, calibrated properties with timestamps, options including twirling, realized scales, simulator seeds, all fit outputs before clipping, registration/scoring artifacts, and commands mapping those files to every displayed result. Store the QPY format/version or portable circuit equivalent. Include licenses for code and data separately and distinguish immutable archived code from the moving development branch.

## 7. Structure: section-by-section review

| Section/subsection | Purpose | Assessment and required change |
|---|---|---|
| Title, author block, keywords | Identify study and discoverability | All placeholders. Suggested title: “Signal loss and zero-noise extrapolation in arithmetic Grover search for Subset Sum.” Avoid claiming a new algorithm. |
| Abstract | State gap, design, strongest result and limits | Empty. Include simulation/hardware sample sizes, one concrete improvement, one reliability failure, and one-device scope. Do not make priority the main hook. |
| 1 Introduction | Motivate a gap and declare contributions | Empty. Explain why arithmetic oracle costs matter; distinguish oracle implementation from search complexity and sampling mitigation from solving unknown instances. |
| 2 Background and related work | Establish known ingredients and closest comparisons | Empty. Add concise Grover/Draper/ZNE background and a comparison table organized by arithmetic oracle, hardware evidence, distribution estimator and model validation. |
| 3.1 Registers and one Grover iteration | Define circuit | Fits purpose. Add correctness equation and bit ordering. Keep Fig. 1 and the explanation of four QFTs; shorten the hypothetical −T paragraph if space is needed. |
| 3.2 Signed encoding and guard bit | Establish no-alias encoding | Mostly clear. Fix target-domain scope, explain signed equivalence, and separate minimum required width from the optional extra qubit. |
| 3.3 Iteration count | State schedule | Adequate for studied sweeps. Add domain and known-M caveat beside Eq. (2), not only in later limitations. |
| 4.1 Gate counts | Define resource accounting | Valuable but representation levels are mixed. Move detailed synthesis staircase/verification to Appendix B and retain a precise summary. |
| 4.2 Asymptotic scaling | Interpret large-size costs | Too strong for an empirically measured synthesis formula. Make conditional or prove it; distinguish arithmetic precision regimes. |
| 4.3 Routing and overheads | Compare logical/native costs | Useful. Clarify net compilation versus routing and sweep coordinates; move seed implementation details to Methods. |
| 4.4 Survival estimate | Introduce planning proxy | Fits purpose after renaming. Formula should not be presented as literal physical survival. |
| 5.1 Instances | Define sampling and selection | Good disclosure of shallow selection and degeneracy. Add reproducible generator pseudocode, deduplication and exact hardware instance table. |
| 5.2 Metrics | Define outcomes and uncertainty | Mostly clear. Define all uncertainty layers and distinguish conditional intervals from ideal-target coverage. Fidelity/Hellinger appear peripheral; move them to supplementary metrics if not used. |
| 5.3 Noise scaling | Define grids and circuit transformation | Detailed but dense. Add a compact grid table listing where each grid ran, number of points, shots and total cost. Planner selection pseudocode belongs here or in an appendix. |
| 5.4 Scalar ZNE | Define estimator and comparisons | Central. Add exact optimization objective/profile formula and diagnostic definitions; move numerical optimizer details into reproducibility appendix. |
| 5.5 Reporting gate | Define output decision | Central but overnamed. Clearly state it is a signal rule, not an accuracy certificate, and specify how it operates when the exact ideal is unavailable. |
| 5.6 Pointwise extrapolation | Define distribution diagnostic | Fits purpose once the ungated/unregularized status is explicit and matched controls are included. |
| 5.7 Mitiq cross-check | Verify implementation | Useful, but simulation compares pipelines while hardware compares fits. Keep that distinction in a short table; avoid presenting only Mitiq’s pathological settings as the comparator. |
| 5.8 Noise model and α | Define simulator and fitted discrepancy | Needs exact parameter mapping, interpolation uncertainty, predictive versus fitted distinction, and model exclusions. |
| 5.9 Hardware protocol/pre-registration | Establish experimental provenance | Strong level of intended detail. Complete the scorecard, execution-order and twirling-uncertainty information. Move subscription allowance details to a brief practical-cost note. |
| 6 opening | Define simulated campaign | Clear; include total independent circuit/count datasets and shared-baseline policy. |
| 6.1 Grid and resolution | Quantify signal eligibility | Useful Table 3, but acceptance is not performance by itself. Add fixed-budget risk. |
| 6.2 Recovery | Show accuracy and bias | One of the strongest sections. Make under-inclusion and accepted-tail failures a main result; avoid calling one draw per instance a full coverage study. |
| 6.3 Reporting rule | Evaluate abstention | Balanced numbers are present but interpretation favors strict gating without quantified tradeoff. Add bounded-fit and calibrated-abstention controls. |
| 6.4 Model choice | Compare extrapolators | Cohorts differ because parameter-count rules differ. Add common-cohort comparisons and remove broad model rankings. |
| 6.5 Null distribution fits | Diagnose failure | Valuable negative control. Correct the pure-shot-noise assertion and show a stable alternative. |
| 6.6 Mitiq | Cross-check pipeline | Reasonable secondary result; move much of it to supplement if a matched estimator comparison replaces it. |
| 6.7 Iteration sweep | Compare ideal/noisy maxima | Fits purpose, but appears far from hardware sweep. Combine simulation and hardware discussion around Fig. 5. |
| 7 opening | Define hardware cohort | Clear; “job of record” needs a definition or simpler wording. |
| 7.1 Performance/sweep | Establish hardware behavior | Appropriate evidence. Replace “useless” and “best cases” with quantified, scoped statements. |
| 7.2 Calibration model | Test model fit and transfer | Scientifically useful but overloaded. Separate in-sample α fit, prospective tests, saved-layout contrast and exploratory qubit association. |
| 7.3 ZNE/grid | Compare grids and accuracy | Same-job comparison is important. Include actual P(λ) observations and residuals, rather than only status words and extrapolated outputs. |
| 7.4 Gate prevention | Show pathological estimates | Useful, but artificial cap-dependent tails should not dominate the paper’s contribution. Add fair comparator controls and correct the false-positive inference. |
| 7.5 Distributions | Extend null diagnostic to hardware | Appropriate when scoped. Include non-null distribution control and matched normalization methods. |
| 8.1 Signal/count | Interpret resources | Overstates causality; keep association and circuit-specific budgets. |
| 8.2 α interpretation | Interpret model discrepancy | Sensible admission of nontransfer. Layer-benchmark comparison needs comparable units and should not infer unexplained physical fractions. |
| 8.3 Sampling ZNE | Extract practical lesson | Opening sentence is too general. Replace with workflow-specific guidance and make accepted-but-biased fits prominent. |
| 8.4 Prior work | Position novelty | Essential content is misplaced so late. Move most to §2 and retain only a short synthesis here. Correct priority claim. |
| 8.5 Limitations/future work | State scope and next tests | Several limitations are refreshingly explicit. Move fundamental known-M and interval qualifications to Methods; support or remove the late truncation result. |
| 9 Conclusion | State answer to research question | Empty. Summarize what was learned about this implementation, what failed, and what was not established. |
| Declarations | Provide complete publication statements | TODOs remain. Fill funding, interests, contributions and actual AI-tool use according to applicable submission instructions. |
| Appendix A | Document population | Table A1 useful; define summaries and move it under its heading. |
| Appendix B | Derive resources | Empty. Include gate representation, g(w) evidence/derivation and guard differences. |
| Appendix C | Document calibrations/α | Empty. Needed to audit model and forecasts. |
| Appendix D | Expose per-PUB data | Empty. Needed for weights, flags and replication. |
| Appendix E | Drift/null tests | Empty. Needed for reported z values and null diagnostics. |
| Appendix F | Reporting-rule revisions | Empty. Include exact v1/v2 changes and changed-fit counts. |
| Appendix G | Diagnose anomalous layout | Empty. Needed to assess the claimed layout failure and nonuniformity. |
| Appendix H | Reproduce outputs | Empty. Include environment and precise commands. |
| References | Support technical/priority statements | Several unresolved/incomplete entries; see §10. |

Overall, the narrative can work but presently resembles a detailed lab record without its framing sections. A more focused outline would be:

1. Introduction: arithmetic search as a mitigation benchmark and explicit contributions.
2. Related work and research questions.
3. Oracle, encoding and resource accounting.
4. Experimental design: family, compilation, hardware, folding and registration.
5. Estimators, reporting decisions and uncertainty validation.
6. Results: resource costs; ideal/noisy/hardware sweeps; grid comparisons; bias and distribution failure; calibration transfer.
7. Discussion and limitations, including scope of practical use.
8. Conclusion.
9. Reproducibility and technical appendices.

## 8. Writing: language, syntax, clarity, semantics

The existing English is mostly grammatical and unusually direct. The principal problem is semantic compression: ordinary words such as “resolved,” “signal,” “random,” “held,” and “defect” are used as though they carried stronger statistical or causal meanings than the tests establish. Short sentences sometimes discard the condition needed to make a statement true. No pervasive inconsistency of English variety is evident from the available text. Retain the concise style while defining technical meanings and replacing verdict jargon with numerical observations.

The following are specific edits; severity is attached to the underlying meaning, not merely the prose. Mathematical symbols in quotations have been normalized from PDF extraction.

| ID / location | Original | Suggested rewrite | Why |
|---|---|---|---|
| W1, §3.1 **[MINOR]** | “It declares no ancilla, so it uses n+b qubits.” | “The logical circuit declares only the n-qubit index and b-qubit sum registers; synthesis may reuse qubits within these registers as workspace.” | Distinguishes logical allocation from synthesis. |
| W2, §3.2 **[MAJOR]** | “the construction includes it for any target” | “The implementation retains this extra qubit, although every target studied here is representable without it; targets outside the reachable interval are rejected classically.” | Removes an incorrect unrestricted-target implication. |
| W3, §4.1 **[MINOR]** | “Every gate count ... is a closed form” | “The emitted logical counts have closed forms; the reference two-qubit count additionally uses a version-specific synthesis cost.” | Distinguishes derivation from observation. |
| W4, §4.1 **[MINOR]** | “The reference depends on (n,b) alone” | “For the all-nonzero instances studied here, the reference depends only on n and b.” | Eq. (4) otherwise includes n+. |
| W5, §4.2 **[MAJOR]** | “In the limit the diffuser sets the cost” | “Conditional on the synthesis rule in Eq. (3) continuing to hold, the diffuser dominates asymptotically in the polynomial-magnitude regime.” | States the unproved condition. |
| W6, §4.3 **[MINOR]** | “Routing ... raised the two-qubit count from the reference” | “The optimized, routed native circuits contained 1.25–2.08 times the reference two-qubit count.” | The ratio includes synthesis changes. |
| W7, §4.4 **[MAJOR]** | “estimate the probability that none of its gates fails” | “Use a calibration-derived product as a heuristic proxy for signal retention.” | Calibration infidelity is not a general event probability. |
| W8, §4.4 **[NIT]** | “Methods uses Ssurv” | “Section 5 uses Ssurv” | Avoids an awkward section-name subject. |
| W9, §5.1 **[MINOR]** | “the subset holds the easiest instances” | “The subset contains the shallowest selected compiled instance in each specified class.” | Depth is not a universal difficulty ordering. |
| W10, §5.1 **[MINOR]** | “The point at ropt+1 separates over-rotation ... from decoherence.” | “The point at ropt+1 helps compare ideal overrotation with additional noise-induced degradation.” | The design does not uniquely identify mechanisms. |
| W11, §5.4 **[MAJOR]** | “exact for global depolarizing noise whose strength grows with λ” | “Exact under a global depolarizing model whose retained ideal-state weight is e^(−cλ).” | Arbitrary monotone depolarizing noise need not be exponential. |
| W12, §5.4 **[MAJOR]** | “the hardware data agree with that limit” | “Most measured folded solution probabilities are statistically consistent with Pu; this does not establish a uniform output distribution.” | Absence of detected difference is not equivalence. |
| W13, §5.5 **[MAJOR]** | “A fit is identifiable if ...” | “We call a fit signal-eligible when at least two scale factors pass the prescribed signal test.” | Prevents confusion with mathematical identifiability. |
| W14, §5.5 **[MINOR]** | “range the noiseless value can take” | “range allowed by the assumed sign of the ideal excess over Pu” | Distinguishes prior/model constraints from physical probability bounds. |
| W15, §6.2 **[MAJOR]** | “falls short of its nominal 95% coverage” | “Includes the exact ideal on fewer than 95% of these selected instance-level fits.” | Reports what was actually measured. |
| W16, §6.4 **[MINOR]** | “Richardson extrapolation is therefore more selective” | “Our reporting rule accepts fewer Richardson fits because it requires four informative points.” | Selectivity is imposed by the rule. |
| W17, §6.5 **[MAJOR]** | “the excess ... of every string is shot noise” | “The ideal distribution is uniform; observed deviations may contain both sampling fluctuations and noise-induced bias.” | Corrects a false inference. |
| W18, §7.1 **[MINOR]** | “detectable but useless for search” | “Detectable in these records, but small compared with the ideal amplification and not shown to improve a cost-normalized search task.” | Avoids an undefined utility judgment. |
| W19, §7.2 **[MAJOR]** | “a persistent defect of the day-2 layout” | “a reproducible performance loss associated with the saved day-2 compiled circuit” | The defective component has not been identified. |
| W20, §7.3 **[MINOR]** | “The clean test is Q3” | “Q3 compares both grids using the same saved circuit within job 3.” | Explains the actual control. |
| W21, §7.3 **[MINOR]** | “on the same counts” | “using shared λ=1 counts and the separately measured folded points for each grid” | The grids cannot share all counts because their λ values differ. |
| W22, §7.4 **[MAJOR]** | “this point is most likely one” | “This isolated threshold crossing is compatible with a false-positive explanation; the present analysis does not establish its posterior probability.” | Expected counts do not imply individual posterior odds. |
| W23, §8.1 **[MAJOR]** | “The signal is lost to two-qubit gates” | “Signal retention declines as compiled two-qubit count increases in these circuits.” | The evidence is associative. |
| W24, §8.2 **[MINOR]** | “measures how much worse than its calibration the device ran” | “Summarizes the mismatch between this calibration-derived model and the observed job.” | The model and calibration measurements are not the same object. |
| W25, §8.3 **[MAJOR]** | “the quantity to extrapolate is a scalar ... not the output distribution” | “For the tested circuits, scalar success-probability extrapolation was more stable than our independent nonlinear bitstring fits.” | Matches the demonstrated scope. |
| W26, §8.3 **[MINOR]** | “folding scales the gate noise but not readout or idling” | “Folding does not directly scale readout noise, and gate-count scaling need not track changes in idle exposure.” | Idle time can change with folded duration. |
| W27, §8.4 **[MAJOR]** | “the first hardware data” | “detailed hardware measurements for this arithmetic Subset Sum implementation” | Removes unestablished priority while preserving contribution. |
| W28, §8.5 **[MINOR]** | “at random on job 2” | “consistent with the uniform-guess success probability on job 2” | Scalar success near Pu does not imply a random or uniform full distribution. |

Recurring edits: place conditions next to claims; replace status words with measured effect sizes; distinguish ideal, noisy-model, hardware and extrapolated probabilities; use “two-qubit” consistently; define one notation for each uncertainty object; and avoid narrative labels such as “the job of record” unless needed. Long instance IDs impede prose flow: define short labels A–D for the main figures and retain full IDs in tables/manifests. Do not silently change the original IDs.

## 9. Figures and tables

The following assesses scientific content and extracted labels/captions. Actual font size, color-blind accessibility, grayscale discrimination, overlapping marks and print legibility could not be checked from page pixels. The author should inspect the final PDF at normal column width and in grayscale; use marker/line differences in addition to color. I do not claim a particular figure has unreadable fonts or inaccessible colors without that inspection.

| Item | Necessity and support | Caption/representation issues and concrete action |
|---|---|---|
| Fig. 1, p.2 | Necessary circuit overview; supports compute–mark–uncompute architecture. | Caption is comparatively self-contained. Explicitly mark the repeated block boundary so initial Hadamards cannot be mistaken as repeated. Add computational bit order and state that the drawn diffuser may differ by an irrelevant global phase. Clarify no additional declared ancillas versus workspace reuse. |
| Fig. 2, p.6 | Resource panel useful; comparison with empirical ZNE boundary is more tentative. | Panel (a) overlays hardware records at different r on one-iteration resource curves; caption admits this, but readers may infer a universal threshold. Separate the empirical strip or label prominently “different circuits/iteration counts; illustrative only.” Panel (b) dual axes need unmistakable line encodings and units; consider a separate depth panel. Panel (c) is a planning-proxy heat map, not measured success. |
| Fig. 3, p.14 | Useful visualization of acceptance and bias; complements Table 3. | Specify denominators for every curve and whether panel (b) includes declined values, accepted fits only, or distinct series for both. Add group counts; tiny n=5/6 planned groups need visible annotation. Acceptance alone should not be read as mitigation success. |
| Fig. 4, p.18 | Necessary calibration-versus-hardware diagnostic. | Name job-1 in-sample α explicitly, as the caption does; keep this in the legend too. Add intervals where meaningful, identify negative retained signal, and state if the y-range clips any values. Overlaying the large fake-marrakesh ensemble should not imply the same calibration/device as the hardware. Consider separate panels for ensemble trend and matched hardware forecasts. |
| Fig. 5, p.20 | Necessary and intuitive iteration comparison. | Put instance labels, n, M and r convention in panel titles. Define whether “Ideal” dots are sampled or exact here and explain 10000 versus 8192 shots and fake-marrakesh versus execution-calibration model values. Distinguish a declined ZNE point from a fitted one. |
| Fig. 6, p.24 | Useful for acceptance versus pathology but overlaps Table 5. | Keep as compact diagnostic or move table detail to appendix. Show both unbounded Mitiq and a fair bounded/gated comparator if making a method comparison. Arrowheads for omitted values are good; all truncated intervals need numerical endpoints available nearby. Long IDs should be shortened in plotting labels. |
| Fig. 7, p.25 | Strong null-control diagnostic; makes collapse visible. | Caption correctly identifies grids, noise model, sample sizes and diagonal. Differentiate coincident points and point-mass ceilings, and add a shared-rate/linear control. It supports failure of the implemented estimator, not general distribution-mitigation impossibility. |
| Table 1, p.4 | Necessary resource definitions and validation summary. | Separate emitted operations, synthesis reference, and compiled counts visually. Explain why extra H and MCZ rows coexist; label upper-bound statements as grid-specific and include number of paired cases. Derive or qualify g(w). |
| Table 2, p.12 | Necessary provenance and cost information. | Good inclusion of dates, IDs, shots, twirling and commits. Add backend version/native gate set, calibration timestamps and a pointer to execution order/options. Explain whether quoted QPU time includes the probe, which is listed only in prose. |
| Table 3, p.14 | Necessary acceptance denominators and recoveries. | Keep fallback columns. Make signal cohort weighting explicit and clarify whether R medians use clipped reported estimates. Add fixed-total-budget controls elsewhere rather than expanding this already wide table. |
| Table 4, p.16 | Essential: documents systematic bias in accepted fits. | Rename coverage as ideal-inclusion fraction unless repeated-sampling analysis is added. Print counts in numerator/denominator, not rounded percentages alone. Clearly distinguish raw point estimates and unclipped intervals from reported clipped estimates. |
| Table 5, p.19 | Valuable full job-1 summary but too detailed for easy reading. | Define every status and dagger; M=0 success is zero by definition and does not validate output quality. Add a flag directing readers to TV null diagnostics. Full data can move to Appendix D while a concise main table retains representative records. |
| Table 6, p.22 | Necessary comparison illustrating the job-1/job-2 confounding. | Keep explicit dates, shot counts and changed two-qubit counts. Add the unmitigated Psol/interval or provide an immediate pointer; “Kept” alone obscures magnitude. Mark forecasts as genuinely prospective but publicly deposited later. |
| Table 7, p.23 | Essential same-job grid evidence and uncertainty comparisons. | Print unclipped point/interval in supplement, exact shared-PUB relations, and the prediction formula. Distinguish interval-width proxy from bootstrap SD. The 4.578 uncertainty is useful evidence of instability and must not be obscured by reporting λ=1. |
| Table A1, p.30 | Necessary population accounting. | Define summary statistics and column units, report sample count zero plainly, place under Appendix A, and make payload/hash resolution reproducible. Mean b is not the width of an actual circuit. |

The highest-value new figure would show raw Psol(λ) points, fitted curves, residuals and zero-noise estimates for four representative cases: accepted/accurate, accepted/biased, rejected/flat and null/distribution collapse. A second figure can show RMSE versus acceptance at equal total shots across estimators. These would support the central contribution more directly than another gate-count plot.

## 10. References

Primary sources checked during this review are listed below so the author can verify the comparison independently. The list is a review resource, not a demand to cite every item. Publication metadata should be updated to the version actually used.

| ID | Verified source | Relevance and action |
|---|---|---|
| R1 | Angelo Benoit, Sam Schwartz and Ron K. Cytron, *Optimization of a Quantum Subset Sum Oracle*, arXiv:2410.01775 (2024), [primary full text](https://arxiv.org/html/2410.01775v1). | Closest Subset Sum resource comparison. Their §V gives emulator/resource experiments; introduction and conclusion explicitly mention noisy IBM hardware deployment. Do not claim they never considered hardware. Distinguish detailed published datasets from qualitative mentions. |
| R2 | Kecheng Liu and Zhenyu Cai, *Quantum Error Mitigation for Sampling Algorithms*, arXiv:2502.11285, [primary full text](https://arxiv.org/html/2502.11285v1). | Establishes distribution estimation/sampling through QEM; its linear framework differs from this paper’s independent nonlinear exponential fits. Cite when stating the scope of the negative result. |
| R3 | Tihomir G. Tenev, Nayden P. Nedev and Nikolay V. Vitanov, *Improvement of performance of Grover’s algorithm on three generations of Heron family IBM QPUs without and with topological dynamical decoupling*, arXiv:2604.23228 (2026), [primary full text](https://arxiv.org/html/2604.23228v1). | Earlier Heron Grover experiments and iteration comparisons; the present work’s distinction is its arithmetic workload and diagnostics. Fill complete title/authors/identifier in bibliography. |
| R4 | Andriy Miranskyy, Adam Sorrenti, Jasmine Thind and Claude Gravel, *Improving Zero-Noise Extrapolation via Physically Bounded Models*, arXiv:2604.24475 (2026), [primary full text](https://arxiv.org/html/2604.24475v1). | Bounded fitting is a direct control for the present tail examples. Clipping after fitting differs from constraining during fitting; compare, do not treat them as interchangeable. |
| R5 | Monsef Hamitouche, Faicel Hnaien and Djamel Eddine Menacer, *Towards a Quantum Resolution of the Knapsack Problem*, in the QCSOP25 workshop proceedings, [primary proceedings PDF](https://www.cs.auckland.ac.nz/research/groups/CDMTCS/researchreports/view-publication.php?selected-id=904), printed pp.1–15 of the contribution. | Explicit Draper/QFT arithmetic within Grover-based knapsack oracles; simulation rather than a verified hardware-data precedent. Establishes that the combination alone is not new. The proceedings’ cover/date metadata are inconsistent; verify final bibliographic date before citing. Do not copy its unsupported resource claims as facts. |
| R6 | Michel Boyer, Gilles Brassard, Peter Høyer and Alain Tapp, *Tight bounds on quantum searching*, arXiv:quant-ph/9605034; Fortschritte der Physik 46, 493–506 (1998), [primary record](https://arxiv.org/abs/quant-ph/9605034). | Appropriate source for success versus iterations, multiple marked states and unknown M. Replaces unresolved §3.3 citation. |
| R7 | Ritajit Majumdar, Pedro Rivero, Friederike Metz, Areeq Hasan and Derek S. Wang, *Best practices for quantum error mitigation with digital zero-noise extrapolation*, arXiv:2307.05203 (2023), [primary record](https://arxiv.org/abs/2307.05203). | Relevant methodological context for folding, model choice and workflow. Bibliographic record verified; full text was not retrievable here, so specific recommendations from it were not assumed. |
| R8 | Qiskit Aer, [NoiseModel official documentation](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.noise.NoiseModel.html), especially `from_backend`. | Documents the composite model; current web page is for a newer release than 0.17.2. Cite pinned-version source or documentation for the actual implementation. |

Additional novelty leads **to verify**, not established counterexamples: *A quantum algorithm for solving 0-1 Knapsack problems*, arXiv:2310.06623 / DOI [10.1038/s41534-025-01097-8](https://doi.org/10.1038/s41534-025-01097-8), has a primary search record reporting QFT arithmetic and amplitude amplification; full text was inaccessible in this review. A search also surfaced *The Cost of a Real Grover Oracle: Minecraft Seed Search from Software to Quantum Hardware*, purported arXiv:2610.33139. The primary arXiv page could not be accessed, so its existence/content and hardware scope must be verified before citing; I do not use it to establish priority or invalidate the manuscript’s claim.

Specific bibliography fixes:

1. **[MAJOR, M2]** §8.4 cannot establish novelty using only abbreviated citations [8]–[11]. Add complete metadata and compare precise claims, not titles.
2. **[MINOR, m14]** Resolve `[?]` for Grover probability, SABRE, simplex projection, Aer, and Sampler. SABRE and software/runtime documentation serve different roles; cite both where needed. Exact missing SABRE/simplex identifiers are **to verify** rather than guessed here.
3. **[MINOR, m15]** Reference [4] contains “IEEE, ???” and duplicated DOI/URL forms. Remove the placeholder and use the journal’s consistent bibliography style.
4. **[MINOR, m16]** References [8]–[11] lack initials, identifiers, venues or full titles. Populate real records and check publication status.
5. **[MINOR, m17]** Bellman’s general dynamic-programming paper is legitimate historical context but does not specify this generator’s recurrence. Give the actual recurrence, signed indexing and target counting method.
6. **[MINOR, m18]** Eq. (3)’s Qiskit synthesis behavior needs an implementation/source reference and version, not merely a generic Qiskit citation. The same applies to Mitiq’s flooring/log fitting: point to the pinned implementation and distinguish configured behavior from all Mitiq estimators.
7. **[MINOR, m19]** Add a standard classical Subset Sum complexity/algorithm reference if the introduction discusses speedup or hardness; do not infer superiority over all classical methods from comparison with uniform guessing.

No obvious citation padding can be established from the short current bibliography. It is incomplete rather than excessive. The most serious citation problem is the unsupported scope of priority and distribution-mitigation claims.

## 11. Strengths

1. **Explicit adverse results.** §§6.2/7.3 and Table 4 disclose substantial accepted-fit bias and poor ideal inclusion, rather than presenting only successful extrapolations. This should become central to the contribution.
2. **Useful null controls.** Infeasible instances give an exactly uniform ideal output, and the half-marked instance gives a separate uniform-output control despite having solutions. Together they expose distribution-estimator behavior that success probability alone cannot reveal.
3. **Saved-circuit and same-job comparisons.** Job 3 reuses earlier compiled circuits, and Q3 compares grids without changing circuit layout or job. That is materially stronger evidence than a cross-day plot alone.
4. **Separation of logical and compiled resources.** Table 1 recognizes both synthesis savings and backend compilation overhead, and explicitly states that identity rotations are counted logically. Preserve this transparency while tightening the labels.
5. **Honest cohort selection.** §5.1 admits shallow-instance selection and degeneracies. Keeping that disclosure allows a legitimate best-depth case study without disguising it as representative performance.
6. **Prospective tests that can fail.** The described pre-registration and negative transfer verdicts are valuable safeguards against fitting a device story after the fact. Publish the complete artifacts so readers can assess this strength.

## 12. Major issues

1. **M1 — Incomplete submission artifact. [FATAL]** Problem: p.1, §§1–2/9, Declarations and Appendices B–H are placeholders or empty. Why it matters: motivation, novelty, key evidence and reproducibility cannot be evaluated as a completed journal submission. Fix: finish all framing sections, supply the referenced appendices, resolve TODOs and compile a complete clean PDF. Effort: **3–7 days writing/assembly**, longer if missing evidence must be reconstructed; no new hardware intrinsically required.

2. **M2 — Contribution and priority are not established. [MAJOR]** Problem: §8.4 claims first hardware data, while background/introduction are empty and earlier Subset Sum work mentions IBM runs. Why it matters: a known algorithm plus an unsupported priority sentence is a weak acceptance case. Fix: compare R1–R5 in a concrete table; distinguish detailed quantitative evidence from prior qualitative attempts; remove or narrowly qualify firstness. Lead with the controlled empirical benchmark and failed predictions. Effort: **1–2 days literature verification and rewriting**.

3. **M3 — Signal eligibility is presented too much like estimator reliability. [MAJOR]** Problem: §§5.5/6.3 call fits identifiable/resolved based only on pointwise tests; accepted fits can be biased or exceed 1. Why it matters: the proposed workflow lacks a demonstrated decision-quality guarantee. Fix: rename/qualify the operational statuses, add profile/conditioning and fit adequacy diagnostics, test cmax sensitivity, and plot error versus acceptance for strict/relaxed/raw/bounded variants on held-out simulations. Effort: **3–6 days new offline analysis**, no necessary hardware.

4. **M4 — Confidence statements lack appropriate calibration. [MAJOR]** Problem: §§5.4/6.2, Table 4 and hardware tables use nominal 95% intervals despite bias, nonlinear boundaries and data-dependent acceptance. Why it matters: apparent precision can support false scientific conclusions. Fix: repeated count-dataset simulation under exact and misspecified models; conditional and unconditional inclusion, bias and RMSE; use explicitly conditional shot-noise intervals unless calibrated for the ideal target. Effort: **3–7 days simulation/statistical analysis**.

5. **M5 — Distribution conclusion exceeds the tested estimator. [MAJOR]** Problem: §8.3 recommends scalar rather than distribution extrapolation using ungated independent nonlinear fits as the counterexample. Why it matters: this is a central claim and omits stable competing formulations. Fix: qualify the conclusion and add shared-weight linear/Richardson and shared-rate constrained distribution controls on existing counts. Separate genuine noisy nonuniformity from shot noise in M=0. Effort: **3–5 days new offline estimator analysis**.

6. **M6 — Encoding domain and optional guard cost need correction. [MAJOR]** Problem: §3.2 implies arbitrary-target protection and the benchmark retains a bit unnecessary for every tested target. Why it matters: correctness scope and the main resource interpretation are affected. Fix: explicit target range check and no-alias proof; explain signed complement equivalence; report minimal-width resource/performance ablation. Effort: **1–3 days proof and offline compilation**, optional focused hardware comparison.

7. **M7 — Empirical synthesis is used as asymptotic theory. [MAJOR]** Problem: §§4.1–4.3 mix emitted operations, measured g(w), and routed cost, then assert asymptotic dominance. Why it matters: a central resource result is not established at its stated generality. Fix: identify representations and synthesis algorithm, derive g(w) from pinned source or state the asymptotic result conditionally; isolate routing with a matched reference and list sweep cells. Effort: **2–4 days code/source analysis and rewriting**.

8. **M8 — α-model construction and predictive uncertainty are underspecified. [MAJOR]** Problem: §5.8 gives a verbal scaling rule for unlike error quantities; finite-shot interpolation and heuristic interval widening are not fully justified. Why it matters: the headline 3.18 factor cannot be reproduced or physically interpreted. Fix: define parameter transformation, clipping, readout matrices and thermal handling; validate interpolation; propagate model/simulator uncertainty into forecasts; keep α job-specific. Effort: **2–5 days analysis/documentation**, no necessary hardware.

9. **M9 — Pre-registration evidence and key rules are missing. [MAJOR]** Problem: §§5.9/7.2–7.3 use Q1–Q9 verdicts without the full protocol or Q4a formula; same-baseline covariance is not described. Why it matters: prospective validation is a main strength that readers cannot audit. Fix: supply immutable timestamped manifest, rules, hashes and complete scorecard; retain original verdicts; use paired resampling for shared counts and uncertainty-width comparisons. Effort: **1–3 days artifact assembly and reanalysis**.

10. **M10 — Selection and cost normalization limit interpretation. [MAJOR]** Problem: §§5.1/6–7 compare deliberately shallow, tiny-weight cohorts and per-scale shots without enough total-budget controls. Why it matters: accepted-fit counts or tiny success gains can appear more useful/general than demonstrated. Fix: explicit conditioned generator, paired/common cohorts, total-shot/time baselines, dynamic-programming context and scoped language. Effort: **2–4 days offline analysis and writing**.

11. **M11 — Hardware uncertainty may omit randomization-level variability. [MAJOR]** Problem: §§5.2/5.9 pool shots from 32 twirling randomizations; a multinomial bootstrap assumes more independence than may hold for protocol-level uncertainty. Why it matters: z tests and extrapolation intervals can be too narrow. Fix: inspect randomization/PUB repeats, use hierarchical resampling where available, or label conditional inference and repeat key PUBs if necessary. Effort: **1–3 days with existing granular data; several days and one small hardware job if absent**.

12. **M12 — Effective folding changes and simulation matching are not fully established. [MAJOR]** Problem: §§5.3/5.8 and Fig.5 use two-qubit scale, one fixed seed and multiple simulation datasets; twirling/translation/delay exposure are not quantified. Why it matters: smooth scalar noise scaling and hardware/model comparison may be confounded. Fix: gate/duration tables, ideal equivalence checks, several offline fold seeds, explicit twirling simulation policy and exact dataset provenance. Effort: **2–4 days compilation/simulation**.

13. **M13 — Causal hardware interpretations exceed controls. [MAJOR]** Problem: §§7.2/8.1–8.2 attribute signal loss to two-qubit gates, diagnose a layout defect and compare α with layer benchmarks as physical explanations. Why it matters: observational associations are not noise-mechanism identification. Fix: rewrite as associations; add component-noise ablations and comparable error definitions if retaining mechanistic conclusions. Effort: **1 day rewriting or 3–5 days offline ablation**; further hardware only if making a strong defect diagnosis.

14. **M14 — The false-positive argument is statistically invalid. [MAJOR]** Problem: §7.4 infers an isolated z=2.8 point is probably false from an expected count at z≥2. Why it matters: a quantitative statistical argument is used to dismiss evidence without supporting posterior odds. Fix: report the threshold-crossing expectation without individual probability language; if desired, compute an explicit familywise test and distinguish model misfit from null signal. Effort: **a few hours analysis/rewrite**.

15. **M15 — Model comparison and Mitiq benchmarking need matched controls. [MAJOR]** Problem: §§6.4/6.6/7.4 compare different accepted cohorts, folding pipelines and constraints. Why it matters: superiority can come from the comparison setup. Fix: common cohorts and counts, same gates/constraints, intercept bounds versus post-fit clipping, accepted/all-case risk, and separate fitting-code cross-check from mitigation-method evaluation. Effort: **2–4 days offline analysis**.

16. **M16 — Reproducibility claim is not yet independently checkable. [MAJOR]** Problem: Declarations promise regeneration of all numbers, but the linked evidence could not be accessed here and the PDF omits essential appendices. Why it matters: code availability is not equivalent to demonstrated reproducibility. Fix: validate archive access with a fresh reader session; run regeneration in a clean pinned environment; include provenance and exact commands/checksums. Effort: **1–3 days validation/packaging** if records are complete.

These estimates overlap: a well-designed common offline benchmark can resolve M3–M5, M10 and M15 together. They should not be added as independent calendar commitments. The core manuscript can improve substantially without new large hardware experiments.

## 13. Minor issues and nits

1. **m1 [MINOR], §§4–5/A1:** reserve g(w) for synthesis cost; rename the negative-item count.
2. **m2 [MINOR], §4.1/Table1:** use a nonzero-item symbol rather than n+.
3. **m3 [MINOR], §4.1 after Eq.(3):** qualify “depends on (n,b) alone” by n+=n.
4. **m4 [MINOR], Eq.(3) validation sentence:** distinguish total width from control count.
5. **m5 [MINOR], §4.1:** enumerate the 36 cells and explain omitted range combinations.
6. **m6 [MINOR], §4.3:** distinguish 432 selected compilations from the 32-seed invocations per selected result.
7. **m7 [MINOR], §§5.1/5.9:** state seed-selection objective, instance-ranking objective and tie-break order separately.
8. **m8 [MINOR], §5.4/Table7:** rename interval-width/3.92 or report actual bootstrap SD; use exact unrounded values for ratios.
9. **m9 [MINOR], Fig.3(b):** align legend labels with plotted cohorts and caption.
10. **m10 [MINOR], A1:** define all aggregation statistics and place the table under Appendix A.
11. **m11 [MINOR], §§5–7:** define ISA, PUB, dof, L1/L2, Prep and all SE conventions at first use.
12. **m12 [MINOR], §§5.4/7.4:** state rate-cap formulas as limiting approximations unless exact to the reported precision for that dataset.
13. **m13 [MINOR], §5.5:** call `[Pu,1]` an ideal-side/model bound; reserve “physical probability range” for `[0,1]`.
14. **m14 [MINOR], throughout:** resolve every `[?]` citation.
15. **m15 [NIT], reference [4]:** remove “???” and duplicate DOI formatting.
16. **m16 [MINOR], references [8]–[11]:** add complete authors, titles, versions and persistent identifiers.
17. **m17 [MINOR], §5.1:** print the signed dynamic-programming recurrence and indexing conventions, not only a historical citation.
18. **m18 [MINOR], §§4.1/5.7:** cite pinned synthesis/fitting implementations and configuration.
19. **m19 [MINOR], future Introduction:** distinguish Grover query improvement over exhaustive unstructured search from a comparison with the best classical Subset Sum algorithms.
20. **m20 [MINOR], §5.3:** specify rounding ties for m and how “one from the middle” is chosen by the planner; these details affect reproducibility.
21. **m21 [MINOR], §5.6:** define zero-total clipping, unseen-string treatment, optimization ties and failed-fit handling.
22. **m22 [MINOR], Eq.(11):** define treatment of P1=Pideal and near-zero denominators; avoid unstable R summaries if such cases occur.
23. **m23 [MINOR], §5.2:** clarify that Fcl=1 and H=0 characterize equality; neither metric is a quantum-state fidelity measurement. If unused, move them to supplementary definitions.
24. **m24 [NIT], §4.4 and prose:** replace “Methods uses” with “Section 5 uses”; use “identified” and “identifiable” consistently or adopt the new operational label.
25. **m25 [MINOR], §8.5:** “third level,” “6% loss,” and the two truncation instances must be defined; give absolute/relative success changes and individual gate counts.

## 14. Roadmap to acceptance

### Must do before submission

1. **Complete the actual article (M1).** Write title, abstract, motivation/gap/contributions, related work and conclusion; supply all referenced appendices and declarations. Build a citation/TODO audit into the final compilation check.
2. **Reframe the contribution honestly (M2/M5/M13).** Use an empirical research question: how do resource costs and retained signal constrain ZNE for this arithmetic workload, and how well do calibration-derived forecasts transfer? Remove unestablished priority, general prohibitions on distribution mitigation, and causal hardware diagnoses.
3. **Validate estimator risk with existing circuits (M3–M5/M15).** Select a stratified subset spanning n, M, width and accepted/rejected status. Obtain high-precision noisy probabilities, generate repeated independent counts, and compare strict/relaxed/raw/bounded scalar fits and stable distribution controls. Report paired error, RMSE, acceptance, interval inclusion, out-of-range values and cap sensitivity at equal total shots. Use held-out instances for assessing any revised rule.
4. **Correct uncertainty and preserve pre-registration (M4/M9/M11/M14).** Explicitly label conditional shot-noise intervals; assess randomization clustering; resample shared baselines jointly; publish Q1–Q9 with exact timestamps/rules. Retain original scores and label all improvements exploratory. Remove the unsupported “most likely false point” argument.
5. **Make correctness/resource scope exact (M6/M7).** Add no-alias proof, endianness and target validation. Derive or qualify synthesis asymptotics, distinguish compilation from routing, and print the no-guard comparison for the actual benchmark circuits.
6. **Make the noise model reproducible (M8/M12/M16).** State exactly what α scales, which durations/delays/twirling are modeled, and how predictive errors are propagated. Verify public archive accessibility and clean-environment figure/table regeneration.

### Should do

1. **Add a matched-budget primary comparison.** Spend the same total shots on unfolded sampling as on each ZNE grid. Evaluate accuracy of estimated success probability, and separately any claimed ability to return valid candidate strings. A scalar estimate does not itself supply mitigated samples.
2. **Add a joint distribution baseline.** Fit a shared-rate simplex model or apply shared linear weights, using the same observed counts. This modest computational addition would sharply improve the scientific value: it determines whether catastrophic collapse is inherent to the workload or avoidable by estimator design.
3. **Display the underlying extrapolation curves.** Plot four representative P(λ) series and residuals, including the accepted-but-biased job-3 result. The reader should see why status and accuracy differ.
4. **Clarify family and selection dependence.** Supply generator pseudocode, a hardware instance list with a/T/b/M/r, empirical b distributions and stratum-weighted summaries. Keep large-amplitude hard-instance and classical complexity claims outside this tiny-weight benchmark.
5. **Strengthen model diagnostics offline.** Compare gate/relaxation/readout components, multiple folding seeds and a few high-statistics α fits. State what these controls explain without claiming device-wide causal identification.
6. **If a small hardware follow-up is affordable, target uncertainty rather than scale.** Repeat one accurate accepted case, one accepted-biased case and the same-circuit grid pair across independent twirling ensembles; retain exact circuits and interleave conditions. This is more informative for the current claim than adding a deeper instance expected to be random.

### Nice to have

1. A second processor or later-day replication, explicitly prospective.
2. Hardware validation of no-guard and truncated-rotation variants after proving ideal behavior.
3. A fixed-candidate, independently evaluated scalar method that avoids knowing M; use a discovery/evaluation split to avoid selecting and testing candidate strings on the same counts.
4. A direct marked-state toy oracle control to quantify the hardware cost of arithmetic relative to an otherwise equivalent Grover loop.
5. A public one-command report generator with an automatically produced provenance table mapping every manuscript number to its source records.

**Publishable reframing.** A defensible paper would be “a reproducible case study of mitigation reliability in arithmetic Grover circuits,” with resource counts and hardware observations as evidence, rather than “a new Subset Sum algorithm” or “a general solution to ZNE for sampling.” It can remain publishable with mostly negative mitigation results if it isolates their mechanism, includes a fair baseline and gives readers a validated way to recognize the limitation. The highest-value modest addition is the repeated-sampling, shared-rate/bounded-control analysis: it turns an anecdote about bad fits into a transferable characterization of estimator failure and abstention.

## 15. Recommendation

**Reject as submitted today.** This recommendation is driven first by the incomplete submission artifact and then by unsupported generality of the estimator/reliability claims. It is not a judgment that small hardware experiments or negative mitigation results are intrinsically unsuitable for QIP. Once the missing sections are supplied, the scientific core would still require **major revision** for the reasons above; a completed, controlled benchmark could be suitable.

**Confidence: high** that the attached PDF is not ready for submission; **medium** on the ultimate technical acceptance prospects. The logical construction, printed count checks and analytic Grover values appear sound within their stated benchmark domain, and the adverse results are informative. Confidence is limited by unavailable raw-record execution, unverified archive/registration access and lack of a pixel-level figure review.

The three changes most likely to improve the decision are:

1. Complete the manuscript and establish its incremental experimental contribution against the actual closest literature.
2. Validate the reporting rule, interval behavior and distribution comparison with repeated sampling, matched budgets and stable constrained/shared-parameter baselines.
3. Supply the exact noise-model, folding and pre-registration artifacts, and replace broad causal/general statements with claims the data directly support.

**Most likely substantive objection from a real QIP referee:** “This is a known Grover/arithmetic construction on exceptionally small selected instances; why are the mitigation failures more than consequences of an unstable estimator and an inaccurate backend noise model?” The answer must be the controlled comparison and reproducible characterization, not a stronger priority claim. An editor would additionally object immediately to the unfinished abstract, introduction, conclusion and appendices.

## 16. Confidential note to the editor

The attached version is not a complete submission and should not enter external review in its present state. Its potentially suitable contribution is a careful empirical characterization of arithmetic-oracle Grover experiments and mitigation failure, including prospective tests that fail; I do not see an established new algorithm or general mitigation theorem. I would be open to a substantially completed and reframed manuscript if the estimator comparisons, uncertainty validation and underlying artifacts are made auditable. The main risk is presenting implementation-induced instability as a general conclusion about sampling error mitigation.
