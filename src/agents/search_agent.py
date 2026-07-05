"""
Search Agent

Responsibilities:
1. Search vector database.
2. Return relevant documents.
"""

import sys
import os

# Add src folder to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from retrieval import search_documents


class SearchAgent:

    def search(self, query):

        print("\n========== Search Agent ==========")

        docs = search_documents(query)

        print(f"Retrieved {len(docs)} document chunks.")

        return docs