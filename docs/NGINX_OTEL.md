# NGINX + OpenTelemetry Notes

## Objective
Emit route + upstream information from NGINX so we can correlate:
- HTTP route intent
- upstream service identity
- network flows

## Minimal NGINX access log requirements
Log fields:
- request method + path
- status
- upstream addr/service
- request_time
- correlation id if available

## Suggested log format
- Keep it simple JSON-ish if possible to parse.
- If using plain text, ensure delimiter stability.

## Optional (advanced)
- Add trace context propagation headers (traceparent)
- Enable OTLP exporter from app services (not mandatory for MVP)

