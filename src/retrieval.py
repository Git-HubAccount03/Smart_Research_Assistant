"""
Retrieve Similar Documents
"""

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from config import *

embedding = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

db = Chroma(
    persist_directory=VECTOR_DB_PATH,
    embedding_function=embedding
)


def search_documents(question):

    docs = db.similarity_search(
        question,
        k=TOP_K_RESULTS
    )

    return docs


if __name__ == "__main__":

    question = input("Ask Question : ")

    results = search_documents(question)

    print()

    for doc in results:

        print("-" * 60)

        print(doc.page_content)