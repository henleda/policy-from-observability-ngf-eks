# Build Plan (EKS + NGF + Time Travel + Local LLM + XC Export)

## Phase 0 — Repo skeleton
- [ ] Add README + docs
- [ ] Add `scripts/` folder with placeholders
- [ ] Add `charts/` folder with Helm values placeholders

## Phase 1 — EKS + core observability
- [ ] EKS cluster created and kubeconfig working
- [ ] Cilium installed (Hubble enabled + relay + UI)
- [ ] Policy audit mode enabled
- [ ] Tetragon installed with enablePolicyFilter=true
- [ ] OTel Collector installed (filelog + OTLP + file exporter)

## Phase 2 — NGINX Gateway Fabric (Gateway API)
- [ ] Install Gateway API CRDs
- [ ] Install NGF via Helm
- [ ] Create GatewayClass + Gateway (LB on EKS)
- [ ] Deploy sample backends
- [ ] Create HTTPRoutes (path-based routing)
- [ ] Generate repeatable traffic via job

## Phase 3 — Data export scripts
- [ ] Export Hubble flows to out/flows.json
- [ ] Export OTel route records to out/routes.json
- [ ] (Optional) Export Tetragon events to out/tetragon.json

## Phase 4 — Normalize + Join
- [ ] Normalize flows into canonical tuples
- [ ] Normalize routes (route, upstream, status, ts)
- [ ] Join flows<->routes (time window + upstream + port)
- [ ] Produce out/joined.json and out/candidates.json

## Phase 5 — Rank + Propose
- [ ] Rank candidate allow rules (frequency/recency/coverage)
- [ ] Write out/candidates.md with evidence IDs and examples

## Phase 6 — Generate policy YAML
- [ ] Generate draft CiliumNetworkPolicy YAML (deterministic)
- [ ] Support canary selectors (opt-in label)

## Phase 7 — Time-travel replay
- [ ] Implement replay engine over historic flows
- [ ] Output replay_report.md and would_deny.json
- [ ] Integrate replay results into rank confidence

## Phase 8 — Local LLM explanations
- [ ] Produce policy_explained.md from evidence-only prompt
- [ ] Produce policy_risks.md from replay outputs

## Phase 9 — XC export (diffs + outcomes)
- [ ] Emit xc_events.jsonl (policy diffs + enforcement outcomes)
- [ ] Add shipping adapter stub (HTTP/S3/CloudWatch later)

Definition of Done:
- One command exports flows/routes, ranks candidates, runs replay, generates YAML.
- LLM generates explanation with evidence references.
- Canary enforcement works without breaking demo traffic.
- xc_events.jsonl is produced for dashboards.

