# Local LLM for Natural Language Explanations

Goal:
Take ranked candidates + generated YAML and produce:
- "What does this policy do?"
- "Why do we need it?"
- "What might break?"
- "How confident are we?"

## MVP architecture
Inputs:
- `out/candidates.json` (ranked allow suggestions with evidence)
- `out/replay_report.md` (time-travel results)
- `out/generated-cnp.yaml` (draft policy)
- (optional) sample flows/routes for citations

LLM outputs:
- `out/policy_explained.md` (human-readable)
- `out/policy_risks.md` (breakage + mitigations)
- `out/policy_summary.json` (structured for dashboards)

## Recommended approach
- Use a small local model runner (Ollama or llama.cpp)
- Keep prompts deterministic, short, and structured
- Do not let the LLM invent facts: require it to cite evidence IDs from candidates/replay

## Prompt pattern (template)
System:
"You are a security policy explainer. Only use provided evidence. If unknown, say unknown."

User:
1) Here are ranked candidates with evidence IDs:
   ...
2) Here is replay report:
   ...
3) Here is policy YAML:
   ...

Task:
- Explain in 10 bullets what policy allows/denies
- List top 5 risks (from replay)
- Provide 3 suggested exceptions if replay indicates breakage
- Provide a confidence score 0-100 and why

## Guardrails
- Evidence-only constraint: every claim must reference an evidence ID
- If no evidence, the output must say "insufficient evidence"
- Never output kubectl commands unless explicitly asked

## Demo moment
Show a diff:
- YAML on left
- LLM explanation on right
- Replay-based risks beneath

