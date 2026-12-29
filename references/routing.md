# Routing, evaluation and evidence

## Eligibility before ranking
An agent candidate must have the required input modality, context, tools, permissions and available model. Cost and external-sharing approval are hard requirements, not score bonuses. Mark unavailable, skipped or awaiting consent explicitly. When a connector accepts text only, assign text review/advice, not image access or actual code execution. If only the lead is eligible, execute locally and disclose the lack of independent agents only when it matters.

## Provisional task profiles
These are hypotheses, not fixed vendor rankings.
| Task | First routing consideration | Validation |
| --- | --- | --- |
| Architecture & planning | Lead with project context; independent text specialist for critique | Requirements and design constraints |
| Coding, debugging, deployment | Agent with actual repo, runtime and authorized tools; external text model for bounded review | Compile/lint/tests and observed behavior |
| Code/security review | Independent eligible model with minimal sanitized code; lead verifies | Reproduce findings, verify fixes and false positives |
| Document analysis | Model/tool with input access and enough context | Check quotes/figures against original |
| Image/audio/video | Tool exposing real modality, not brand capability alone | Inspect original and verify output |
| Research | Verified current source access; external model can propose hypotheses or queries | Primary sources and citations |
| Writing | Match style, audience and language; independent editorial pass if valuable | User requirements and factual accuracy |
| Data/math | Deterministic calculation/local execution when possible; specialist for alternative methods | Recompute and verify units/data |
| High-stakes | Lead verifies with authoritative sources and appropriate limits | Qualified evidence; no AI-vote substitution |

## Track evidence
Use observations by actual provider + model/version + tool capabilities + task class. Include date, independent verification result, comparable rubric, observed latency and usage when available. Record errors/timeouts separately; lack of evidence is unknown, not zero. Prefer at least three comparable verified observations before describing a ranking as measured; otherwise provisional. Reassess after model/tool changes or changed workload. Don't persist raw prompts or answers.

Default score weights (0–100 per observed criterion): accuracy 30%, task completion 25%, reasoning quality 20%, cost efficiency 15%, response speed 10%. Adjust weights to user priorities; define common scoring criteria before benchmarking. Accuracy measures correctness against reference/tests; completion counts acceptance criteria; reasoning quality measures evidence, relevant constraints and sound explanation (not private reasoning); cost efficiency and speed compare observed usage and latency against the same task/budget targets. Unknown fields stay null. Use the bundled rank_agents.py only with comparable measured evidence; it renormalizes observed weights, shows coverage, and avoids ranking candidates with inadequate evidence as definitive. Missing evidence never implies competence or cost-free usage. Use results as evidence, not automatic authorization.

## Benchmark protocol
1. Obtain consent for each exact external prompt and credit use where applicable.
2. Use non-sensitive, representative tasks: a deterministic calculation with known solution; a small code review with a planted defect; a bounded writing brief with explicit constraints; or a document excerpt with verified answers.
3. Give independently evaluated agents equivalent inputs and acceptance criteria, minimizing context leakage. Do not provide gold answers; do not allow agents to see each other's responses in competitive mode.
4. Evaluate against a prepared answer key/tests/criteria; record measured scores and usage/latency if observed. Exclude missing capability or blocked cases from quality averages, but record availability failure separately.
5. Do not infer superiority from a single task, different model versions, or different tools. If evidence is sparse, label results provisional. Avoid extra paid benchmarking unless specifically authorized.

## Suggested work package record
- ID, task class, objective, owner (actual provider/model/tool), input scope, dependencies, expected output, acceptance criteria, cost and sharing approvals, status, evidence/checks, reported usage/latency, errors or uncertainty.
- For comparison, add common evaluation rubric and known evidence gaps. Plan independent tasks in parallel only when supported; keep dependent tasks ordered.
- In final report distinguish execution from advice, reviewed from verified, and prototype from production outcome.
