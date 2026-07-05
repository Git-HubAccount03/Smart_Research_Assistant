"""
Summarization Agent

Responsibilities:
1. Read retrieved documents.
2. Summarize them.
"""

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from llm import LocalLLM


class SummarizationAgent:

    def __init__(self):

        self.llm = LocalLLM()

    def summarize(self, docs):

        print("\n========== Summarization Agent ==========")

        context = ""

        for doc in docs:
            context += doc.page_content
            context += "\n\n"

        prompt = f"""
You are a document summarizer.

Summarize the following information.

Keep only important points.

Context:

{context}
"""

        summary = self.llm.generate(prompt)

        return summary