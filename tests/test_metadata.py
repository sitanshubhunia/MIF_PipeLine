import numpy as np
import tifffile

from mif_pipeline.metadata import extract_tiff_metadata


def test_extract_tiff_metadata(tmp_path):
    image = tmp_path / "sample.tif"
    tifffile.imwrite(image, np.zeros((32, 48), dtype=np.uint16))
    metadata = extract_tiff_metadata(image)
    assert metadata["status"] == "ok"
    assert metadata["series"][0]["shape"] == [32, 48]
    assert metadata["series"][0]["dtype"] == "uint16"
