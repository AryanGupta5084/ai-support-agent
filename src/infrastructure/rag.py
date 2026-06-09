from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from src.infrastructure.config import settings

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vector_store = Chroma(
    collection_name="knowledge_base",
    embedding_function=embeddings,
    persist_directory=settings.CHROMA_RAG_PATH
)

def add_documents_to_kb(texts: list[str]):
    """Embeds and saves support documentation to the vector database."""
    vector_store.add_texts(texts=texts)

def search_knowledge_base(query: str, k: int = 2) -> list[str]:
    """Searches the knowledge base for the most relevant articles."""
    results = vector_store.similarity_search(query, k=k)
    return [doc.page_content for doc in results]

if __name__ == "__main__":
    print("Initializing Knowledge Base...")
    
    # Dummy support articles
    dummy_kb = [
        "Refund Policy: Customers can request a refund within 30 days of purchase. Premium tier users get expedited refunds.",
        "Password Reset: To reset a password, users should go to settings and click 'Forgot Password'. A link will be sent to their email.",
        "Billing Cycle: Basic tier is billed monthly on the 1st. Premium tier is billed annually."
    ]
    
    print("Embedding and storing documents in ChromaDB (this might download a small model the first time)...")
    add_documents_to_kb(dummy_kb)
    
    print("\nTesting Semantic Search...")
    test_query = "How long do I have to ask for my money back?"
    results = search_knowledge_base(test_query)
    
    print(f"Query: '{test_query}'")
    print(f"Top result found: {results}")