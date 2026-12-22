"""Command-line interface for Level-1 image inspection."""
import argparse
import json
from pathlib import Path

from .ingestion import discover_images
from .metadata import extract_tiff_metadata


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Discover microscopy images and extract TIFF metadata.")
    parser.add_argument("--input", required=True, help="Input image file or directory")
    parser.add_argument("--output", required=True, help="Output JSON file")
    parser.add_argument("--non-recursive", action="store_true", help="Do not scan subdirectories")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    images = discover_images(args.input, recursive=not args.non_recursive)
    records = [extract_tiff_metadata(path) for path in images]
    output_path = Path(args.output).expanduser()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"Discovered {len(images)} candidate image(s). Metadata written to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
