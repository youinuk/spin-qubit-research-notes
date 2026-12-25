# D-7 verification

The educational code checks the analytic exact Hessian against finite differences of the analytic gradient, conjugation, interior Gaussian mass, indefinite Hessian rejection, stable one-sided integration, large-slope limits, coupled 2D integration and stable log-mass normalization. [Numeric outputs](outputs/D7_examples.json) · [Test log](outputs/tests.txt) · [Environment and SVG hashes](outputs/verification.json).

The one-boundary formula assumes PD curvature and a local half-space with unrestricted other coordinates. The multiple-strong-active leading asymptotic is explained in the note, not implemented as a reproduction of the registered research routine. No original solver, certification threshold, empirical coverage or posterior catalog was rerun.
## Executed checks

GitHub Actions build 51820393552: 9/9 tests passed, two SVGs regenerated identically and parsed as XML, file-link check passed. Python 3.13.18 / NumPy 2.3.5 / Matplotlib 3.10.8. Maximum analytic Hessian vs finite-difference discrepancy 2.439342949855927e-9; one-boundary coupled quadratic integral 0.4721659827842126 vs independent quadrature 0.4721659827842657. These are independent educational checks, not registered research certification or posterior reproduction.
