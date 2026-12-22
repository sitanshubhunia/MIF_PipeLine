"""Configurable mapping from image channels to canonical biomarker names."""

from collections import Counter
from collections.abc import Mapping


def harmonize_channels(
    channel_names: list[str] | tuple[str, ...],
    channel_mapping: Mapping[str, str],
) -> dict:
    """Map source channel names (or channel_N fallbacks) to canonical markers.

    This function only maps metadata labels. It never reads or changes image pixels.
    Channel indices are zero-based, so channel_0 refers to the first channel.
    """
    if not isinstance(channel_mapping, Mapping):
        raise TypeError("channel_mapping must be a mapping of source names to marker names")

    normalized_mapping = {}
    for source_name, marker_name in channel_mapping.items():
        if not isinstance(source_name, str) or not source_name.strip():
            raise ValueError("Every channel mapping key must be a non-empty string")
        if not isinstance(marker_name, str) or not marker_name.strip():
            raise ValueError(f"Marker for {source_name!r} must be a non-empty string")
        normalized_mapping[source_name.strip().casefold()] = (
            source_name.strip(),
            marker_name.strip(),
        )

    channels = []
    mapped_markers = []
    for index, raw_name in enumerate(channel_names):
        source_name = str(raw_name).strip() if raw_name is not None else ""
        candidates = []
        if source_name:
            candidates.append(source_name.casefold())
        candidates.append(f"channel_{index}".casefold())

        match = next(
            (normalized_mapping[key] for key in candidates if key in normalized_mapping),
            None,
        )
        marker_name = match[1] if match else None
        if marker_name:
            mapped_markers.append(marker_name.casefold())

        channels.append({
            "channel_index": index,
            "source_name": source_name or None,
            "canonical_marker": marker_name,
            "mapped": marker_name is not None,
            "mapping_key": match[0] if match else None,
        })

    counts = Counter(mapped_markers)
    duplicate_markers = sorted(marker for marker, count in counts.items() if count > 1)
    unmapped = [item["channel_index"] for item in channels if not item["mapped"]]
    warnings = []
    if unmapped:
        warnings.append("One or more channels have no configured marker mapping.")
    if duplicate_markers:
        warnings.append("Multiple channels map to the same canonical marker.")

    return {
        "status": "complete" if not unmapped else "partial",
        "channel_count": len(channels),
        "mapped_count": len(channels) - len(unmapped),
        "unmapped_channel_indices": unmapped,
        "duplicate_markers": duplicate_markers,
        "warnings": warnings,
        "channels": channels,
    }
