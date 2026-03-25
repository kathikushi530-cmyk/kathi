from fastapi import APIRouter
router = APIRouter(prefix="/api")

@router.post("/ingest/papers")
def ingest():
    return {"job_id": "demo"}
