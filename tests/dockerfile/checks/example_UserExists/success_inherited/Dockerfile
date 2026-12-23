FROM python:3.12 AS builder
USER app
FROM builder
COPY --from=builder /app /app
