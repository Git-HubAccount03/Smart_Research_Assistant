"""
Project Configuration
"""

# -----------------------------
# Embedding Model
# -----------------------------
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# -----------------------------
# Ollama LLM
# -----------------------------
LLM_MODEL = "phi3:mini"

# -----------------------------
# Chroma Database
# -----------------------------
VECTOR_DB_PATH = "vector_db"

# -----------------------------
# Documents Folder
# -----------------------------
DOCUMENT_PATH = "documents"

# -----------------------------
# Chunk Settings
# -----------------------------
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# -----------------------------
# Retrieval Settings
# -----------------------------
TOP_K_RESULTS = 4