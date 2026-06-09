
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import Dict, List
from uuid import uuid4
from datetime import datetime, timezone
from graph.workflow import run_workflow

app = FastAPI(
    title="Autonomous Software Engineer API",
    description="Turns natural-language product requirements into architecture assets.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class RequirementRequest(BaseModel):
    requirement: str = Field(..., min_length=20, max_length=6000)

class GenerationRecord(BaseModel):
    id: str
    created_at: str
    requirement: str
    result: Dict

history: List[GenerationRecord] = []

@app.post("/generate")
async def generate(req: RequirementRequest):
    result = run_workflow(req.requirement)
    record = GenerationRecord(
        id=str(uuid4()),
        created_at=datetime.now(timezone.utc).isoformat(),
        requirement=req.requirement,
        result=result,
    )
    history.insert(0, record)
    del history[25:]
    return record

@app.get("/generations", response_model=List[GenerationRecord])
async def list_generations():
    return history

@app.get("/generations/{generation_id}", response_model=GenerationRecord)
async def get_generation(generation_id: str):
    for record in history:
        if record.id == generation_id:
            return record
    raise HTTPException(status_code=404, detail="Generation not found")

@app.get("/health")
async def health():
    return {"status": "ok", "service": "autonomous-software-engineer"}
