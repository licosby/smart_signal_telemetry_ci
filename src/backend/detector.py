import logging
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

from src.backend.schemas import AnomalyResponse, SensorReading

logger = logging.getLogger(__name__)

FEATURE_NAMES =["bearing_temp_c", "vibration_mm_s", "exhaust_pressure_bar"]

class TelemetryDetector:
    def __init__(self) -> None:
        self.scaler = StandardScaler()
        self.model = IsolationForest(contamination=0.05, random_state=42)
        self._fit_baseline()

    def _fit_baseline(self) -> None:
        rng = np.random.default_rng(42)
        normal_data = np.column_stack([
            rng.normal(75.0, 4.0, 200),
            rng.normal(2.5, 0.4, 200),
            rng.normal(15.0, 1.0, 200),
        ])
        scaled = self.scaler.fit_transform(normal_data)
        self.model.fit(scaled)
        logger.info("TelemetryDetector baseline model fitted on 200 normal samples.")

    def analyze(self, reading: SensorReading) -> AnomalyResponse:
        features = np.array([[
            reading.bearing_temp_c,
            reading.vibration_mm_s,
            reading.exhaust_pressure_bar,
        ]])
        scaled = self.scaler.transform(features)

        prediction = int(self.model.predict(scaled)[0])
        score = round(float(self.model.decision_function(scaled)[0]), 4)
        is_anomaly = prediction == -1

        deviations = np.abs(scaled[0])
        top_drivers = {
            name: round(float(val), 2)
            for name, val in zip(FEATURE_NAMES, deviations)

        }

        alerts: list[str] = []
        if is_anomaly:
            worst_sensor = max(top_drivers, key=lambda sensor: top_drivers[sensor])
            alerts.append(f"Anomaly detected: primary driver is {worst_sensor}")
            logger.warning(
                f"Anomaly detected for {reading.turbine_id} | score={score} | driver={worst_sensor}"
            )
        else:
            logger.info(f"Normal reading on {reading.turbine_id} | score={score}")

        return AnomalyResponse(
            turbine_id=reading.turbine_id,
            is_anomaly=is_anomaly,
            anomaly_score=score,
            top_drivers=top_drivers,
            alerts=alerts,
        )