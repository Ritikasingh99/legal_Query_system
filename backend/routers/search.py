from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..vector import search_legal

router = APIRouter(prefix="/search", tags=["search"])

class Query(BaseModel):
    description: str
    # optional maximum number of results to return; defaults to 5
    limit: int = 5
    # minimum similarity score to include (0.0-1.0)
    threshold: float = 0.0

@router.post("/", response_model=dict)
async def query_law(q: Query):
    try:
        result = await search_legal(q.description, limit=q.limit, threshold=q.threshold)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
