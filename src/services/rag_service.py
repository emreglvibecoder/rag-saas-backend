from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from langchain_groq import ChatGroq
# GÜNCELLEME: Importlar langchain_core altına taşındı
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from src.core.config import settings

class RAGService:
    def __init__(self):
        # 1. Embedding Modeli
        self.embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
        
        # 2. Qdrant Bağlantısı
        self.client = QdrantClient(url=settings.QDRANT_URL)
        self.vector_store = QdrantVectorStore(
            client=self.client,
            collection_name=settings.QDRANT_COLLECTION,
            embedding=self.embeddings,
        )
        
        # 3. LLM Tanımlaması (Groq)
        self.llm = ChatGroq(
            temperature=0, 
            model_name="llama-3.3-70b-versatile", 
            api_key=settings.GROQ_API_KEY
        )

        # 4. Prompt Şablonu
        self.prompt_template = ChatPromptTemplate.from_template("""
        Sen yardımcı bir asistansın. Aşağıdaki bağlamı (context) kullanarak soruyu cevapla.
        Sadece verilen bağlamdaki bilgiyi kullan. Eğer bağlamda cevap yoksa "Bilmiyorum" de.
        
        Bağlam:
        {context}
        
        Soru: {question}
        
        Cevap:
        """)

    async def generate_answer(self, query: str):
        """
        Zincir: Soru -> Vektör Arama -> Prompt -> LLM -> Cevap
        """
        # En alakalı 3 parçayı getir
        retriever = self.vector_store.as_retriever(search_kwargs={"k": 3})
        
        # LangChain Zinciri (LCEL)
        chain = (
            {"context": retriever, "question": RunnablePassthrough()}
            | self.prompt_template
            | self.llm
            | StrOutputParser()
        )
        
        print(f"🤖 Llama-3 Cevaplıyor: {query}")
        response = chain.invoke(query)
        return response

# Servisi başlat
rag_service = RAGService()