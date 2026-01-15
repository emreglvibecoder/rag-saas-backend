from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.services.rag_service import rag_service

router = APIRouter()

class ChatRequest(BaseModel):
    query: str

@router.post("/ask")
async def ask_question(request: ChatRequest):
    """
    Kullanıcı sorusunu alır, RAG pipeline'ından geçirir ve cevabı döner.
    """
    try:
        answer = await rag_service.generate_answer(request.query)
        return {"answer": answer}
    except Exception as e:
        # Hata detayını terminalde görmek için print edelim
        print(f"Hata: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))