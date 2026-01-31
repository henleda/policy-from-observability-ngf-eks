# eBPF Time-Travel Back-Testing (Policy Replay)

Goal:
Before enforcing a policy, "replay" it against historic observed behavior and answer:
- What would be denied?
- Which workloads/routes would break?
- What exceptions do we need?

## Core idea
We treat historic Hubble flows + (optional) Tetragon runtime events as a "flight recorder".
Then we simulate candidate policies against those events, producing:
- deny-set (what would have dropped)
- coverage (what is explicitly allowed)
- ambiguity (unmatched flows, unknown identities)

## MVP (1-week) approach
### Data we already have
- Hubble: src identity, dst identity, port/proto, verdict, timestamp
- OTel: http route, upstream service, timestamp
- (Optional) Tetragon: process exec/network connect metadata

### Replay algorithm (simple + useful)
1) Load historic flow records for last N hours/days.
2) Compile policy into matchers:
   - endpointSelector labels (src scope)
   - allowed egress/ingress peers
   - allowed ports/protos
3) For each historic flow:
   - if in-scope of selector: evaluate allow rules
   - classify: ALLOW | WOULD_DENY | OUT_OF_SCOPE
4) Aggregate:
   - top WOULD_DENY by (src,dst,port)
   - top WOULD_DENY by route (if join exists)
   - time histogram of deny impact

### Outputs
- `out/replay_report.md`
- `out/would_deny.json` (machine readable)

## "Time travel" UX
- Choose a window: last 1h, 24h, 7d
- Preview:
  - "top 10 flows that would be denied"
  - "top 10 routes that would break"
  - "confidence score" on each candidate allow rule
- Suggest exceptions automatically (but keep human approval)

## Stretch goal (eBPF-native)
Instead of only replaying exported logs, capture richer context:
- service identities, DNS names (if available)
- process initiating connect (from Tetragon)
- SNI/HTTP metadata (where available)

But: MVP is log-based replay; it’s still eBPF-derived truth.

## Demo moment
Show:
1) a candidate policy
2) replay output: "would deny 3 flows"
3) add 1 exception
4) replay: "0 would deny"
5) only then enforce canary

