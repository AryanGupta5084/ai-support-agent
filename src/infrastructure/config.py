import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # External API Keys
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

    # Data Store Paths
    SQLITE_DB_PATH = "support.db"
    CHROMA_MEM0_PATH = "chroma_mem0"
    CHROMA_RAG_PATH = "chroma_rag"

settings = Settings()