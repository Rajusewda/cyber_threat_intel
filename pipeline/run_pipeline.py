import subprocess
import sys

def run(cmd):
    print(f"▶ Running: {cmd}")
    result = subprocess.run(cmd, shell=True)

    if result.returncode != 0:
        print("❌ Pipeline failed")
        sys.exit(1)

def main():
    print("🚀 Starting Cyber Threat Intelligence Pipeline")

    # Step 1: Fetch CISA KEV
    run("python ingestion/api/fetch_cisa_kev.py")

    # Step 2: Normalize data
    run("python preprocessing/normalize_cisa.py")

    print("✅ Pipeline completed successfully")

if __name__ == "__main__":
    main()