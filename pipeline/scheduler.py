import schedule
import time
import subprocess

def run_pipeline():
    subprocess.run(["python", "pipeline/run_pipeline.py"])

print("⏱️ Scheduler started (runs every 30 minutes)")

schedule.every(30).minutes.do(run_pipeline)

while True:
    schedule.run_pending()
    time.sleep(60)