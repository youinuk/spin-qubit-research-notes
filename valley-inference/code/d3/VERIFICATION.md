# D-3 verification

Original educational draft (2026-12-24) reported seven passing tests, three SVGs regenerated identically in Python 3.13.5 / NumPy 2.3.5 / Matplotlib 3.10.8, max global Qv difference 1.72e-15 and max 2400-to-4800 refinement difference 5.99e-7. Original hashes are preserved in [archive_reference.json](archive_reference.json). Repository import copies the explanatory note and calculation/plot/test sources; regenerated SVGs are compared to those archived hashes, not presumed byte-identical across systems. See [current verification JSON](outputs/verification.json), [test log](outputs/tests.txt), [numerical results](outputs/D3_probabilities.csv).

The archived canonical HDF5, frozen research propagator and manuscript Fig. 2 have not been independently rerun. Absolute step-convergence is not relative precision for small probabilities. No external expert has certified the manuscript.

## Repository rerun

Python 3.13.18, NumPy 2.3.5, Matplotlib 3.10.8. Seven tests passed; all three figures reproduced twice with identical hashes in this environment. Two of three match the archived figure hashes. The dynamics plot hash differs; maximum absolute difference in the underlying 16 Qv values versus the archive is 3.47e-16. Treat this as a regenerated educational plot, not recovery of the archived SVG bytes. The archived original ZIP remains separate.
