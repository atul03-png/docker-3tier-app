# ──────────────────────────────────────────
# Frontend Dockerfile - Multi-stage Build
# Stage 1: HTML copy karo
# Stage 2: Final nginx image banao
# ──────────────────────────────────────────

# ── STAGE 1: Builder ──
FROM nginx:alpine AS builder

# Static HTML file copy karo
COPY index.html /usr/share/nginx/html/index.html

# ── STAGE 2: Final Image ──
FROM nginx:alpine

# curl chahiye health check ke liye
RUN apk add --no-cache curl

# Stage 1 se HTML copy karo
COPY --from=builder /usr/share/nginx/html/index.html /usr/share/nginx/html/index.html

# nginx.conf.template copy karo
# envsubst is template mein ${BACKEND_URL} replace karega
# Hardcoding nahi hai - env var se aata hai!
COPY nginx.conf.template /etc/nginx/templates/default.conf.template

# ── Non-root User (Security Bonus) ──
# Root user se nahi chalayenge
RUN addgroup -S appgroup && adduser -S appuser -G appgroup \
    && chown -R appuser:appgroup /var/cache/nginx /var/log/nginx /etc/nginx/conf.d \
    && touch /var/run/nginx.pid \
    && chown appuser:appgroup /var/run/nginx.pid

# Ab sirf appuser se chalega
USER appuser

# Nginx port
EXPOSE 80

# Health check - Frontend theek hai?
# Har 10 sec mein / check karega
HEALTHCHECK --interval=10s --timeout=3s --retries=3 \
    CMD curl -f http://localhost/ || exit 1

# Nginx start karo
CMD ["nginx", "-g", "daemon off;"]
