# D-3 educational companion

[D-3 본문](../../D3_global_symmetry.md). 신규 교육용 코드이며 연구 원본이 아니다.

Run from this directory with Python 3.11–3.13 (original: Python 3.13.5).
```bash
python -m pip install -r ../requirements.txt
python D3_global_symmetry.py
python generate_figures.py --output-dir outputs/figures
python -m unittest discover -s tests -v
```

Both scripts accept an explicit output directory. Keep the committed figures unchanged when experimenting. [Verification](VERIFICATION.md) · [Provenance](provenance.csv) · [Calculation results](outputs/D3_probabilities.csv) · [Run logs](outputs/stdout.txt) · [Test logs](outputs/tests.txt) · [Archive reference hashes](archive_reference.json) · [Current verification JSON](outputs/verification.json).
