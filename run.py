from app import app
from app.forensics_monitor import start_background_monitor
from flask_socketio import SocketIO

# ✅ Initialize SocketIO with your Flask app
socketio = SocketIO(app, cors_allowed_origins="*")

if __name__ == "__main__":
    # Start background monitor once
    start_background_monitor("D:/projects/RAKSHA AI")  # 👈 or use None for current dir

    # ✅ Use socketio.run instead of app.run
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, use_reloader=False)
