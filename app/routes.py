from flask import Blueprint, jsonify, request
import os, json
from datetime import datetime

# 👇 MUST be declared before using @routes.get or @routes.post
routes = Blueprint("routes", __name__)

THREAT_FILE = "threat_log.txt"
FORENSICS_FILE = "forensics_log.txt"


# --- Forensics Logs ---
@routes.get("/forensics-logs")
def get_forensics_logs():
    logs = []
    if os.path.exists(FORENSICS_FILE):
        with open(FORENSICS_FILE, "r", encoding="utf-8") as f:
            logs = [line.strip() for line in f]
    return jsonify({"logs": logs})


# --- Threat Logs ---
@routes.get("/threats")
def get_threats():
    logs = []
    if os.path.exists(THREAT_FILE):
        with open(THREAT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    logs.append(json.loads(line))
                except Exception:
                    # skip bad lines instead of crashing
                    continue
    return jsonify({"items": logs})


@routes.post("/threats")
def add_threat():
    data = request.json or {}
    data["ts"] = datetime.utcnow().isoformat()
    with open(THREAT_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(data) + "\n")
    return jsonify({"ok": True, "added": data})


# --- Risk Score ---
@routes.get("/risk")
def risk_score():
    threats, forensic_events = [], []

    if os.path.exists(THREAT_FILE):
        with open(THREAT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    threats.append(json.loads(line))
                except Exception:
                    continue

    if os.path.exists(FORENSICS_FILE):
        with open(FORENSICS_FILE, "r", encoding="utf-8") as f:
            forensic_events = [line.strip() for line in f]

    # simple scoring logic
    score = len(threats) * 5 + len(forensic_events) * 2
    if score < 30:
        band, tip = "Low", "All good. Stay cautious."
    elif score < 70:
        band, tip = "Medium", "Review recent app activity."
    else:
        band, tip = "High", "Potential risk! Investigate immediately."

    return jsonify({"score": score, "band": band, "tip": tip})

@routes.post("/reset")
def reset_logs():
    """Clear both threat and forensic logs to start fresh"""
    if os.path.exists(THREAT_FILE):
        open(THREAT_FILE, "w").close()
    if os.path.exists(FORENSICS_FILE):
        open(FORENSICS_FILE, "w").close()
    return jsonify({"ok": True, "msg": "Logs reset successfully"})
