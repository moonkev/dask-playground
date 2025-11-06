from fastapi import FastAPI, Query
from dask.distributed import Client
import dask.array as da
import os
from dask.distributed import Client, wait

app = FastAPI(title="Dask REST Service")

# Configure scheduler address via env var
DASK_SCHEDULER = os.environ.get("DASK_SCHEDULER", "tcp://dask-playground-scheduler:8786")

# Connect once at startup
client = Client(DASK_SCHEDULER)
print(f"✅ Connected to Dask scheduler at {DASK_SCHEDULER}")

@app.get("/")
def root():
    return {"status": "ok", "scheduler": DASK_SCHEDULER}

@app.get("/sum")
def compute_sum(n: int = Query(1000, ge=1, le=100_000)):
    """Compute sum of random Dask array of size n x n."""
    x = da.random.random((n, n), chunks=(n//10, n//10))
    result = x.sum().compute()
    return {"n": n, "sum": float(result)}

@app.get("/mean")
def compute_mean(n: int = Query(1000, ge=1, le=100_000)):
    """Compute mean of random Dask array of size n x n."""
    x = da.random.random((n, n), chunks=(n//10, n//10))
    result = x.mean().compute()
    return {"n": n, "mean": float(result)}

@app.get("/compute")
def compute_array(n: int = 1000):
    """
    Submit a simple Dask computation: sum of random array
    """
    x = da.random.random((n, n), chunks=(n//10, n//10))
    result = x.sum()
    future = client.compute(result)
    wait(future)
    return {"result": future.result()}

@app.on_event("shutdown")
def shutdown_event():
    client.close()