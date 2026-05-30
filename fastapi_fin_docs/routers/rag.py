from fastapi import APIRouter, Depends
from schemas import SearchQuery
from services.rag_service import search_and_rerank
from services.auth_service import get_current_user
from models import User

router = APIRouter(prefix="/rag", tags=["RAG & Semantic Search"])

@router.post("/search")
def search_documents(query: SearchQuery, current_user: User = Depends(get_current_user)):
    results = search_and_rerank(query.query, top_k=query.top_k)
    return {"results": results}