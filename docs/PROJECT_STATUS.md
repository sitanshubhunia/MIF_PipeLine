# Project Status

## Current stage
Level 1 — foundation, TIFF metadata inspection and initial channel-to-marker harmonization.

## Included
- Recursive candidate-file discovery
- TIFF / BigTIFF signature checks and extension hints
- TIFF / OME-TIFF structural metadata extraction
- OME channel-name extraction when available
- Configurable channel-name to canonical-marker mapping
- Zero-based channel-index fallback when source channel names are unavailable
- Explicit reporting of unmapped channels and duplicate marker assignments
- JSON output through a command-line interface
- Initial unit tests

## Channel harmonization boundaries
- Harmonization currently maps channel labels to canonical marker names; it does not inspect image pixels.
- It does not infer marker identity from fluorescence intensity or biology.
- Mapping must be supplied and reviewed by the project/scientific team.
- Unmapped channels remain visible in the result rather than being silently discarded.
- Duplicate mappings are reported as warnings; they are not automatically corrected.

## Known limitations
- SVS, MRXS, NDPI and other vendor-specific formats are identified by extension hints only; they are not claimed to be fully supported.
- The example marker map is illustrative and must be replaced with the actual validated panel configuration.
- Pixel-level QC, segmentation and biomarker classification are not implemented yet.

## Next steps
1. Run tests on supported Python versions.
2. Connect the harmonization function to the metadata-processing CLI using a validated configuration loader.
3. Add representative public test fixtures, including OME-TIFF channel metadata.
4. Add structured logging and a normalized internal image metadata model.
5. Add format-specific readers for approved target formats.
