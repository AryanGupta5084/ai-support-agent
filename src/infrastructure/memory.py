from mem0 import Memory
from src.infrastructure.config import settings

# Configure Mem0 to use our local ChromaDB, Groq LLM, and Hugging Face Embeddings
memory_config = {
    "vector_store": {
        "provider": "chroma",
        "config": {
            "collection_name": "customer_memory",
            "path": settings.CHROMA_MEM0_PATH
        }
    },
    "llm": {
        "provider": "groq",
        "config": {
            "api_key": settings.GROQ_API_KEY
        }
    },
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "sentence-transformers/all-MiniLM-L6-v2"
        }
    }
}

# Initialize the persistent memory instance
agent_memory = Memory.from_config(memory_config)

def add_customer_memory(customer_id: str, memory_text: str):
    """Saves a new persistent memory for a specific customer."""
    agent_memory.add(memory_text, user_id=customer_id)

def get_customer_memory(customer_id: str):
    """Retrieves all past memories for a specific customer."""
    return agent_memory.get_all(user_id=customer_id)

# Quick test script
if __name__ == "__main__":
    print("Initializing Mem0 and connecting to ChromaDB...")
    test_user = "CUST-001"
    
    print(f"Adding memory for {test_user}...")
    add_customer_memory(test_user, "Customer recently upgraded to the Premium tier and prefers email updates.")
    
    print(f"Retrieving memories for {test_user}...")
    memories = get_customer_memory(test_user)
    print(f"Memory results: {memories}")