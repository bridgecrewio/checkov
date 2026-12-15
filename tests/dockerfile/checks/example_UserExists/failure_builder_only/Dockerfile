FROM python:3.12 AS builder
USER app
FROM python:3.12-slim
COPY --from=builder /app /app
