# Claude Code Task Queue (do in order)

1) Create Makefile targets:
   - make export
   - make join
   - make rank
   - make replay
   - make generate
   - make explain
   - make xc

2) Implement scripts with CLI + tests:
   - scripts/export_flows.py
   - scripts/parse_otel_routes.py
   - scripts/join_flows_routes.py
   - scripts/rank_candidates.py
   - scripts/replay_policies.py
   - scripts/generate_cnp.py
   - scripts/explain_policy_local_llm.py (runner-agnostic)
   - scripts/export_xc_events.py

3) Add fixtures under testdata/:
   - hubble sample json
   - otel jsonl sample
   - expected joined output
   - expected policy yaml (golden file)

Rules:
- Small commits.
- Each script has --help.
- Each script has at least one unit test if it parses/transforms data.
- No enforcement by default. Audit/canary only.

