# Super Agent

**Adaptive multi-agent AI orchestration**

Super Agent coordinates ChatGPT, Google Gemini, Anthropic Claude, and other authorized AI providers as a collaborative team. It analyzes requests, assigns responsibilities based on actual model capabilities and available tools, evaluates contributions, and delivers a unified, evidence-checked result.

## Capabilities

- Guided provider onboarding, secure credential setup, and connection verification.
- Adaptive routing based on task requirements, model capabilities, observed quality, cost, latency, and availability.
- Task decomposition, accountable ownership, independent review, and structured result integration.
- Evidence-based evaluation and comparable performance scoring across agents.
- Graceful fallback when a provider is unavailable, lacks credits, or cannot meet task requirements.
- Explicit approval for external sharing and potential paid API usage.
- Provider-independent orchestration with support for additional authorized integrations.

## Execution modes

| Mode | Function |
| --- | --- |
| Smart | Select the most suitable available agent or combination of agents. |
| Collaborative | Divide responsibilities and combine independent deliverables. |
| Competitive | Compare independently generated results against common criteria. |
| Expert review | Assign an executor and an independent reviewer. |
| Economy | Prioritize free or already-authorized resources and minimize unnecessary calls. |

## Usage

Invoke the skill in a compatible AI environment:

> Use Super Agent to coordinate an architecture review, assign the best available agents, and validate the final recommendations.

The skill discovers available provider tools and guides missing connections. External integrations need their own credentials and, where applicable, API credits. It does not include credentials, guarantee model access, or perform unapproved paid requests. Provider capabilities depend on the actual connected model and tools.

## Skill components

- `SKILL.md` — orchestration, task routing, supervision, and final validation.
- `references/providers.md` — provider onboarding and connection guidance.
- `references/routing.md` — evaluation criteria and routing procedures.
- `scripts/rank_agents.py` — evidence-based candidate scoring for comparable observations.

## License

[MIT](LICENSE) · Haidar Majd Merhej
