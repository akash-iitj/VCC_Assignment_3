import psutil
import time
import os

THRESHOLD = 75
COOLDOWN = 120

last_trigger_time = 0

while True:
    cpu = psutil.cpu_percent(interval=5)
    print(f"CPU Usage: {cpu}%")

    current_time = time.time()

    if cpu > THRESHOLD and (current_time - last_trigger_time > COOLDOWN):
        print("High CPU detected! Scaling to GCP...")
        os.system("bash trigger.sh")
        last_trigger_time = current_time

    time.sleep(5)