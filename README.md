
🛡️ Cyber Threat Intelligence Platform with ML-based Threat Classification

An end-to-end Cyber Threat Intelligence (CTI) platform that collects, processes, analyzes, and visualizes cyber security incidents, enhanced with Machine Learning–based threat classification and a real-time interactive dashboard.

This project demonstrates practical skills in cybersecurity data pipelines, NLP, machine learning, and system integration, suitable for academic projects and entry-level industry roles.

⸻

🚀 Features

🔄 Data Ingestion
	•	Fetches real-world cyber threat data from:
	•	CISA Known Exploited Vulnerabilities (KEV)
	•	RSS-based cyber security feeds (extensible)
	•	Modular ingestion pipeline for future APIs and feeds

🧹 Data Processing
	•	Normalization and cleaning of raw threat data
	•	HTML/text cleaning and schema unification
	•	Severity tagging using rule-based + ML-assisted logic

🤖 Machine Learning (NLP)
	•	Text-based threat classification using:
	•	TF-IDF Vectorization
	•	Supervised ML model (Logistic Regression / SVM)
	•	Predicts threat categories such as:
	•	Phishing
	•	Malware
	•	Ransomware
	•	Other / Unknown
	•	Confidence-based prediction handling

📊 Interactive Dashboard
	•	Built using Streamlit
	•	Features include:
	•	Live incident feed
	•	Threat analytics & trends
	•	Global threat map (geo-simulated, real-data ready)
	•	AI-powered text prediction panel
	•	Auto-refresh for near real-time updates
	•	Dark / Light theme toggle

⚙️ Automation Pipeline
	•	End-to-end pipeline execution:
	•	Data ingestion → preprocessing → labeling → ML training → dashboard update
	•	Designed for scheduling (cron / Streamlit Cloud / CI)

⸻

🧠 Machine Learning Approach

Component	Details
Text Features	TF-IDF (unigrams + bigrams)
Model	Logistic Regression / SVM
Labels	Phishing, Malware, Ransomware, Other
Training Data	Labeled CTI incidents
Limitation	Class imbalance (documented & handled safely)

⚠️ Note: Model performance depends on labeled data availability.
The project focuses on architecture, pipeline design, and correctness, not inflated accuracy claims.

⸻

🏗️ Project Structure

cyber_threat_intel/
│
├── dashboard/          # Streamlit UI
│   └── app.py
│
├── ingestion/          # Data collectors
│   ├── api/
│   └── rss/
│
├── preprocessing/      # Cleaning, labeling, normalization
│
├── ml/                 # ML training & prediction
│   ├── train_model.py
│   ├── predict_threat.py
│   └── severity_engine.py
│
├── pipeline/           # End-to-end automation
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── labeled/
│
├── models/             # Saved ML models
│
├── requirements.txt
└── README.md


⸻

▶️ How to Run Locally


1️⃣ Clone Repository

git clone https://github.com/Rajusewda/cyber_threat_intel.git
cd cyber_threat_intel

2️⃣ Create Virtual Environment

python -m venv venv
source venv/bin/activate   # macOS/Linux

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Run Data Pipeline

python pipeline/run_pipeline.py

5️⃣ Launch Dashboard

streamlit run dashboard/app.py


⸻

🌐 Deployment:-
	•	Successfully deployed on Streamlit Cloud.
  
	•	Supports continuous updates via:
  
	•	Auto-refresh
  
	•	Re-running ingestion pipeline
  
	•	Publicly accessible URL (after deployment)

⸻

📌 Use Cases
	•	Cyber threat monitoring & analysis
	•	SOC analyst dashboards
	•	Educational CTI projects
	•	ML + cybersecurity portfolio project

⸻

⚠️ Limitations & Future Improvements

Current Limitations
	•	Imbalanced labeled dataset
	•	Limited ransomware/malware samples
	•	Geo-mapping uses simulated locations

Planned Enhancements
	•	Larger labeled datasets (Kaggle / MITRE / VirusTotal-like feeds)
	•	BERT-based classifier for advanced NLP
	•	Real IP → Geo resolution
	•	Alerting & notification system
	•	Database-backed storage (PostgreSQL)

⸻

🧑‍💻 Author

Raju Sewda
B.Tech (CSE/IT)
Cybersecurity & Full-Stack Enthusiast
GitHub: https://github.com/Rajusewda

⸻

📜 License

This project is for educational and demonstration purposes.
