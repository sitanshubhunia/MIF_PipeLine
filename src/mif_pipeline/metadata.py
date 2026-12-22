"""Extract TIFF metadata without loading pixel arrays."""
from pathlib import Path
import xml.etree.ElementTree as ET

import tifffile

from .ingestion import identify_format


def _ome_channel_names(ome_xml: str | None) -> list[str]:
    if not ome_xml:
        return []
    try:
        root = ET.fromstring(ome_xml)
    except ET.ParseError:
        return []
    names = []
    for element in root.iter():
        if element.tag.endswith("Channel"):
            name = element.attrib.get("Name") or element.attrib.get("ID")
            if name:
                names.append(name)
    return names


def extract_tiff_metadata(path: str | Path) -> dict:
    """Read structural TIFF metadata; image pixels are not loaded."""
    file_path = Path(path)
    result = {
        "file_name": file_path.name,
        "file_path": str(file_path),
        "file_size_bytes": file_path.stat().st_size,
        "format_hint": identify_format(file_path),
        "reader": "tifffile",
        "status": "ok",
    }
    try:
        with tifffile.TiffFile(file_path) as tif:
            series_info = []
            for index, series in enumerate(tif.series):
                series_info.append({
                    "series_index": index,
                    "shape": list(series.shape),
                    "axes": series.axes,
                    "dtype": str(series.dtype),
                    "levels": len(getattr(series, "levels", [])) or 1,
                })
            result.update({
                "is_ome": bool(tif.ome_metadata),
                "ome_channel_names": _ome_channel_names(tif.ome_metadata),
                "series_count": len(tif.series),
                "series": series_info,
                "page_count": len(tif.pages),
            })
    except Exception as exc:
        result.update({
            "status": "error",
            "error_type": type(exc).__name__,
            "error_message": str(exc),
        })
    return result
