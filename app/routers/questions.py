from fastapi import APIRouter
router = APIRouter(prefix="/api/questions")

@router.get("")
def get_q():
    return {"items": []}
