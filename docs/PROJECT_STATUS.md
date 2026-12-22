# Project Status

## Current stage
Level 1 — foundation and initial TIFF metadata inspection.

## Included
- Recursive candidate-file discovery
- TIFF / BigTIFF signature checks and extension hints
- TIFF / OME-TIFF structural metadata extraction
- JSON output through a command-line interface
- Initial unit tests

## Known limitations
- SVS, MRXS, NDPI and other vendor-specific formats are identified by extension hints only; they are not claimed to be fully supported.
- Channel names are extracted from OME-XML when available. Marker-to-channel harmonization is a later configurable stage.
- Pixel-level QC, segmentation and biomarker classification are not implemented yet.

## Next steps
1. Run tests on supported Python versions.
2. Add representative public test fixtures.
3. Add structured logging and configuration.
4. Define a normalized internal image metadata model.
5. Add format-specific readers for approved target formats.
