# D-6 numerical companion

[D-6 본문](../../D6_beam_search_multimodal.md). Python 3.13; pinned educational dependencies in [requirements](../requirements.txt).

```bash
python -m pip install -r ../requirements.txt
python D6_beam_search.py
python generate_figures.py --output-dir outputs/figures
python -m unittest discover -s tests -v
```

[Numeric results](outputs/D6_examples.json) · [Test log](outputs/tests.txt) · [Verification](VERIFICATION.md) · [Provenance](provenance.csv).

This independent fixed-angle example uses complete enumeration and exact finite-lag DP as small-scale controls. It does not reproduce the original Appendix-E or joint v2/v3 solver.
