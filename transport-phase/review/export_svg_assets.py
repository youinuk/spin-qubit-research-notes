#!/usr/bin/env python3
"""Validate and export the committed Paper 1 SVG assets.

This is a reconstructed asset exporter, NOT the original plotting source.
It does not regenerate plots from numerical data or reproduce the paper's
calculations. It copies the existing SVG files without changing their content.
"""

from __future__ import annotations

import argparse
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path


PAPER_DIR = Path(__file__).resolve().parent
SOURCE_DIR = PAPER_DIR / "figures"


def collect_svg_assets() -> list[Path]:
    """Return the SVG assets directly inside the committed figures folder."""
    if not SOURCE_DIR.is_dir():
        raise FileNotFoundError(f"SVG source directory does not exist: {SOURCE_DIR}")

    assets = sorted(
        (
            path
            for path in SOURCE_DIR.iterdir()
            if path.is_file() and path.suffix.lower() == ".svg"
        ),
        key=lambda path: path.name.casefold(),
    )
    if not assets:
        raise FileNotFoundError(f"No SVG assets found in: {SOURCE_DIR}")
    return assets


def validate_svg(path: Path) -> None:
    """Check that a file is well-formed XML with an SVG root element."""
    root = ET.parse(path).getroot()
    root_name = root.tag.rsplit("}", 1)[-1]
    if root_name != "svg":
        raise ValueError(f"Expected an SVG root element in {path}, got {root.tag!r}")


def export_assets(output_dir: Path, overwrite: bool) -> tuple[int, int]:
    """Copy SVG assets to output_dir; return (copied, unchanged)."""
    assets = collect_svg_assets()

    for asset in assets:
        validate_svg(asset)

    destination = output_dir.expanduser().resolve()
    source = SOURCE_DIR.resolve()

    if destination in {PAPER_DIR.resolve(), source} or source in destination.parents:
        raise ValueError(
            "The output directory must be outside the Paper 1 source and figures folders."
        )

    conflicts = []
    unchanged = []
    for asset in assets:
        target = destination / asset.name
        if target.exists():
            if not target.is_file():
                conflicts.append(target)
            elif target.read_bytes() == asset.read_bytes():
                unchanged.append(asset.name)
            elif not overwrite:
                conflicts.append(target)

    if conflicts:
        names = ", ".join(str(path) for path in conflicts)
        raise FileExistsError(
            "Destination paths already exist with different contents or are not files: "
            f"{names}. Use --overwrite only for files you intend to replace."
        )

    destination.mkdir(parents=True, exist_ok=True)
    copied = 0
    for asset in assets:
        target = destination / asset.name
        if target.is_file() and target.read_bytes() == asset.read_bytes():
            continue
        shutil.copy2(asset, target)
        copied += 1

    return copied, len(unchanged)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Validate and copy the existing Paper 1 SVG assets. "
            "This does not regenerate the original plots."
        )
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="Directory in which to copy the SVG files.",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Validate the SVG files without copying them.",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Replace destination files whose contents differ.",
    )
    args = parser.parse_args()

    try:
        assets = collect_svg_assets()
        for asset in assets:
            validate_svg(asset)

        if args.check_only:
            print(f"Validated {len(assets)} SVG files in {SOURCE_DIR}")
            return 0

        if args.output_dir is None:
            parser.error("--output-dir is required unless --check-only is used.")

        copied, unchanged = export_assets(args.output_dir, args.overwrite)
        print(
            f"Exported {copied} SVG files; "
            f"{unchanged} identical destination files left unchanged."
        )
        print(f"Destination: {args.output_dir.expanduser().resolve()}")
        return 0
    except (ET.ParseError, FileExistsError, FileNotFoundError, OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
