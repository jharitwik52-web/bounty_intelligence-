from __future__ import annotations
import asyncio, os, uuid
from datetime import datetime, timezone
from typing import Any
from urllib.parse import urlparse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI(title="InterBiz Security Intelligence", version="0.1.0")
ASSESSMENTS: dict[str, dict[str, Any]] = {}
ALLOWED_HOSTS = {h.strip().lower() for h in os.getenv("ALLOWED_TARGET_HOSTS", "").split(",") if h.strip()}

class AssessmentRequest(BaseModel):
    target_url: HttpUrl
    authorization_confirmed: bool = False
    assessment_name: str = Field(default="Authorized application assessment", max_length=120)

def check_scope(url: str):
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if not host or not ALLOWED_HOSTS or host not in ALLOWED_HOSTS:
        raise HTTPException(403, "Target is not in ALLOWED_TARGET_HOSTS.")
    if parsed.scheme != "https":
        raise HTTPException(400, "Only HTTPS targets are accepted.")

async def run_agent(name: str, objective: str, context: dict):
    await asyncio.sleep(0)
    return {"agent": name, "objective": objective, "status": "awaiting_model_provider", "findings": []}

@app.get("/health")
async def health():
    return {"status": "ok", "service": "interbiz-security-intelligence", "version": "0.1.0"}

@app.post("/assessments")
async def create_assessment(request: AssessmentRequest):
    if not request.authorization_confirmed:
        raise HTTPException(400, "Confirm ownership or written authorization.")
    target = str(request.target_url)
    check_scope(target)
    aid = str(uuid.uuid4())
    record = {"id": aid, "name": request.assessment_name, "target_url": target,
              "status": "queued", "created_at": datetime.now(timezone.utc).isoformat(),
              "agents": [], "findings": [],
              "note": "Starter build. Model providers and test adapters are not connected."}
    ASSESSMENTS[aid] = record
    return record

@app.post("/assessments/{assessment_id}/tournament")
async def run_tournament(assessment_id: str):
    record = ASSESSMENTS.get(assessment_id)
    if not record:
        raise HTTPException(404, "Assessment not found.")
    objectives = [
        ("model_a", "Review application security architecture and trust boundaries."),
        ("model_b", "Review authentication, authorization and session design."),
        ("model_c", "Review input handling, API exposure and configuration."),
        ("independent_reviewer", "Challenge findings and identify evidence gaps.")
    ]
    outputs = await asyncio.gather(*(run_agent(n, o, {"target_url": record["target_url"]}) for n, o in objectives))
    record["agents"] = outputs
    record["status"] = "provider_setup_required"
    return {"assessment_id": assessment_id, "parallel_agents": outputs,
            "message": "Parallel orchestration is wired. Connect approved model providers and controlled test adapters for actual analysis."}

@app.get("/assessments")
async def list_assessments():
    return list(ASSESSMENTS.values())

@app.get("/assessments/{assessment_id}")
async def get_assessment(assessment_id: str):
    record = ASSESSMENTS.get(assessment_id)
    if not record:
        raise HTTPException(404, "Assessment not found.")
    return record
