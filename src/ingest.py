"""
Create Chroma Vector Database
"""

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from config import *
from utils import *

print_header("Loading Embedding Model")

embedding = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

print("Embedding Model Loaded.")

check_folder(VECTOR_DB_PATH)

pdf_files = get_pdf_files(DOCUMENT_PATH)

documents = []

print_header("Loading PDF Files")

for pdf in pdf_files:

    print("Loading:", pdf)

    loader = PyPDFLoader(pdf)

    docs = loader.load()

    documents.extend(docs)

print("Total Pages:", len(documents))

print_header("Splitting Documents")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
)

chunks = splitter.split_documents(documents)

print("Chunks Created:", len(chunks))

print_header("Creating Chroma Database")

db = Chroma.from_documents(
    documents=chunks,
    embedding=embedding,
    persist_directory=VECTOR_DB_PATH
)

print("Vector Database Created Successfully.")