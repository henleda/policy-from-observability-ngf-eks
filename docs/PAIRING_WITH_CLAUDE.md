# Pair Programming Guide (Claude Code)

This repo is intended to be built step-by-step while pairing with Claude Code.

## Working Agreements
- Keep changes small and commit frequently.
- Every commit should be runnable.
- Prefer scripts with `--help` and clear exit codes.
- Add minimal tests for parsing / ranking logic.

## Claude Code Prompt Template
Use this prompt at the start of each session:

> You are pair-programming on a repo that derives Kubernetes security policies from observability.
> Constraints:
> - Prefer simple Python (no heavy deps) unless justified.
> - Make changes in small commits.
> - Provide commands to run after each change.
> - Add a tiny test whenever we parse or transform data.
> - Never break existing scripts.
> Task:
> - Read docs/PLAN.md and implement the next unchecked item.

## How We’ll Measure Progress
- `make lint` passes (or `python -m compileall` if no lint)
- `scripts/export_flows.py` produces flows.json
- `scripts/parse_otel_routes.py` produces routes.json
- `scripts/join_flows_routes.py` produces joined.json
- `scripts/rank_candidates.py` prints top N candidates
- `scripts/generate_cnp.py` emits a valid CNP YAML

## Commit Message Style
- `chore:` tooling / formatting
- `feat:` new capability
- `fix:` bugfix
- `docs:` docs only

Examples:
- `feat: add hubble flow export script`
- `feat: join hubble flows with otel routes`
- `feat: generate draft cilium network policy`

## Session Checklist
- [ ] Pull latest
- [ ] Run unit tests
- [ ] Implement next PLAN item
- [ ] Run scripts end-to-end
- [ ] Commit

