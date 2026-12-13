# InterBiz Security Intelligence MVP

## Current build
- FastAPI service with health, assessment creation, listing and detail endpoints.
- Explicit authorization confirmation and exact host allowlist before an assessment can be queued.
- Parallel agent orchestration interface for independent analysis roles.
- Model providers are not yet configured. No live probing or exploit execution occurs in this starter build.

## Next engineering steps
1. Connect model providers using environment secrets.
2. Persist assessment state in PostgreSQL.
3. Add n8n orchestration and result collection.
4. Add passive asset inventory and code analysis integrations.
5. Add isolated lab validation, evidence records and independent review.
6. Benchmark multiple models on fixed authorized applications.

## Safety
Only assess owned assets, written client engagements, or explicitly authorized bug bounty scope. Keep allowlists narrow and protect credentials and undisclosed vulnerability details.
