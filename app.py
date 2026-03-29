from fastapi import FastAPI
import psutil
import subprocess

app = FastAPI()

stress_processes = []


@app.get("/")
def home():
    return {"message": "Hybrid Cloud App Running"}


@app.get("/metrics")
def metrics():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent
    }


@app.get("/stress")
def stress():
    global stress_processes

    if stress_processes:
        return {"status": "Stress already running"}

    num_cores = psutil.cpu_count()

    for _ in range(num_cores):
        p = subprocess.Popen(["yes"], stdout=subprocess.DEVNULL)
        stress_processes.append(p)

    return {"status": f"Stress started on {num_cores} cores"}


@app.get("/stop")
def stop():
    global stress_processes

    for p in stress_processes:
        p.terminate()

    stress_processes = []

    return {"status": "Stress stopped"}
