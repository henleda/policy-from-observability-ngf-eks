# Architecture

## Data Sources
1) Cilium/Hubble (network flow events)
   - What: src/dst identity, L4 ports, verdict, time
   - Why: truth of network behavior

2) Tetragon (runtime exec + network + file events)
   - What: which processes initiate network connections, exec patterns
   - Why: adds "who did it" context to network flows

3) OpenTelemetry (NGINX access logs + app traces)
   - What: HTTP route/method/status and upstream service
   - Why: approximates user intent / app-level topology

## Processing Pipeline
- Export -> Normalize -> Join -> Rank -> Generate -> Apply(Audit) -> Canary -> Enforce

### Normalize
- Flow tuples become a canonical record
- Route records become canonical record

### Join
- Heuristics (initial):
  - match by upstream service name (from NGINX)
  - confirm by destination port in flows
  - constrain with time window (+/- 30s)
  - optionally match pod labels if available

### Rank
- Score = w1*frequency + w2*recency + w3*route_coverage - w4*ambiguity
- Output top N with evidence (sample flows + routes)

### Generate
- Output CiliumNetworkPolicy in YAML:
  - endpointSelector by labels
  - egress to services/namespace selectors
  - optional L7 HTTP rules (future)

## Safety Controls
- Policy audit mode first
- Canary selectors (opt-in label)
- GitOps rollback strategy

## Outputs
- `out/flows.json`
- `out/routes.json`
- `out/joined.json`
- `out/candidates.md`
- `out/generated-cnp.yaml`

