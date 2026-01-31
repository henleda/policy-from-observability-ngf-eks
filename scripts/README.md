# Scripts

Each script:
- supports `--help`
- exits non-zero on error
- does NOT enforce policies by default
- is safe to run repeatedly

Pipeline order:
1) export_flows.py
2) parse_otel_routes.py
3) join_flows_routes.py
4) rank_candidates.py
5) generate_cnp.py
6) replay_policies.py
7) explain_policy_local_llm.py
8) export_xc_events.py

