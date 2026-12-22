"""Image discovery and lightweight format identification."""
from pathlib import Path
from typing import Iterable

SUPPORTED_SUFFIXES = {
    ".tif", ".tiff", ".svs", ".ndpi", ".mrxs", ".scn", ".vms", ".vmu"
}


def discover_images(input_path: str | Path, recursive: bool = True) -> list[Path]:
    """Return supported image candidates from a file or directory."""
    path = Path(input_path).expanduser()
    if not path.exists():
        raise FileNotFoundError(f"Input path does not exist: {path}")
    if path.is_file():
        return [path] if path.suffix.lower() in SUPPORTED_SUFFIXES else []
    iterator: Iterable[Path] = path.rglob("*") if recursive else path.glob("*")
    return sorted(p for p in iterator if p.is_file() and p.suffix.lower() in SUPPORTED_SUFFIXES)


def identify_format(path: str | Path) -> str:
    """Identify TIFF signatures; otherwise return an extension-based hint."""
    file_path = Path(path)
    try:
        with file_path.open("rb") as stream:
            header = stream.read(4)
    except OSError:
        return "unreadable"
    if header in (b"II*\\x00", b"MM\\x00*"):
        return "tiff"
    if header in (b"II+\\x00", b"MM\\x00+"):
        return "bigtiff"
    return {
        ".svs": "svs_extension_hint",
        ".ndpi": "ndpi_extension_hint",
        ".mrxs": "mrxs_extension_hint",
        ".scn": "scn_extension_hint",
        ".vms": "vms_extension_hint",
        ".vmu": "vmu_extension_hint",
        ".tif": "tiff_extension_hint",
        ".tiff": "tiff_extension_hint",
    }.get(file_path.suffix.lower(), "unknown")
