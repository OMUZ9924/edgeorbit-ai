"""Sentinel-1 SAR soil moisture (VWC %) training, ONNX export, and edge inference.

Adapted from Remote-Sensing-Centre/rf_soil_moisture_prediction_2025
(MIT License, Copyright (c) 2025 Szymon Jakubiak).
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

import numpy as np
import onnxruntime as ort
import pandas as pd
from skl2onnx import convert_sklearn
from skl2onnx.common.data_types import FloatTensorType
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split

SAR_FEATURES: tuple[str, ...] = (
    "incidence_angle",
    "G_VH_dB",
    "G_VV_dB",
    "projectedLocalIncidenceAngle",
    "C11_ILSF9_BI1000_dB",
    "C22_ILSF9_BI1000_dB",
    "Surface_r_ILSF9_BI1000",
    "Volume_g_ILSF9_BI1000",
    "Ratio_b_ILSF9_BI1000",
)


@dataclass(frozen=True)
class TrainingMetrics:
    """Held-out evaluation metrics and exported ONNX artifact metadata."""

    samples_total: int
    samples_train: int
    samples_test: int
    rmse_vwc: float
    r2: float
    onnx_path: str
    onnx_bytes: int


def train_and_export_onnx(
    csv_path: str | Path,
    onnx_output_path: str | Path,
    n_estimators: int = 120,
    max_depth: int = 12,
    random_state: int = 42,
) -> tuple[TrainingMetrics, RandomForestRegressor]:
    """Train a Random Forest VWC (%) regressor on Sentinel-1 SAR features and export to ONNX."""
    df = pd.read_csv(csv_path)
    missing = [col for col in (*SAR_FEATURES, "soil_moisture") if col not in df.columns]
    if missing:
        raise ValueError(f"Dataset missing required columns: {missing}")

    clean = df[list(SAR_FEATURES) + ["soil_moisture"]].dropna()
    X = clean[list(SAR_FEATURES)].to_numpy(dtype=np.float32)
    y = clean["soil_moisture"].to_numpy(dtype=np.float32)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state
    )

    model = RandomForestRegressor(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=random_state,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    rmse = float(root_mean_squared_error(y_test, preds))
    r2 = float(r2_score(y_test, preds))

    out_path = Path(onnx_output_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    initial_type = [("sar_features", FloatTensorType([None, len(SAR_FEATURES)]))]
    onnx_model = convert_sklearn(model, initial_types=initial_type, target_opset=15)
    out_path.write_bytes(onnx_model.SerializeToString())

    metrics = TrainingMetrics(
        samples_total=len(clean),
        samples_train=len(X_train),
        samples_test=len(X_test),
        rmse_vwc=round(rmse, 3),
        r2=round(r2, 4),
        onnx_path=str(out_path),
        onnx_bytes=out_path.stat().st_size,
    )
    return metrics, model


def predict_soil_moisture_onnx(
    onnx_path: str | Path,
    features: Sequence[Sequence[float]] | np.ndarray,
) -> np.ndarray:
    """Run offline ONNX Runtime inference for volumetric soil moisture (VWC %)."""
    arr = np.asarray(features, dtype=np.float32)
    if arr.ndim == 1:
        arr = arr.reshape(1, -1)
    if arr.shape[1] != len(SAR_FEATURES):
        raise ValueError(f"Expected {len(SAR_FEATURES)} SAR features, got {arr.shape[1]}")

    session = ort.InferenceSession(str(onnx_path), providers=["CPUExecutionProvider"])
    input_name = session.get_inputs()[0].name
    outputs = session.run(None, {input_name: arr})
    return np.asarray(outputs[0], dtype=np.float32).reshape(-1)
