import pytest

from mif_pipeline.harmonization import harmonize_channels


def test_harmonize_channels_by_name_case_insensitive():
    result = harmonize_channels(
        ["dapi", "CD3", "PanCK"],
        {"DAPI": "DAPI", "CD3": "CD3", "PanCK": "PanCK"},
    )
    assert result["status"] == "complete"
    assert result["mapped_count"] == 3
    assert [item["canonical_marker"] for item in result["channels"]] == [
        "DAPI", "CD3", "PanCK"
    ]


def test_harmonize_channels_uses_zero_based_channel_fallback():
    result = harmonize_channels(
        ["", "unknown"],
        {"channel_0": "DAPI"},
    )
    assert result["channels"][0]["canonical_marker"] == "DAPI"
    assert result["channels"][1]["canonical_marker"] is None
    assert result["unmapped_channel_indices"] == [1]
    assert result["status"] == "partial"


def test_duplicate_marker_is_reported():
    result = harmonize_channels(
        ["DAPI-A", "DAPI-B"],
        {"DAPI-A": "DAPI", "DAPI-B": "DAPI"},
    )
    assert result["duplicate_markers"] == ["dapi"]
    assert any("same canonical marker" in warning for warning in result["warnings"])


def test_invalid_mapping_is_rejected():
    with pytest.raises(ValueError):
        harmonize_channels(["DAPI"], {"DAPI": " "})
