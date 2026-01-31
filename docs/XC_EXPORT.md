# Export Enforcement Diffs into F5 XC Dashboards

Goal:
When we move from audit -> canary -> enforce, export:
- policy diffs (what changed)
- enforcement outcomes (drops, audits)
- top impacted routes/services
into a dashboard or telemetry pipeline that fits F5 XC.

## What XC gives us (primitives)
XC has a telemetry system for logs/metrics/traces and supports exporting logs externally via Global Log Receiver (GLR).
Ref (concept + GLR targets): https://community.f5.com/kb/technicalarticles/getting-started-with-f5-distributed-cloud-xc-telemetry/342298

There are also community references for:
- logs integration patterns (e.g., Loki) 
- metrics via Service Graph API -> Prometheus
Refs:
- https://community.f5.com/kb/technicalarticles/f5-distributed-cloud-telemetry-logs---loki/342455
- https://community.f5.com/kb/technicalarticles/f5-distributed-cloud-telemetry-metrics---prometheus/342459

## Proposed integration patterns (pick one for MVP)

### Pattern A: Export our policy/enforcement events to a system XC already integrates with
1) We emit JSON events from this repo:
   - policy diff (git-like patch)
   - replay summary
   - enforcement stats (audit/deny counts)
2) Ship those to:
   - CloudWatch / S3 / HTTP receiver (your choice)
3) In XC dashboards, you point to that telemetry backend or correlate by app/service naming.

This aligns with GLR/export approaches.

### Pattern B: Publish metrics from our pipeline and visualize in Grafana alongside XC telemetry
- Emit Prometheus metrics:
  - policy_candidate_count
  - replay_would_deny_total
  - cilium_audit_verdict_total
  - cilium_drop_verdict_total
- Grafana can show:
  - "policy rollout health"
  - "top denied flows after enforce"
- XC telemetry metrics can be pulled via Service Graph API -> Prometheus pattern (separate but comparable)

## What we should export (schema)
### policy_diff event
- timestamp
- policy_name
- selector (labels)
- mode: audit|canary|enforce
- added_rules: []
- removed_rules: []
- sha (git commit)
- confidence score

### enforcement_outcome event
- timestamp
- selector
- verdict_counts:
  - audit_allow
  - audit_would_deny
  - enforced_drop
- top_drops: list of {src,dst,port,count}
- top_routes_impacted (if join available)

## Demo moment
- "Here’s the policy diff and rollout mode change"
- "Here’s the deny impact (from replay), and what happened after enforcement"
- "Here’s that trend on a dashboard"

## Next step in code
Implement `scripts/export_xc_events.py` that writes JSON Lines suitable for shipping:
- out/xc_events.jsonl

Shipping mechanism can be added later (Fluent Bit / OTel exporter / HTTP POST).

