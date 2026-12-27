# Paper 1 Round 2 — workflow and implementation review

[R2-1: Workflow, forward phase and Ramsey counts](r2_01_workflow_routes_observation.md) · [R2-2: Nuisance, branch search and initialization](r2_02_nuisance_beam_b3d_b3t.md)

R2-3 (planned): anchor-aware implementation, validation/refit and one-seed walkthrough. See the root [README](../../../README.md) and [CURRENT_STATE](../../../CURRENT_STATE.md) for navigation.

From this directory, install the existing Paper 1 numerical dependencies and generate separately:

```bash
python -m pip install -r ../../code/requirements.txt
python plot_r2_1_figures.py --output-dir /tmp/r2-figures
python plot_r2_2_figures.py --output-dir /tmp/r2-figures
python -m unittest discover -s tests -v
```

The revised scripts retain the original educational designs and generate 11 SVGs; they do not load private research inputs or reproduce R8. See [verification](VERIFICATION.md) and [original archive hashes](archive_hashes.json).
