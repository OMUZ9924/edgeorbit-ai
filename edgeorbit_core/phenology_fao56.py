"""Phenology stage detection and FAO-56 / VSD pump prescription engine.

Adapted and extended for Mediterranean / Algerian crops (Ain Defla & Mitidja)
from AgroSense-AI (MIT License, Copyright (c) 2026 adarsh).
"""

from dataclasses import dataclass
from typing import Sequence

VALID_STAGES = ("sowing", "vegetative", "reproductive", "maturity")

# FAO-56 Table 12 crop coefficients (Kc) tailored for Mediterranean & semi-arid crops
KC_LOOKUP: dict[str, dict[str, float]] = {
    "Olive": {"sowing": 0.50, "vegetative": 0.65, "reproductive": 0.70, "maturity": 0.55},
    "Citrus": {"sowing": 0.65, "vegetative": 0.70, "reproductive": 0.75, "maturity": 0.70},
    "Wheat": {"sowing": 0.35, "vegetative": 0.85, "reproductive": 1.15, "maturity": 0.45},
    "Potato": {"sowing": 0.50, "vegetative": 0.85, "reproductive": 1.15, "maturity": 0.75},
    "Tomato": {"sowing": 0.45, "vegetative": 0.85, "reproductive": 1.15, "maturity": 0.80},
    "Paddy": {"sowing": 1.05, "vegetative": 1.10, "reproductive": 1.20, "maturity": 0.90},
    "Cotton": {"sowing": 0.35, "vegetative": 0.85, "reproductive": 1.15, "maturity": 0.70},
    "Fallow": {"sowing": 0.20, "vegetative": 0.20, "reproductive": 0.20, "maturity": 0.20},
}


@dataclass(frozen=True)
class PrescriptionResult:
    """Daily & 8-day irrigation prescription with VSD pump duty cycle."""

    crop_type: str
    stage: str
    kc: float
    etc_mm_day: float
    daily_deficit_mm: float
    eight_day_deficit_mm: float
    advisory: str
    vsd_pump_duty_pct: int


def detect_phenology_stage(ndvi_series: Sequence[float], current_idx: int) -> str:
    """Classify crop growth stage from a Sentinel-2 NDVI time series."""
    if not ndvi_series:
        raise ValueError("ndvi_series must not be empty")
    if current_idx < 0 or current_idx >= len(ndvi_series):
        raise IndexError(f"current_idx {current_idx} out of range for length {len(ndvi_series)}")
    if current_idx == 0:
        return "sowing"

    current_ndvi = float(ndvi_series[current_idx])
    prev_ndvi = float(ndvi_series[current_idx - 1])

    if current_ndvi < 0.20:
        return "sowing"

    delta = current_ndvi - prev_ndvi
    if delta > 0.05 and current_ndvi < 0.70:
        return "vegetative"
    if abs(delta) <= 0.05 and current_ndvi >= 0.50:
        return "reproductive"
    if delta < -0.05 and current_ndvi > 0.30:
        return "maturity"

    if current_ndvi > 0.60:
        return "reproductive"
    if current_ndvi > 0.30:
        return "vegetative"
    return "sowing"


def calculate_irrigation_prescription(
    crop_type: str,
    stage: str,
    vwc_pct: float,
    et0_mm_day: float = 5.2,
    effective_rainfall_mm_day: float = 0.8,
    target_vwc_pct: float = 28.0,
) -> PrescriptionResult:
    """Compute FAO-56 crop water deficit adjusted by SAR-estimated VWC (%).

    Returns irrigation volume and Variable Speed Drive (VSD) pump duty cycle (0-100%).
    """
    if stage not in VALID_STAGES:
        raise ValueError(f"Invalid stage '{stage}'. Expected one of {VALID_STAGES}")

    crop_table = KC_LOOKUP.get(crop_type, KC_LOOKUP["Fallow"])
    kc = crop_table[stage]
    etc = kc * et0_mm_day

    # Moisture buffer: higher SAR-estimated VWC reduces immediate irrigation demand
    moisture_gap = max(0.0, target_vwc_pct - vwc_pct)
    moisture_credit_mm = max(0.0, (vwc_pct - target_vwc_pct) * 0.25)

    daily_deficit = max(0.0, etc - effective_rainfall_mm_day - moisture_credit_mm + moisture_gap * 0.12)
    eight_day_deficit = round(daily_deficit * 8.0, 2)

    if eight_day_deficit > 15.0:
        advisory = "Urgent irrigation"
        vsd_duty = min(100, int(round(55 + min(45.0, eight_day_deficit))))
    elif eight_day_deficit > 5.0:
        advisory = "Light irrigation"
        vsd_duty = int(round(25 + (eight_day_deficit - 5.0) * 3.0))
    else:
        advisory = "No action"
        vsd_duty = 0

    return PrescriptionResult(
        crop_type=crop_type,
        stage=stage,
        kc=kc,
        etc_mm_day=round(etc, 2),
        daily_deficit_mm=round(daily_deficit, 2),
        eight_day_deficit_mm=eight_day_deficit,
        advisory=advisory,
        vsd_pump_duty_pct=vsd_duty,
    )
