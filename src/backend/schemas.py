from pydantic import BaseModel, Field

class SensorReading(BaseModel):
    turbine_id: str = Field(..., min_length=1)
    bearing_temp_c: float = Field(..., gt=0, le=1000)
    vibration_mm_s: float = Field(..., gt=0, le=500)
    exhaust_pressure_bar: float = Field(..., gt=0, le=100)

class AnomalyResponse(BaseModel):
    turbine_id: str
    is_anomaly: bool
    anomaly_score: float
    top_drivers: dict[str, float]
    alerts: list[str]
    
    