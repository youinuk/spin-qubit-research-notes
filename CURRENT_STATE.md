# CURRENT_STATE — Research notes

2026-12-24 KST. Public research notes.

- Detailed units: A 3/3, B 7/7, C 0/8, D 6/9, E 0/4, F 0/6. Six B/C review summaries.
- First technical/editorial screening across the original 18 notes: add prerequisites and takeaways, improve navigation, reconcile stale R8 evidence statements, clarify GaAs/valley assumptions and four-level energy ordering, remove personal study instructions. This is an AI-assisted first pass, not an independent expert peer review or exhaustive numerical audit.
- D-3 imported educational note and calculation/plot/test sources; archive hashes retained for comparison. D-4 authored from manuscript Methods V.C and general Gaussian-process derivation, with independent synthetic examples. Both units passed 7/7 tests each on Python 3.13.18; all six newly generated SVGs repeated byte-identically within that environment. D-3 numerical output agrees with the archived draft to maximum absolute difference 3.47e-16; two of three SVGs match the archived hashes exactly, one was regenerated with a different hash. The original ZIP is not overwritten.
- Next: D-7–D-9, E/F, C. Fill D-1/D-2 reproducibility gaps. Continue deeper technical and readability review per unit.
- Public release: visibility verified public; the original private preparation repository's duplicate working copies have been removed, preserving the private history. Check applicable journal, coauthor and third-party redistribution conditions; no manuscript PDFs or confidential peer-review records are intentionally included. No original research archive or benchmark rerun. Original research releases remain separate.

- Release screening is automated in read-only CI for tracked text and reachable main history. Findings need manual review; a passing scanner is not rights or confidentiality clearance.

- D-5: constrained MAP derivation, plug-in versus continuous profiling, gradient and KKT boundary conditions, two-node independent educational calculation and tests. Seven tests passed and both generated SVGs were reproduced twice byte-identically in Python 3.13.18. An independent SciPy L-BFGS-B calculation agreed with the profiled energies. The original manuscript solver was not rerun.

- D-6: fixed-angle sign-path beam search, exact finite-lag dynamic programming and exhaustive control; contiguous-reflection descent and the manuscript's v2/v3 search rules, finite-budget and recovery limitations. See verification for actual run status.
