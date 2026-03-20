# ──────────────────────────────────────────
# FiftyFive Technologies - Backend API
# Python Flask - 3-Tier Docker Assignment
# ──────────────────────────────────────────

import os
import sys
import time
import mysql.connector
from flask import Flask, jsonify

app = Flask(__name__)

# ──────────────────────────────────────────
# Database Config
# Saari values .env file se aati hain
# Koi bhi value hardcode nahi ki!
# ──────────────────────────────────────────
DB_CONFIG = {
    'host':     os.environ.get('DB_HOST', 'db'),          # MySQL container ka naam
    'port':     int(os.environ.get('DB_PORT', 3306)),     # MySQL port
    'user':     os.environ.get('DB_USER', 'appuser'),     # Non-root user (root nahi!)
    'password': os.environ.get('DB_PASSWORD', 'apppassword'),
    'database': os.environ.get('DB_NAME', 'appdb'),
}

# ──────────────────────────────────────────
# DB Connection Function
# Ek baar connect karne ki koshish karta hai
# Error aaye toh None return karta hai
# ──────────────────────────────────────────
def get_db():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            return conn
    except Exception as e:
        print(f"[DB] Error: {e}", file=sys.stderr, flush=True)
    return None

# ──────────────────────────────────────────
# ROUTE 1: GET /
# Basic response - API chal rahi hai ya nahi
# ──────────────────────────────────────────
@app.route('/')
def index():
    print("[API] GET / called", flush=True)
    return jsonify({
        "status": "ok",
        "message": "Flask backend is running!"
    }), 200

# ──────────────────────────────────────────
# ROUTE 2: GET /health
# DB health check - MySQL connected hai ya nahi
# Docker bhi yahi check karta hai healthcheck mein
# ──────────────────────────────────────────
@app.route('/health')
def health():
    print("[API] GET /health called", flush=True)
    conn = get_db()
    if conn:
        conn.close()
        return jsonify({
            "status": "healthy",
            "database": "connected"
        }), 200
    return jsonify({
        "status": "unhealthy",
        "database": "disconnected"
    }), 503

# ──────────────────────────────────────────
# Startup - MySQL ka Wait karo!
# Backend start hone se pehle MySQL ready
# hone ka wait karta hai
# 30 baar try karega, har baar 3 sec wait
# ──────────────────────────────────────────
def wait_for_db():
    print("[Startup] Waiting for MySQL...", flush=True)
    for i in range(30):
        conn = get_db()
        if conn:
            conn.close()
            print("[Startup] MySQL ready! Starting Flask 🚀", flush=True)
            return
        print(f"[Startup] Retry {i+1}/30... waiting 3s", flush=True)
        time.sleep(3)
    print("[Startup] MySQL never ready. Exiting!", file=sys.stderr, flush=True)
    sys.exit(1)

# ──────────────────────────────────────────
# Main - App Start karo
# ──────────────────────────────────────────
if __name__ == '__main__':
    wait_for_db()
    port = int(os.environ.get('PORT', 5000))
    print(f"[Flask] Running on port {port} 🚀", flush=True)
    app.run(host='0.0.0.0', port=port)
