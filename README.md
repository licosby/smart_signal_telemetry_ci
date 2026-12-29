# smart_signal_telemetry_ci
Defensive FastAPI &amp; Pydantic microservice for turbine telemetry anomaly detection (Isolation Forest) with explainable sensor alerts, pytest validation, and GitHub Actions CI. 

## Run locally

```bash
python3 -m pip install -r requirements.txt
python3 -m uvicorn src.backend.main:app --reload
```
