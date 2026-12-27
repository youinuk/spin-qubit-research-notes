# Spin Qubit Research Notes

Physics, numerical methods, and reproducible research in semiconductor spin qubits.

Korean explanations with English technical terms and code. Learn the physics, derive the equations, run the educational examples, then examine the scope and limits of the research claims.

**Scope and status:** An independent, evolving research and educational resource. Manuscript-specific results are identified as reported draft results, not peer-reviewed findings. Educational scripts and plots are not full research reproductions. Third-party materials remain subject to their original rights.

## Start here

- New to spin qubits? [Standard theory notes](https://github.com/youinuk/si-spin-qubit-notes), then [A-1](background/A1_research_overview.md) and [A-2](background/A2_modeling_inference_validation.md).
- Quick review: [Transport phase](transport-phase/review/01_spin_phase.md) → [Ramsey and wrapping](transport-phase/review/02_ramsey_wrapping.md) → [Calibration and initialization](transport-phase/review/03_constraints_initialization.md).
- Valley physics: [Silicon valley](spin-valley/review/01_silicon_valley.md) → [Four-level system](spin-valley/review/02_spin_valley_4level.md) → [Model limitations](spin-valley/review/03_results_and_limitations.md) → Part D.
- Computational examples: follow each unit's run link. Educational results, manuscript-reported values, independent reproduction, and experimental validation are distinct evidence levels.

## Part A — Scientific background

- [A-1 Research motivation and scientific problems](background/A1_research_overview.md)
- [A-2 Modeling, inference and validation](background/A2_modeling_inference_validation.md)
- [A-3 Connecting simulation and experiment](background/A3_experimental_transition.md)

## Part B — Transport-phase calibration

- [B-1 Larmor precession and transport phase](transport-phase/B1_larmor_phase.md)
- [B-2 Ramsey interferometry and measurement model](transport-phase/B2_ramsey_measurement.md)
- [B-3 Phase wrapping and integer ambiguity](transport-phase/B3_phase_wrapping.md)
- [B-4 Identifiability and response-space projection](transport-phase/B4_identifiability.md)
- [B-5 Beam search and anchor-aware initialization](transport-phase/B5_beam_search.md)
- [B-6 Likelihood and optimization](transport-phase/B6_likelihood_optimization.md)
- [B-7 Results and limitations](transport-phase/B7_results_limitations.md)

[Run all educational examples](transport-phase/code/RUN.md) · [Verification](transport-phase/code/VERIFICATION.md) · [Provenance](transport-phase/code/provenance.csv) · [Reduced review implementation](transport-phase/review/reconstruction/RUN.md).

### Workflow and implementation review (Round 2)

- [R2-1 Workflow, forward phase and Ramsey counts](transport-phase/review/round2/r2_01_workflow_routes_observation.md)
- [R2-2 Nuisance fitting, branch search and initialization](transport-phase/review/round2/r2_02_nuisance_beam_b3d_b3t.md)
- R2-3 Anchor-aware implementation, validation/refit and one-seed walkthrough (planned).

[Run and regenerate](transport-phase/review/round2/RUN.md) · [Technical review and verification](transport-phase/review/round2/VERIFICATION.md).

## Part C — Spin–valley physics

Available review notes: [Silicon valleys](spin-valley/review/01_silicon_valley.md), [Four-level Hamiltonian](spin-valley/review/02_spin_valley_4level.md), [Results and limitations](spin-valley/review/03_results_and_limitations.md).

Planned detailed units: C-1 valleys and intervalley coupling; C-2 valley phase and nonadiabatic transitions; C-3 spin–orbit and spin–valley coupling; C-4 micromagnets and gradients; C-5 four-level propagation; C-6 charge noise and filter functions; C-7 statistics; C-8 model limitations.

Related public research: [spin-valley_model](https://github.com/youinuk/spin-valley_model).

## Part D — Valley-landscape inference

- [D-1 Complex intervalley coupling](valley-inference/D1_complex_valley_coupling.md)
- [D-2 g-factor and valley phase](valley-inference/D2_g_factor.md)
- [D-3 Global symmetry and local reflection](valley-inference/D3_global_symmetry.md) · [Run examples](valley-inference/code/d3/RUN.md)
- [D-4 Gaussian processes and covariance](valley-inference/D4_gaussian_process.md) · [Run examples](valley-inference/code/d4/RUN.md)
- [D-5 Inverse problems and MAP estimation](valley-inference/D5_inverse_problem_map.md) · [Run examples](valley-inference/code/d5/RUN.md)
- [D-6 Beam search and multimodal inference](valley-inference/D6_beam_search_multimodal.md) · [Run examples](valley-inference/code/d6/RUN.md)
- [D-7 Hessian and constrained Laplace approximation](valley-inference/D7_constrained_laplace.md) · [Run examples](valley-inference/code/d7/RUN.md)
- D-8 Valley dynamics and posterior propagation (next)
- D-9 Implementation, verification and limitations

## Part E — Computational methods

Planned: E-1 scientific Python/JAX; E-2 numerical methods and optimization; E-3 verification and reproducibility; E-4 AI-assisted scientific computing.

## Part F — Experimental physics

Planned: F-1 quantum dots and charge stability; F-2 dilution refrigerators and measurement; F-3 spin initialization and readout; F-4 ESR/EDSR and coherence; F-5 reflectometry; F-6 coherent shuttling.

## Editorial and reproduction standards

See [AGENTS](AGENTS.md) and [CURRENT_STATE](CURRENT_STATE.md). Technical expressions use the locally stated basis, sign conventions and units. The individual note, its provenance and test logs govern evidence claims; CI does not constitute peer review or scientific validation of an entire research model.
