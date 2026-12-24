# D-6 verification

Checks cover additive innovation cost, global conjugation, exact DP versus enumeration and full-width beam, five additional random amplitude examples, a narrow-beam failure, reflection descent monotonicity, invalid lag and width rejection. See [numeric results](outputs/D6_examples.json), [test log](outputs/tests.txt), [environment and figure hashes](outputs/verification.json).

The generated examples fix the continuous angles and use a 10-node lag-3 GP. The full research solver, known-truth recovery rates, original measured-device reconstruction and posterior weights were not rerun. Exactness applies only to the discrete educational target with fixed parameters.

## Executed checks

Build run 51516317648: 8/8 tests, repeated generation and XML checks on both SVGs passed. Python 3.13.18, NumPy 2.3.5, Matplotlib 3.10.8. Exact enumeration and DP agree at 14.074933770437493; beam widths 1 and 2 give 16.675363340509584 and 16.413757784513727, respectively. Both lose the optimal prefix at zero-based node 3. Beam width 4 and larger tested widths attain the exact fixed-angle minimum. The simple interval-reflection descent from beam 1 attains it after one accepted move. This is not a claim of global joint-optimum recovery for the original research.
