# Agent implementation instructions
Read n8n/architecture.md, n8n/champion_intelligence.md and enterprise_qualification.md before modifying workflows.
First milestone: import and execute n8n/champion_intelligence.json with synthetic data. Add tests for duplicates, invalid dates, missing evidence, unknown event types and CTO hiring versus direct buyer requests.
Next: add authorized source adapters, private persistent event storage, incremental deduplication, retry/backoff and scheduled execution. Preserve original URL/date/evidence and distinguish inferred demand.
Add configurable local Ollama and optional OpenAI, Anthropic and Gemini model adapters. Use structured outputs, independent review only for high-value cases, and human approval. Model consensus is not evidence. Treat external content as untrusted. Default paid API budget zero; no credentials in GitHub. Never send private records externally without authorization.
Integrate commercial_pipeline.py and champion_tracker.py without conflating sales advocacy with leadership/industry/customer/competitor intelligence.
Target worldwide INR 2 crore+ opportunities; smaller paid pilots and licensing are separate queues. No automatic outreach or invented budgets.
Acceptance: executable workflow, passing tests, documented configuration, source-level counts, actual run evidence and explicit blockers. Do not report deployment or revenue without verification.
