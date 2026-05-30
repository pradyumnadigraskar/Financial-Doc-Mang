import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from qdrant_client import QdrantClient
from config import settings

# NEW IMPORT: Qdrant was moved to its own package
from langchain_qdrant import QdrantVectorStore

# Initialize Gemini Embeddings
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001     ",
    google_api_key=settings.GEMINI_API_KEY
)

# Initialize Qdrant
qdrant_client = QdrantClient(url=settings.QDRANT_URL)
COLLECTION_NAME = "financial_docs"

def index_document(file_path: str, document_id: int, metadata: dict):
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    
    # Chunking for financial context
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    chunks = text_splitter.split_documents(pages)
    
    # Inject metadata
    for chunk in chunks:
        chunk.metadata.update(metadata)
        chunk.metadata["document_id"] = document_id

    # Store in Qdrant (Updated to QdrantVectorStore)
    QdrantVectorStore.from_documents(
        chunks,
        embeddings,
        url=settings.QDRANT_URL,
        collection_name=COLLECTION_NAME,
        force_recreate=False
    )
    return len(chunks)

def remove_document(document_id: int):
    qdrant_client.delete(
        collection_name=COLLECTION_NAME,
        points_selector={"filter": {"must": [{"key": "document_id", "match": {"value": document_id}}]}}
    )

def search_and_rerank(query: str, top_k: int = 5):
    # 1. Vector Search (Retrieval)
    # Updated to QdrantVectorStore and changed 'embeddings=' to 'embedding='
    vector_store = QdrantVectorStore(
        client=qdrant_client, collection_name=COLLECTION_NAME, embedding=embeddings
    )
    # Get top 20 for reranking
    initial_results = vector_store.similarity_search_with_score(query, k=20)
    
    if not initial_results:
        return []

    # 2. Reranking (Using Gemini LLM for scoring relevance)
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=settings.GEMINI_API_KEY)
    
    reranked_results = []
    for doc, score in initial_results:
        # Prompt LLM to score financial relevance
        prompt = f"Rate the relevance of this financial document chunk to the query '{query}' from 0 to 10. Output ONLY the integer. \n\nChunk: {doc.page_content}"
        try:
            response = llm.invoke(prompt)
            relevance = int(response.content.strip())
        except:
            relevance = 0
            
        reranked_results.append({
            "content": doc.page_content,
            "metadata": doc.metadata,
            "vector_score": score,
            "llm_relevance": relevance
        })
        
    # Sort by LLM relevance score
    reranked_results.sort(key=lambda x: x["llm_relevance"], reverse=True)
    return reranked_results[:top_k]