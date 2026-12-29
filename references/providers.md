# Provider onboarding and connection workflow

## Universal discovery

- Discover actual installed tools using the host's tool registry; prefer existing first-party or authorized connectors over new infrastructure.
- For missing providers, check the connector/plugin directory if supported (read its management skill first). Ask the user which integrations to create; allow skipping. Do not assume every host can create native plugins, run local MCP servers or host sites.
- For ChatGPT, look for Gemini Connect and Claude Connect or equivalent tools. Call a status/check tool without sending prompt content. Use the tool's exact current schema; do not hard-code user-specific project IDs or URLs. Do not assume a previous connector is available on another account.
- If there is an existing site/plugin, repair its configuration rather than creating a duplicate. If a fresh chat is needed for new tools, explain that simply.
- When no connector exists but Sites supports an owner-private MCP server, read and follow the Sites skill, MCP and identity/secrets references. On user approval, create a private provider-specific Site that exposes a read-only status tool plus a narrowly scoped text inference tool. Use current official provider API docs for supported models, endpoints, authentication and pricing. Set timeouts and explicit input/output limits, no automatic retry or fallback, no prompt history, no raw provider error payloads containing sensitive data. Keep runtime secret server-side. Require explicit per-call external sharing and, if chargeable/uncertain, credit-usage approval. Publish privately, verify plugin registration/install, then test only as authorized.
- If Sites/MCP is unavailable, offer a supported local MCP or authorized external app path. A skill is instructions, not API access: do not claim a provider can be connected without the necessary host tools, credential configuration and billing.
- Keep API credentials out of chats, tool outputs, source code, client bundles, logs, files and durable skill preferences. Guide the user to their provider UI and trusted secret entry interface; never request a key pasted in chat. Check masked status, not the key.
- Never activate auto-reload, purchase credits, enable billing, or send a test prompt without the requisite user authorization. Separate billing from web chat subscriptions. Provider-side billing caps are primary; request limits are not a cumulative cost cap.

## ChatGPT/host agent
Use current host model and discovered local/connected tools. Attribute only actual executed work. No additional API key is necessary to use the host's native model/tools.

## Gemini
- Google AI Studio API keys: https://aistudio.google.com/apikey
- Official model/API docs: https://ai.google.dev/gemini-api/docs
- Pricing/tiers: https://ai.google.dev/gemini-api/docs/pricing
- Existing Gemini Connect convention: status tool reports api_key_configured, free_project_confirmed, ready, model; ask tool takes prompt and approved_external_sharing. Use the actual discovered schema, not assumptions. Site runtime variables are GEMINI_API_KEY (secret) and GEMINI_FREE_PROJECT_CONFIRMED=true only for a verified unbilled dedicated project.
- For new connector select a currently available authorized model from official docs and validate exact API requirements. A free tier is subject to model eligibility, project billing, quota and data terms; do not promise zero charges. Avoid sensitive material, especially on free-tier services.
- Guide user to create key, configure secrets in Site settings, republish unchanged saved version if required, check status, then get explicit approval for an exact harmless test prompt, e.g. "Reply with Gemini connection successful." If successful record actual model/response; if error show sanitized diagnosis.

## Claude
- Claude Console API keys: https://platform.claude.com/settings/keys
- Billing: https://platform.claude.com/spending/billing
- Official model/API docs: https://platform.claude.com/docs
- Existing Claude Connect convention: ANTHROPIC_API_KEY (secret), CLAUDE_USAGE_ENABLED=true when user has reviewed API billing. Status tool reports api_key_configured, usage_enabled, ready, model. Ask tool takes the exact prompt, approved_external_sharing, approved_credit_usage. Use actual tool schema.
- The regular chat subscription and API usage are distinct; current credits/plan eligibility vary. If the provider has no balance, do not retry a paid request or assume free access. Keep installed but dormant; continue with eligible agents. For a fresh connector select a current authorized low-cost model using official docs and verify endpoint/schema; never claim a model is working from documentation alone.
- When guiding key generation, if the Console asks where code runs and the integration uses an API key, select the option for tools requiring an API key (e.g. "Somewhere else"). Store as secret, republish, check status, and ask approval of both the exact harmless test prompt and its potential credit usage. Only report live success from a real result.

## Other providers
Discover available integration and current official docs. Determine available transport, supported modalities/tools, credential method, cost/billing, data terms, model/version, timeout/limits and consent policy. Create a new adapter only after approval; keep provider-specific setup separate from routing.
