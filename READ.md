# 🚀 Production-Ready RAG Pipeline (SaaS Backend)

Bu proje, büyük ölçekli doküman analizi ve soru-cevap (Q&A) sistemleri için geliştirilmiş, ölçeklenebilir ve asenkron çalışan bir **Retrieval-Augmented Generation (RAG)** backend servisidir.

Geleneksel chatbotların aksine, **Event-Driven (Olay Güdümlü)** bir mimari kullanarak dosya işleme süreçlerini arka planda yönetir ve sistemi kilitlemez.

## 🏗️ Mimari ve Teknolojiler

Proje **Microservices** prensiplerine uygun olarak tasarlanmıştır:

* **API Gateway:** FastAPI (Python) - Yüksek performanslı asenkron endpointler.
* **Asenkron Worker:** Celery & Redis - PDF işleme (Ingestion) gibi ağır yükleri arka planda yönetir.
* **Vector Database:** Qdrant (Docker) - Semantik arama için optimize edilmiş vektör veritabanı.
* **LLM Integration:** LangChain & Groq (Llama-3) - Context-Aware cevap üretimi.
* **Observability:** LangSmith - Token kullanımı ve zincir takibi (Tracing).

## ⚡ Özellikler

- [x] **Asenkron Ingestion Pipeline:** Kullanıcı beklemeden büyük dosyalar arka planda işlenir.
- [x] **Hybrid Search:** Vektör benzerliği ile dokümanları milisaniyeler içinde bulur.
- [x] **State-of-the-Art LLM:** Llama-3 70B modeli ile yüksek doğrulukta cevaplar.
- [x] **Dockerized:** Tüm altyapı (Redis, Qdrant) tek komutla ayağa kalkar.
- [x] **Observability Ready:** LangSmith entegrasyonu ile üretim ortamında izlenebilir.

## 🛠️ Kurulum

### Gereksinimler
* Docker & Docker Compose
* Python 3.10+

### 1. Repoyu Klonlayın
```bash
git clone [https://github.com/KULLANICI_ADIN/rag-saas-backend.git](https://github.com/KULLANICI_ADIN/rag-saas-backend.git)
cd rag-saas-backend