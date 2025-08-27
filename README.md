🔐 RAKSHA AI – Real-Time Cyber Forensics & Threat Monitoring

RAKSHA AI is a Flask + React + Android based Security Dashboard that monitors suspicious activities on the system in real time, detects threats, and calculates dynamic risk scores for proactive defense.

📌 Features

Forensic File Monitoring (PC) → Tracks file creation, modification, and deletion in real time.

Threat Detection → Logs suspicious activity like SQL Injection attempts or unusual file access.

Dynamic Risk Scoring → Risk is calculated based on threats and forensic logs.

Interactive Dashboard (Web) → React frontend connected to Flask backend with live updates.

Android Agent (Mobile Monitoring) → Lightweight Android app that reports suspicious file events from device to the dashboard.

Reset System → Clear threats and logs to restart fresh.

🛠️ Tech Stack

Backend: Flask (Python), Watchdog (File Monitoring)

Frontend: React.js, TailwindCSS

Mobile Agent: Android (Java/Kotlin)

Communication: REST API (CORS enabled)

Database: In-memory (can be extended later)

📂 Project Structure
RAKSHA AI/
│── app.py                   # Flask backend
│── app/
│   └── forensics_monitor.py # File system monitoring logic
│── raksha-dashboard/        # React frontend
│   └── src/App.js
│── raksha-agent/            # Android app (mobile forensic agent)
│── forensics_log.txt        # Forensic activity logs
│── README.md

⚡ Installation & Run
Backend (Flask)
cd "RAKSHA AI"
python app.py


Runs on → http://127.0.0.1:5000

Frontend (React)
cd raksha-dashboard
npm install
npm start


Runs on → http://localhost:3000

Android Agent

Open raksha-agent in Android Studio

Run on emulator / connected device

It will send file monitoring logs to Flask API

📡 API Endpoints

GET /api/threats → Fetch all threats

POST /api/threats → Add a new threat

GET /api/forensics-logs → Fetch forensic activity logs

GET /api/risk → Get current risk score

POST /api/reset → Reset threats & logs

👨‍💻 Author

Arya Chahankar – Cybersecurity & Forensics Enthusiast
https://www.linkedin.com/in/arya-chahankar-cybersecurityasprirant/
https://github.com/chahankar-arya04/
