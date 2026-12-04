# Third-Party Open Source Notices

`edgeorbit_core` integrates and adapts MIT-licensed algorithms and reference datasets from the following open-source projects:

1. **rf_soil_moisture_prediction_2025** (`Remote-Sensing-Centre/rf_soil_moisture_prediction_2025`)
   - License: MIT License (Copyright (c) 2025 Szymon Jakubiak)
   - Used for: Sentinel-1 SAR soil moisture reference schema/dataset (`data/s1_soil_moisture_reference.csv`) and Random Forest regression baseline adapted for ONNX Runtime edge inference in `edgeorbit_core/sar_soil_moisture.py`.

2. **AgroSense-AI** (`adarshpatil1209/AgroSense-AI`)
   - License: MIT License (Copyright (c) 2026 adarsh)
   - Used for: Sentinel-2 NDVI phenology stage classification and FAO-56 water-balance logic adapted and extended for Mediterranean/Algerian crops and VSD pump duty prescriptions in `edgeorbit_core/phenology_fao56.py`.

3. **Agroflow** (`holycompile/Agroflow`)
   - License: MIT License (Copyright (c) 2026 @joyobrata~`)
   - Referenced for: Satellite + IoT agricultural advisory API patterns.
