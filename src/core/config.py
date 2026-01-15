import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
    QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION_NAME", "company_docs")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    UPLOAD_DIR = "uploads"
    
    # EKSİK OLAN SATIR BU:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

settings = Settings()

# Upload klasörünü oluştur (yoksa)
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)