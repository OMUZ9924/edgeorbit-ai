"""Unit & integration tests for the unified EdgeOrbit AI core pipeline."""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from edgeorbit_core import (
    SAR_FEATURES,
    build_edge_patch,
    calculate_irrigation_prescription,
    detect_phenology_stage,
    predict_soil_moisture_onnx,
    serialize_edge_patch,
    train_and_export_onnx,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_CSV = REPO_ROOT / "data" / "s1_soil_moisture_reference.csv"


def test_phenology_stages():
    ndvi = [0.15, 0.28, 0.45, 0.62, 0.63, 0.48]
    assert detect_phenology_stage(ndvi, 0) == "sowing"
    assert detect_phenology_stage(ndvi, 1) == "vegetative"
    assert detect_phenology_stage(ndvi, 4) == "reproductive"
    assert detect_phenology_stage(ndvi, 5) == "maturity"

    with pytest.raises(ValueError):
        detect_phenology_stage([], 0)


def test_fao56_irrigation_prescription_and_vsd():
    urgent = calculate_irrigation_prescription(
        crop_type="Olive",
        stage="reproductive",
        vwc_pct=14.0,
        et0_mm_day=6.0,
        effective_rainfall_mm_day=0.0,
    )
    assert urgent.advisory == "Urgent irrigation"
    assert 55 <= urgent.vsd_pump_duty_pct <= 100

    no_action = calculate_irrigation_prescription(
        crop_type="Fallow",
        stage="sowing",
        vwc_pct=36.0,
        et0_mm_day=3.0,
        effective_rainfall_mm_day=1.5,
    )
    assert no_action.advisory == "No action"
    assert no_action.vsd_pump_duty_pct == 0


def test_sar_training_onnx_export_and_parity(tmp_path: Path):
    assert DATA_CSV.exists(), f"Missing reference dataset: {DATA_CSV}"
    onnx_file = tmp_path / "soil_moisture_sar.onnx"

    metrics, sk_model = train_and_export_onnx(
        DATA_CSV, onnx_file, n_estimators=40, max_depth=8
    )
    assert metrics.samples_total > 100
    assert metrics.onnx_bytes > 1000
    assert onnx_file.exists()

    df = pd.read_csv(DATA_CSV)[list(SAR_FEATURES)].dropna().head(5)
    X_sample = df.to_numpy(dtype=np.float32)

    sk_preds = sk_model.predict(X_sample).astype(np.float32)
    ort_preds = predict_soil_moisture_onnx(onnx_file, X_sample)
    assert np.allclose(sk_preds, ort_preds, atol=1e-3)


def test_edge_sync_payload_compact():
    patch = build_edge_patch(
        field_id="AIN_DEFLA_Z1",
        timestamp_utc="2026-12-04T10:55:00Z",
        crop_type="Olive",
        phenology_stage="reproductive",
        sar_vwc_pct=17.42,
        ndvi_latest=0.612,
        et0_mm_day=5.2,
        vsd_pump_duty_pct=78,
        advisory="Urgent irrigation",
    )
    raw = serialize_edge_patch(patch)
    assert len(raw) < 512
    assert b"AIN_DEFLA_Z1" in raw
