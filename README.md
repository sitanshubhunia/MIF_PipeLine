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

- **Level 1 — Foundation:** image discovery, validation, format identification, metadata extraction, JSON output, logging and tests.
- **Level 2 — Tissue and cell foundation:** tissue / ROI detection, nuclei and cell segmentation, QC visualization.
- **Level 3 — Biomarker analysis:** per-cell marker measurements, validated positive / negative classification, cell phenotyping and summaries.
- **Level 4 — Spatial analysis:** cell distances, neighborhood analysis and spatial distributions.
- **Level 5 — Production integration:** batch processing, configuration, Benchling / sample metadata integration, reproducible reporting and auditability.

## Quick start

Python 3.10+:

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
python -m pip install -e ".[dev]"
mif-inspect --input data/sample --output data/output/metadata.json
```

## Data protection

Do not commit proprietary CRO/client images, patient data or confidential metadata. Use only public, synthetic or explicitly approved sample data. Preserve original microscopy images. Large image data and generated outputs are ignored by Git.

## Current status

Level 1 foundation. The initial reader focuses on TIFF metadata; additional image-format adapters and scientific validation will be added incrementally.
