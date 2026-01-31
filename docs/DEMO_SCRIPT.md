# 10-Minute Demo Script

## Setup (before meeting)
- Cluster running with Cilium+Hubble, Tetragon, OTel Collector
- Sample app deployed + traffic generator running
- `out/` folder exists and writable

## 1) Show reality (2 min)
- Hubble UI: show service-to-service flows and verdicts
- Explain: "This is what the cluster actually does."

## 2) Show runtime context (2 min)
- Tetragon events: exec + network connect from a workload
- Explain: "This identifies which process initiated network calls."

## 3) Show intent (2 min)
- OTel logs/traces: NGINX requests by route and upstream
- Explain: "This approximates user intent and app topology."

## 4) Generate policy (2 min)
- Run:
  - `make export`
  - `make propose`
  - `make generate`
- Show `out/candidates.md` + `out/generated-cnp.yaml`

## 5) Apply safely (2 min)
- Apply in audit mode
- Show "would deny" summary (no breakage)
- Canary enforce single workload (label) and confirm traffic still passes

## Closing
- We reduce YAML guessing.
- We keep humans in approval loop.
- We can enforce gradually and rollback instantly.

