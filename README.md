# Multiplex IF Image Analysis Pipeline

A modular Python foundation for multiplex immunofluorescence (mIF) and digital pathology image analysis.

## Objective

Build a staged pipeline for microscopy image discovery, validation, metadata extraction, channel-to-marker mapping and image quality control, followed by tissue, cell, biomarker and spatial analysis.

## Planned workflow

1. Image ingestion and validation
2. Metadata extraction
3. Channel / marker harmonization
4. Image quality control
5. Tissue and region-of-interest detection
6. Nuclei and cell segmentation
7. Biomarker measurement and cell phenotyping
8. Spatial analysis
9. Sample metadata integration and reporting

## Planned image formats

TIFF / BigTIFF, OME-TIFF, whole-slide formats such as SVS and MRXS, and Orion-generated microscopy TIFF images. Format support is introduced through format-specific readers; extensions alone do not prove file validity or full format support.

## Development stages

- **Level 1 — Foundation:** image discovery, validation, format identification, metadata extraction, channel-to-marker harmonization, JSON output and tests.
- **Level 2 — Tissue and cell foundation:** tissue / ROI detection, nuclei and cell segmentation, QC visualization.
- **Level 3 — Biomarker analysis:** per-cell marker measurements, validated positive / negative classification, cell phenotyping and summaries.
- **Level 4 — Spatial analysis:** cell distances, neighborhood analysis and spatial distributions.
- **Level 5 — Production integration:** batch processing, configuration, Benchling / sample metadata integration, reproducible reporting and auditability.

## Channel / marker harmonization

The harmonization module maps source channel labels to canonical biomarker names using an explicit configuration. For example, a source channel named CD3 can map to the canonical marker CD3, regardless of capitalization. If channel names are unavailable, zero-based keys such as channel_0 can be used.

The module reports unmapped channels and duplicate marker assignments. It does not infer marker identity from pixel intensities and does not modify image data. The example mapping in config/example.yaml is illustrative and must be validated against the actual staining panel.

## Quick start

Python 3.10+:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
mif-inspect --input data/sample --output data/output/metadata.json
```

## Data protection

Do not commit proprietary CRO/client images, patient data or confidential metadata. Use only public, synthetic or explicitly approved sample data. Preserve original microscopy images. Large image data and generated outputs are ignored by Git.

## Current status

Level 1 foundation includes initial TIFF metadata inspection and a standalone configurable channel-to-marker harmonization function. The harmonization function is not yet wired into the command-line metadata workflow. Additional image-format adapters and scientific validation will be added incrementally.
