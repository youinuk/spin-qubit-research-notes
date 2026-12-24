# Paper 1 figure assets

This directory contains 29 committed SVG figure files used by the research review notes.

## Provenance and limitations

These SVG files are existing figure outputs. The original Python plotting scripts, the
underlying plotting data pipeline, and the code that performed the paper's numerical
calculations were not found in this study repository and are not available locally.

The adjacent `../export_svg_assets.py` script is therefore a **reconstructed asset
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
