# Paper 1 figure assets

The original 29 SVG assets are preserved. Two new computed, right-handed 3D Bloch figures are used by the Ramsey review note.

## Provenance and limitations

These SVG files are existing figure outputs. For the original 29 assets, the original Python plotting scripts, the
underlying plotting data pipeline, and the code that performed the paper's numerical
calculations were not found in this study repository and are not available locally.

The adjacent `export_svg_assets.py` script is therefore a **reconstructed asset
exporter only**. It:

- checks that each committed SVG is well-formed XML with an SVG root element;
- copies the existing SVG files to a directory selected by the user;
- preserves the SVG file contents during copying.

It does **not** recreate the figures from data, reproduce numerical calculations, or
recover the original plotting logic. Do not cite it as the paper's original source code
or as a complete computational reproduction.

## Usage

Run these commands from the study repository root:

```bash
python transport-phase/review/export_svg_assets.py --check-only
python transport-phase/review/export_svg_assets.py --output-dir ./paper1-svg-export
```

If a destination file already exists with different contents, the script stops rather
than overwriting it. Use `--overwrite` only when replacement is intended.

## Right-handed Bloch figures (2027-01-02)

The two new figures are [preparation and free evolution](figures/02_bloch_preparation_right_hand.svg) and [four analysis pulses](figures/02_bloch_analysis_right_hand.svg). [Generator](generate_ramsey_bloch.py) computes camera basis, unit Bloch vectors and pulse trajectories using Rodrigues rotation in one right-handed physical coordinate system, then orthographically projects to SVG coordinates (vertical inverted for the screen). All panels share camera direction (4,4,3). The generator checks cyclic right-hand rotations, camera orientation, norm conservation, all four analysis projections, polar angles, and quadrature phase recovery (78 individual assertions in this generation). It produces the exact committed SVG bytes with rounded coordinates. Legacy `02_analysis_rotation.svg` has an incorrect normal-axis symbol: with x right and z up, +y must point into the page, not out. It remains unchanged for provenance but is no longer linked from the lesson. The retained equatorial diagrams use x right, y up (view from +z).

Run from the repository root with Python 3 (standard library only):

```bash
python transport-phase/review/generate_ramsey_bloch.py --check
python transport-phase/review/generate_ramsey_bloch.py --output-dir ./ramsey-bloch-export
```

This is a new educational geometry example, not an original device waveform, measured data or a frozen research benchmark. No legacy SVG bytes were replaced. CI also checks SVG XML and file links.

Independent SU(2) cross-check (NumPy, direct Pauli-matrix exponentials): all four computed spinors give the same Bloch coordinates and probabilities as the Rodrigues rotations, with floating-point differences below 1e-12. The projected camera basis determinant is 1 within floating-point precision. This is separate from the generator's 78 assertions.

### Targeted editorial correction (2027-01-02)

The Ramsey note was rebuilt from commit 496ee67: only Section 2 is substantively revised. Sections outside it are restored, except the pre-existing Section 4 wrap macro is written using a compatible math command. Section 2 uses fenced math blocks rather than complex inline TeX; 22 blocks were converted locally with MathJax with zero errors and all nine matrix structures checked. The actual GitHub browser rendering was not independently inspected. Figure geometry and committed SVG bytes are unchanged. The analysis table explicitly identifies the pre-pulse Bloch component mapped onto final z, not an intermediate x/y measurement.

### Final document-level rendering check

The follow-up applies necessary improvements outside Section 2 while retaining the original educational sequence. All 44 math fences in the complete Ramsey note rendered with local MathJax without error, with nine matrix structures, six tables and ten image references. A local Markdown/Chromium preview at 1050 and 390 pixels had no horizontal overflow after splitting long expressions. Existing remote SVGs were represented by labeled placeholders in that preview; GitHub's live browser rendering was not independently inspected. No figure or generator bytes changed.

### Python generator migration (2027-01-02)

The previous Node.js generator was a static SVG generator, not an interactive simulation. The Python replacement reproduced both committed SVG blob hashes locally; 78 geometry/probability assertions and exact-byte checks passed. View the SVG in GitHub, or run the Python generator separately to regenerate it. No new runtime dependency is needed.
