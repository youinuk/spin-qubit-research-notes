# D-5 verification

The independent educational calculation tests Gaussian completion of the square, analytic gradients against central differences, conjugation invariance, fixed magnitude, grid/scalar agreement, projected-gradient residual and objective improvement, and first-order boundary conditions. [Actual output](outputs/D5_examples.json) · [Test log](outputs/tests.txt) · [Environment and SVG hashes](outputs/verification.json).

Grid and multistart profiling do not certify a global continuous optimum. No frozen research solver, manuscript outcome, posterior catalog or experimental likelihood has been independently reproduced.

## Executed checks

The D-5 build run 51514095804 succeeded (7/7 tests; two SVGs passed XML and repeated-generation hash checks). The projected-gradient residuals were 1.73e-7 and 1.95e-7, within the 1e-6 test threshold, not the more stringent internal early-stop tolerance of 1e-9. A separate local SciPy L-BFGS-B calculation gave energies 2.3843480860216304 and 9.685605813455135. No original research solver was executed. The educational gradient loop can reach its iteration limit; do not treat this example as an efficient production solver.
