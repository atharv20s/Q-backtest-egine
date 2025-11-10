from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import json
import os
from datetime import datetime

app = FastAPI(title="QuantLab Backtest API", version="1.0")

from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="output"), name="static")


class BacktestParams(BaseModel):
    fast: int = 15
    slow: int = 100
    leverage: float = 1.0
    seed: int | None = None
    notes: str = ""

@app.get("/")
def root():
    return {"message": "Welcome to QuantLab API 🚀"}

@app.post("/run_backtest")
def run_backtest(params: BacktestParams):
    # Optional seed injection
    if params.seed:
        os.environ["BACKTEST_SEED"] = str(params.seed)
    else:
        os.environ.pop("BACKTEST_SEED", None)

    # Run the backtest script (Python subprocess)
    result = subprocess.run(
        ["python", "run_backtest.py"],
        capture_output=True,
        text=True
    )

    # Extract metrics.json
    try:
        with open("output/metrics.json", "r") as f:
            metrics = json.load(f)
    except Exception as e:
        return {"error": f"Failed to load metrics: {e}", "stdout": result.stdout}

    # Load summary
    try:
        with open("output/summary.txt", "r", encoding="utf-8") as f:
            summary = f.read()
    except FileNotFoundError:
        summary = "No summary generated."

    # Combine and return results
    response = {
        "timestamp": datetime.utcnow().isoformat(),
        "params": params.dict(),
        "metrics": metrics,
        "summary": summary[:1000],  # Trim if too long
    }

    return response


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("api_server:app", host="127.0.0.1", port=8000, reload=True)
