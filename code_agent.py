
def generate_backend(requirement, analysis):
    primary = analysis["entities"][0].replace("-", "_")
    return f'''from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from uuid import UUID

router = APIRouter(prefix="/api/{primary}", tags=["{primary}"])

class {primary.title().replace("_", "")}Create(BaseModel):
    title: str = Field(..., min_length=2, max_length=180)
    metadata: dict = Field(default_factory=dict)

class {primary.title().replace("_", "")}Update(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=180)
    status: str | None = None
    metadata: dict | None = None

@router.get("")
async def list_records(workspace_id: UUID, limit: int = 25, offset: int = 0):
    return {{"items": [], "limit": limit, "offset": offset, "workspace_id": workspace_id}}

@router.post("", status_code=201)
async def create_record(payload: {primary.title().replace("_", "")}Create):
    return {{"id": "generated-id", **payload.model_dump(), "status": "draft"}}

@router.patch("/{{record_id}}")
async def update_record(record_id: UUID, payload: {primary.title().replace("_", "")}Update):
    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="No updates supplied")
    return {{"id": record_id, **updates}}
'''
