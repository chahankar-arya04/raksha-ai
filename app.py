from flask import Flask, jsonify, request
from flask_cors import CORS
import os
import datetime
import re

# Import your monitor
from app.forensics_monitor import start_background_monitor, LOG_FILE

app = Flask(__name__)
CORS(app)

# --- Mock in-memory data ---
mock_threats = [
    {"message": "Potential SQL Injection attempt detected.", "ts": "2025-08-26 10:00:00"},
    {"message": "Unusual file access pattern on /etc/passwd.", "ts": "2025-08-26 10:15:30"},
]
mock_risk_score = {
    "score": 50,
    "band": "Medium",
    "tip": "Monitor suspicious activities. Review firewall rules."
}

# --- Utility Functions ---
def parse_logs_to_strings(limit=20):
    """
    Parse logs from file and return a list of formatted log strings.
    Returns only the last `limit` entries.
    """
    logs_data = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()[-limit:]  # take last N lines
        for line in lines:
            line = line.strip()
            if not line:
                continue

            formatted_log = line
            # Format 1: [TIMESTAMP] ACTION -> PATH | HASH
            match_full = re.match(r"\[(.*?)\]\s*(.*?)\s*->\s*(.*?)\s*\|\s*HASH:\s*(.*)", line)
            if match_full:
                timestamp, action, path, file_hash = match_full.groups()
                formatted_log = f"{timestamp} - {action}: {path} | HASH: {file_hash}"
            else:
                # Format 2: ACTION: PATH
                match_simple = re.match(r"(.*?):\s*(.*)", line)
                if match_simple:
                    action, path = match_simple.groups()
                    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    formatted_log = f"{current_time} - {action}: {path}"
                else:
                    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    formatted_log = f"{current_time} - UNKNOWN: {line}"
            logs_data.append(formatted_log)
    return logs_data

def update_risk_score():
    """Update risk score dynamically."""
    global mock_risk_score
    score_change = (len(mock_threats) * 5) + (len(parse_logs_to_strings()) // 5) - 10
    mock_risk_score["score"] = max(0, min(100, mock_risk_score["score"] + score_change))

    if mock_risk_score["score"] > 80:
        mock_risk_score["band"] = "High"
        mock_risk_score["tip"] = "IMMEDIATE ACTION REQUIRED! Critical vulnerabilities or active attacks detected."
    elif mock_risk_score["score"] > 50:
        mock_risk_score["band"] = "Medium"
        mock_risk_score["tip"] = "Review recent security alerts and patch critical vulnerabilities."
    else:
        mock_risk_score["band"] = "Low"
        mock_risk_score["tip"] = "System security is currently optimized. Maintain regular checks."

# --- API Endpoints ---
@app.route("/")
def index():
    return "RAKSHA AI Backend Running ✅"

@app.route("/api/health")
def health_check():
    return jsonify({"ok": True})

@app.route("/api/forensics-logs")
def api_forensics_logs():
    return jsonify({"logs": parse_logs_to_strings(limit=20)})

@app.route("/api/threats", methods=["GET", "POST"])
def api_threats():
    global mock_threats
    if request.method == "GET":
        return jsonify({"items": mock_threats})
    elif request.method == "POST":
        data = request.get_json()
        if data and "message" in data:
            new_threat = {
                "message": data["message"],
                "ts": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            mock_threats.append(new_threat)
            update_risk_score()
            return jsonify({"ok": True, "added": new_threat}), 201
        return jsonify({"ok": False, "error": "Invalid threat data"}), 400

@app.route("/api/risk")
def api_risk_score():
    update_risk_score()
    return jsonify(mock_risk_score)

@app.route("/api/reset", methods=["POST"])
def api_reset():
    global mock_threats, mock_risk_score
    if os.path.exists(LOG_FILE):
        open(LOG_FILE, "w", encoding="utf-8").close()
    mock_threats = []
    mock_risk_score = {
        "score": 20,
        "band": "Low",
        "tip": "System security is currently optimized. Maintain regular checks."
    }
    return jsonify({"ok": True, "message": "Logs and threats reset successfully"})

# --- Run ---
if __name__ == "__main__":
    # just start monitor in background thread, no observer handling here
    start_background_monitor(["D:/projects/RAKSHA AI"])
    app.run(debug=True, port=5000, use_reloader=False)
