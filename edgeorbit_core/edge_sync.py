"""Offline-first Cloud-to-Edge patch synchronization for AgroOrbit edge nodes."""

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class EdgePatch:
    """Compact satellite & agronomic state pushed to an on-farm edge box."""

    field_id: str
    timestamp_utc: str
    crop_type: str
    phenology_stage: str
    sar_vwc_pct: float
    ndvi_latest: float
    et0_mm_day: float
    vsd_pump_duty_pct: int
    advisory: str
    model_version: str = "s1_rf_v1.onnx"


def build_edge_patch(
    field_id: str,
    timestamp_utc: str,
    crop_type: str,
    phenology_stage: str,
    sar_vwc_pct: float,
    ndvi_latest: float,
    et0_mm_day: float,
    vsd_pump_duty_pct: int,
    advisory: str,
) -> EdgePatch:
    """Construct a validated, rounded EdgePatch ready for LoRaWAN / 4G sync."""
    return EdgePatch(
        field_id=field_id,
        timestamp_utc=timestamp_utc,
        crop_type=crop_type,
        phenology_stage=phenology_stage,
        sar_vwc_pct=round(float(sar_vwc_pct), 2),
        ndvi_latest=round(float(ndvi_latest), 3),
        et0_mm_day=round(float(et0_mm_day), 2),
        vsd_pump_duty_pct=int(max(0, min(100, vsd_pump_duty_pct))),
        advisory=advisory,
    )


def serialize_edge_patch(patch: EdgePatch) -> bytes:
    """Serialize an EdgePatch to compact UTF-8 JSON (<512 bytes) for offline caching."""
    return json.dumps(asdict(patch), separators=(",", ":")).encode("utf-8")
