# D-4 numerical companion

[D-4 note](../../D4_gaussian_process.md). Run here with Python 3.11–3.13.

```bash
python -m pip install -r ../requirements.txt
python D4_gaussian_process.py
python generate_figures.py --output-dir outputs/figures
python -m unittest discover -s tests -v
```

[Numeric results](outputs/D4_examples.json) · [Tests](outputs/tests.txt) · [Verification](VERIFICATION.md) · [Provenance](provenance.csv). These are independent educational calculations, not frozen Paper 3 inference or experiment.
