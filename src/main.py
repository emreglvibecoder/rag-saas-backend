from fastapi import FastAPI
from src.api.routes import ingest, chat

app = FastAPI(title="Production RAG API", version="1.0.0")

# Router'ları ekle
app.include_router(ingest.router, prefix="/api/v1", tags=["Ingestion"])
app.include_router(chat.router, prefix="/api/v1", tags=["Chat & Search"])

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "RAG Pipeline"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=8000, reload=True)