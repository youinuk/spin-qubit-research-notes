# D-7 verification

The educational code checks the analytic exact Hessian against finite differences of the analytic gradient, conjugation, interior Gaussian mass, indefinite Hessian rejection, stable one-sided integration, large-slope limits, coupled 2D integration and stable log-mass normalization. [Numeric outputs](outputs/D7_examples.json) · [Test log](outputs/tests.txt) · [Environment and SVG hashes](outputs/verification.json).

The one-boundary formula assumes PD curvature and a local half-space with unrestricted other coordinates. The multiple-strong-active leading asymptotic is explained in the note, not implemented as a reproduction of the registered research routine. No original solver, certification threshold, empirical coverage or posterior catalog was rerun.