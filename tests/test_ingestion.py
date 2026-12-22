from pathlib import Path

import pytest

from mif_pipeline.ingestion import discover_images, identify_format


def test_discover_images_filters_extensions(tmp_path: Path):
    (tmp_path / "a.tif").write_bytes(b"")
    (tmp_path / "b.txt").write_text("ignore")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "c.svs").write_bytes(b"")
    assert [p.name for p in discover_images(tmp_path)] == ["a.tif", "c.svs"]


def test_discover_missing_path_raises(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        discover_images(tmp_path / "missing")


def test_identify_tiff_signature(tmp_path: Path):
    image = tmp_path / "image.tif"
    image.write_bytes(b"II*\\x00")
    assert identify_format(image) == "tiff"
