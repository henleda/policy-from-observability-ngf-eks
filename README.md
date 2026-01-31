# Policy from Observability (Hubble + Tetragon + OTel + NGINX)

Goal: derive *safe* CiliumNetworkPolicies (CNP) and Tetragon TracingPolicies from real traffic + runtime behavior, with an observe → audit → enforce loop.

This repo is a demo scaffold:
- **Cilium + Hubble** for network flow observability + policy audit loop
- **Tetragon** for process/runtime observability + staged enforcement
- **OpenTelemetry Collector** to ingest NGINX access logs and app traces
- Small scripts to:
  - export flows
  - join flows ↔ routes
  - rank candidate policies
  - output draft CNP YAML

## Quick Start
1) Create a cluster (kind or EKS) and install:
- Cilium (Hubble enabled)
- Tetragon (policy filter enabled)
- OTel Collector (filelog + OTLP)

2) Deploy sample app:
- NGINX front-end (access logs -> file)
- 2-3 backend services (simple HTTP endpoints)

3) Generate policies:
- Export Hubble flows
- Parse OTel logs (routes)
- Join and rank
- Generate draft CNP
- Apply in **audit mode** first
- Canary enforce

## Repo Structure
- `docs/` narrative + architecture + demo script
- `charts/` Helm values for cilium, tetragon, otel
- `nginx/` sample configs and manifests
- `scripts/` CLI helpers and policy generator

## Safety Notes
- Start with **policy audit mode** (no enforcement).
- Narrow scope by namespace and workload labels.
- Canary enforce one workload at a time.
- Always keep a rollback path (git revert / kubectl delete).

## Demo Outcome
Within ~60–90 minutes:
- Show observed traffic in Hubble UI
- Show runtime exec/network events in Tetragon
- Show HTTP route telemetry via OTel
- Generate a draft CNP from reality
- Enforce on a canary workload and prove no user impact

