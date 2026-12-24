# D-5 numerical companion

[D-5 본문](../../D5_inverse_problem_map.md). Python 3.13 and the pinned educational dependencies in ../requirements.txt.

```bash
python -m pip install -r ../requirements.txt
python D5_inverse_problem_map.py
python generate_figures.py --output-dir outputs/figures
python -m unittest discover -s tests -v
```

[Numeric results](outputs/D5_examples.json) · [Test log](outputs/tests.txt) · [Verification](VERIFICATION.md) · [Provenance](provenance.csv).

The example is synthetic, uses a two-node full GP, and includes the grid minimum as an independent coarse diagnostic. It is not a frozen research benchmark.
