import logging

from fastapi import FastAPI  # type: ignore

from .detector import TelemetryDetector
from .schemas import AnomalyResponse, SensorReading

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="SmartSignal Telemetry Anomaly API",
    description="Defensive Fast API wrapper for turbine anomaly detections.",
    version="1.0.0",
    )

detector = TelemetryDetector()

@app.get("/health")
async def health_check() -> dict[str, str]:
    logger.info("Health check requested.")
    return {"status": "healthy", "service": "telemetry-detector"}

@app.post("/analyze", response_model=AnomalyResponse)
async def analyze_telemetry(reading: SensorReading) -> AnomalyResponse:
    logger.info(f"Received telemetry for {reading.turbine_id}")
    return detector.analyze(reading)
