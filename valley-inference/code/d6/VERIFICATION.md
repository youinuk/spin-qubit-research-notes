# D-6 verification

Checks cover additive innovation cost, global conjugation, exact DP versus enumeration and full-width beam, five additional random amplitude examples, a narrow-beam failure, reflection descent monotonicity, invalid lag and width rejection. See [numeric results](outputs/D6_examples.json), [test log](outputs/tests.txt), [environment and figure hashes](outputs/verification.json).

The generated examples fix the continuous angles and use a 10-node lag-3 GP. The full research solver, known-truth recovery rates, original measured-device reconstruction and posterior weights were not rerun. Exactness applies only to the discrete educational target with fixed parameters.
