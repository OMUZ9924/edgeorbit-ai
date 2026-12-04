"""EdgeOrbit AI / AgroOrbit unified core package.

Integrates:
- Sentinel-1 SAR soil moisture estimation & ONNX edge export
- Sentinel-2 NDVI phenology stage detection & Mediterranean FAO-56 water balance
- Offline-first Cloud-to-Edge patch synchronization & VSD pump prescriptions
"""

from .edge_sync import EdgePatch, build_edge_patch, serialize_edge_patch
from .phenology_fao56 import (
    PrescriptionResult,
    calculate_irrigation_prescription,
    detect_phenology_stage,
)
from .sar_soil_moisture import (
    SAR_FEATURES,
    TrainingMetrics,
    predict_soil_moisture_onnx,
    train_and_export_onnx,
)

__all__ = [
    "SAR_FEATURES",
    "TrainingMetrics",
    "train_and_export_onnx",
    "predict_soil_moisture_onnx",
    "PrescriptionResult",
    "detect_phenology_stage",
    "calculate_irrigation_prescription",
    "EdgePatch",
    "build_edge_patch",
    "serialize_edge_patch",
]
