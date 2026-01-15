import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings # DEĞİŞİKLİK BURADA
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http import models
from src.core.config import settings

def process_pdf(file_path: str, filename: str):
    """
    PDF işleme hattı (Local Embedding versiyonu)
    """
    print(f"📥 İşlem başladı: {filename}")

    # 1. PDF Yükleme
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    
    # 2. Chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    splits = text_splitter.split_documents(docs)
    
    for doc in splits:
        doc.metadata["source"] = filename
    
    print(f"✂️  Doküman {len(splits)} parçaya bölündü.")

    # 3. Embedding (HUGGINGFACE)
    # Model bilgisayarında çalışacak (CPU kullanır, biraz daha yavaş olabilir ama bedavadır)
    print("🧠 Embedding modeli yükleniyor (Local)...")
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # 4. Qdrant Bağlantısı
    client = QdrantClient(url=settings.QDRANT_URL)

    # DİKKAT: HuggingFace modelinin vektör boyutu 384'tür (OpenAI 1536 idi)
    if not client.collection_exists(settings.QDRANT_COLLECTION):
        print(f"📦 Yeni koleksiyon oluşturuluyor: {settings.QDRANT_COLLECTION}")
        client.create_collection(
            collection_name=settings.QDRANT_COLLECTION,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
        )

    # Veriyi yükle
    print("💾 Vektörler veritabanına yazılıyor...")
    QdrantVectorStore.from_documents(
        documents=splits,
        embedding=embeddings,
        url=settings.QDRANT_URL,
        collection_name=settings.QDRANT_COLLECTION
    )
    
    print(f"✅ {filename} başarıyla işlendi ve kaydedildi!")
    return {"status": "success", "chunks": len(splits)}