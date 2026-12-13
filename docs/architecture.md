# InterBiz Security Intelligence MVP

## Architecture
- FastAPI application owns assessment lifecycle and orchestration.
- Python asyncio task orchestration runs independent analysis workers concurrently.
- Model provider adapters will be connected directly to the application.
- PostgreSQL will persist assessments, findings, evidence and model evaluations.
- A retrieval layer will provide validated security knowledge and application memory.
- Isolated lab adapters will validate findings without touching unauthorized systems.

## Current build
- Health endpoint.
- Assessment creation with explicit authorization confirmation and exact host allowlist.
- Parallel four role agent orchestration interface.
- Assessment listing and detail endpoints.
- Docker container configuration.

## Next engineering steps
1. Implement provider adapters and secure environment based secrets.
2. Add persistent PostgreSQL storage.
3. Add task queue and worker process for durable concurrent runs.
4. Add passive asset inventory and source code analysis integrations.
5. Add isolated lab validation, evidence records and independent review.
6. Add model tournament evaluation using fixed authorized benchmark applications.

## Safety
Only assess owned assets, written client engagements, or explicitly authorized bug bounty scope. Keep allowlists narrow. Protect credentials and undisclosed vulnerability details.
