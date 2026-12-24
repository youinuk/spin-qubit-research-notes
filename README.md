# Spin Qubit Research Notes

Physics, numerical methods, and reproducible research in semiconductor spin qubits. Korean explanations with English technical terminology, equations, executable examples and exercises.

**Release status:** private editorial review. Scientific content is being checked for publication rights, source accuracy and reproducibility.

Standard theory: [Silicon Quantum Dot Spin Qubit Notes](https://github.com/youinuk/si-spin-qubit-notes).

## Part A. Background

- A-1 Scientific problems and motivation
- A-2 Modeling, inference and validation
- A-3 Connecting simulation and experiment

## Part B. Transport-phase calibration

B-1 Larmor phase; B-2 Ramsey measurement; B-3 phase wrapping; B-4 identifiability; B-5 beam search and anchor-aware initialization; B-6 likelihood and optimization; B-7 results and limitations.

## Part C. Spin–valley physics

C-1 valleys and intervalley coupling; C-2 phase and nonadiabatic transitions; C-3 spin–orbit and spin–valley coupling; C-4 micromagnets; C-5 four-level propagation; C-6 charge noise and filter functions; C-7 statistical comparisons; C-8 model limitations.

## Part D. Valley-landscape inference

D-1 complex intervalley coupling; D-2 g-factor and valley phase; D-3 global symmetry and local reflection; D-4 Gaussian process and covariance; D-5 inverse problems and MAP; D-6 beam search and multimodal inference; D-7 Hessian and constrained Laplace; D-8 dynamics and posterior propagation; D-9 implementation and limitations.

## Part E. Computational methods

E-1 scientific Python/JAX; E-2 numerical methods and optimization; E-3 verification and reproducibility; E-4 AI-assisted scientific computing.

## Part F. Experimental physics

F-1 quantum dots and charge stability; F-2 dilution refrigerators; F-3 spin initialization and readout; F-4 ESR/EDSR and coherence; F-5 reflectometry; F-6 coherent shuttling.

## Available notes

- [A1 research overview](background/A1_research_overview.md)
- [A2 modeling inference validation](background/A2_modeling_inference_validation.md)
- [A3 experimental transition](background/A3_experimental_transition.md)
- [01 silicon valley](spin-valley/review/01_silicon_valley.md)
- [02 spin valley 4level](spin-valley/review/02_spin_valley_4level.md)
- [03 results and limitations](spin-valley/review/03_results_and_limitations.md)
- [B1 larmor phase](transport-phase/B1_larmor_phase.md)
- [B2 ramsey measurement](transport-phase/B2_ramsey_measurement.md)
- [B3 phase wrapping](transport-phase/B3_phase_wrapping.md)
- [B4 identifiability](transport-phase/B4_identifiability.md)
- [B5 beam search](transport-phase/B5_beam_search.md)
- [B6 likelihood optimization](transport-phase/B6_likelihood_optimization.md)
- [B7 results limitations](transport-phase/B7_results_limitations.md)
- [01 spin phase](transport-phase/review/01_spin_phase.md)
- [02 ramsey wrapping](transport-phase/review/02_ramsey_wrapping.md)
- [03 constraints initialization](transport-phase/review/03_constraints_initialization.md)
- [D1 complex valley coupling](valley-inference/D1_complex_valley_coupling.md)
- [D2 g factor](valley-inference/D2_g_factor.md)

**Code:** [execution](transport-phase/code/RUN.md), [verification](transport-phase/code/VERIFICATION.md), [provenance](transport-phase/code/provenance.csv), [review reconstruction](transport-phase/review/reconstruction/RUN.md).

Root [AGENTS](AGENTS.md) and [CURRENT_STATE](CURRENT_STATE.md) govern the documentation. The notes are a living research resource.
