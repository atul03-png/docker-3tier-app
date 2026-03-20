# ──────────────────────────────────────────
# Backend Dockerfile - Multi-stage Build
# Stage 1: Dependencies install karo
# Stage 2: Sirf zaroori cheez copy karo
# Isse image size kam hoti hai!
# ──────────────────────────────────────────

# ── STAGE 1: Builder ──
FROM python:3.12-alpine AS builder

WORKDIR /app

# Build ke liye zaroori tools (sirf stage 1 mein)
RUN apk add --no-cache gcc musl-dev

# Pehle requirements copy karo (cache optimization)
# Agar requirements nahi badli toh pip dobara nahi chalega
COPY requirements.txt .

# Dependencies install karo /install folder mein
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ── STAGE 2: Final Image ──
FROM python:3.12-alpine

WORKDIR /app

# Sirf curl chahiye (health check ke liye)
RUN apk add --no-cache curl

# Stage 1 se sirf installed packages copy karo
# gcc, musl-dev etc. final image mein nahi aayenge!
COPY --from=builder /install /usr/local

# App code copy karo
COPY app.py .

# ── Non-root User (Security Bonus) ──
# Root user se nahi chalayenge container
# appgroup banao, appuser banao, /app ki ownership do
RUN addgroup -S appgroup && adduser -S appuser -G appgroup \
    && chown -R appuser:appgroup /app

# Ab sirf appuser se chalega
USER appuser

# Flask port
EXPOSE 5000

# Health check - Backend theek hai?
# Har 10 sec mein /health endpoint check karega
HEALTHCHECK --interval=10s --timeout=5s --retries=5 \
    CMD curl -f http://localhost:5000/health || exit 1

# App start karo
CMD ["python", "app.py"]
