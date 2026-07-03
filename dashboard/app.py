from flask import Flask, render_template, jsonify
import requests
import random
from datetime import datetime

app = Flask(__name__)

# ====== KONFIGURASI ======
FIREBASE_URL = "https://YOUR-PROJECT-ID-default-rtdb.asia-southeast1.firebasedatabase.app"

def get_latest():
    try:
        r = requests.get(f"{FIREBASE_URL}/sensors/room1.json", timeout=5)
        if r.status_code == 200:
            data = r.json()
            if data and isinstance(data, dict):
                # remove nested 'history' key from latest
                clean = {k: v for k, v in data.items() if k != "history"}
                return clean
    except Exception as e:
        print(f"[ERROR] get_latest: {e}")
    return None

def get_history():
    try:
        r = requests.get(f"{FIREBASE_URL}/sensors/room1/history.json", timeout=5)
        if r.status_code == 200:
            data = r.json()
            if data and isinstance(data, dict):
                items = list(data.values())
                # sort by timestamp, take last 20
                items.sort(key=lambda x: x.get("timestamp", ""))
                return items[-20:]
    except Exception as e:
        print(f"[ERROR] get_history: {e}")
    return []

@app.route("/")
def index():
    return render_template("index.html", firebase_url=FIREBASE_URL)

@app.route("/api/latest")
def api_latest():
    data = get_latest()
    if data:
        return jsonify({"status": "ok", "data": data})
    return jsonify({"status": "error", "data": None})

@app.route("/api/history")
def api_history():
    data = get_history()
    return jsonify({"status": "ok", "data": data})

@app.route("/api/status")
def api_status():
    """Cek apakah Firebase bisa diakses"""
    try:
        r = requests.get(f"{FIREBASE_URL}/sensors/room1.json", timeout=3)
        return jsonify({"online": r.status_code == 200})
    except:
        return jsonify({"online": False})

if __name__ == "__main__":
    print("=" * 50)
    print("  ClubDev IoT — Dashboard")
    print(f"  http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
