from fastapi import APIRouter
router = APIRouter(prefix="/api/papers")

@router.post("/generate")
def generate():
    return {"paper": []}
