from flask import Flask
from flask_cors import CORS   # ✅ import CORS
from app.routes import routes

app = Flask(__name__)

# ✅ Allow React frontend (running at localhost:3000) to talk to Flask API (localhost:5000)
CORS(app)

# Register blueprint
app.register_blueprint(routes, url_prefix="/api")

@app.route("/health")
def health():
    return {"ok": True}

@app.route("/")
def index():
    return "Welcome to Raksha AI Forensics API 🚀"
