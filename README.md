# 🐳 Docker 3-Tier Application
**FiftyFive Technologies · DevOps Intern Assignment**

---

## 1. Setup Instructions

```bash
docker compose up --build
```

Open in browser: **http://localhost**

> Make sure `.env` file is present before running.

---

## 2. Architecture Diagram

```
  Browser
     |
     | port 80
     v
+------------------+
|      Nginx       |  Tier 1 - Frontend
|  /    → HTML     |
|  /api → backend  |
+------------------+
     |
     | http://backend:5000
     v
+------------------+
|      Flask       |  Tier 2 - Backend
|  GET /           |
|  GET /health     |
+------------------+
     |
     | mysql://db:3306
     v
+------------------+
|      MySQL       |  Tier 3 - Database
|  db_data volume  |
+------------------+

All services → app_network (Docker bridge)
Only port 80 is exposed to the host.
```

---

## 3. Explanation

**How backend waits for MySQL**
In `docker-compose.yml`, `depends_on: condition: service_healthy` ensures the backend only starts after MySQL healthcheck passes. Inside `app.py`, there is also a retry loop that tries 30 times every 3 seconds before giving up.

**How Nginx gets the backend URL**
`nginx.conf.template` contains `${BACKEND_URL}`. When the container starts, `envsubst` replaces it with the value from `.env` — no hardcoding anywhere.

**How services communicate**
All three containers share `app_network`. Docker provides internal DNS so containers talk to each other using service names (`backend`, `db`) instead of IP addresses.

---

## 4. Testing Steps

Open frontend:
```
http://localhost
```

Hit the API through Nginx proxy:
```bash
curl http://localhost/api/
curl http://localhost/api/health
```

Expected responses:
```json
{"status": "ok", "message": "Flask backend is running!"}
{"status": "healthy", "database": "connected"}
```

---

## 5. Failure Scenario

Restart MySQL:
```bash
docker restart fiftyfive_db
```

What happens:
1. MySQL goes down → backend loses DB connection
2. `/api/health` returns `{"status": "unhealthy", "database": "disconnected"}`
3. MySQL restarts in ~20 seconds
4. Backend reconnects automatically — no manual restart needed

**Recovery time: ~20–25 seconds**

How it is handled: `get_db()` opens a fresh connection on every request. So when MySQL comes back, the next request reconnects automatically.
