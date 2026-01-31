OUT=out

.PHONY: init export join rank replay generate explain xc clean

init:
	mkdir -p $(OUT)

export: init
	python3 scripts/export_flows.py --out $(OUT)/flows.json

join: init
	python3 scripts/parse_otel_routes.py --in $(OUT)/otel.jsonl --out $(OUT)/routes.json
	python3 scripts/join_flows_routes.py --flows $(OUT)/flows.json --routes $(OUT)/routes.json --out $(OUT)/joined.json

rank: init
	python3 scripts/rank_candidates.py --in $(OUT)/joined.json --out $(OUT)/candidates.json

replay: init
	python3 scripts/replay_policies.py --flows $(OUT)/flows.json --policy $(OUT)/generated-cnp.yaml --out $(OUT)/replay_report.md

generate: init
	python3 scripts/generate_cnp.py --candidates $(OUT)/candidates.json --out $(OUT)/generated-cnp.yaml

explain: init
	python3 scripts/explain_policy_local_llm.py --policy $(OUT)/generated-cnp.yaml --replay $(OUT)/replay_report.md --out $(OUT)/policy_explained.md

xc: init
	python3 scripts/export_xc_events.py --policy $(OUT)/generated-cnp.yaml --replay $(OUT)/replay_report.md --out $(OUT)/xc_events.jsonl

clean:
	rm -rf $(OUT)
