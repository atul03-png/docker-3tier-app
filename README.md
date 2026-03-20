# 🐳 Docker 3-Tier Application
**FiftyFive Technologies · DevOps Intern Assignment**

---

## Architecture
```
Browser → Nginx:80 → /api → Flask:5000 → MySQL:3306
```

## Setup

```bash
# 1. .env already ready hai, bas run karo:
docker compose up --build

# 2. Browser mein kholo:
http://localhost
```

## Test karo

```bash
curl http://localhost/api/
curl http://localhost/api/health
```

## Logs dekhna

```bash
docker compose logs -f
```

## Failure Scenario (MySQL restart)

```bash
docker restart fiftyfive_db
```

- Backend connection lost karta hai
- Retry logic se automatically reconnect ho jaata hai
- Recovery time: ~20-25 seconds

## Features
- ✅ Multi-stage Docker builds (bonus)
- ✅ Non-root USER (bonus)
- ✅ Health checks (teeno services)
- ✅ Dynamic Nginx config via envsubst
- ✅ MySQL wait + retry logic
- ✅ Named volume for persistence
- ✅ Custom Docker network
