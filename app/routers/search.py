from fastapi import APIRouter
router = APIRouter(prefix="/api/search")

@router.post("/questions")
def search():
    return {"items": []}
