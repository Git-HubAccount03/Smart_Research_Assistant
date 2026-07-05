"""
RAG Pipeline
"""

from retrieval import search_documents
from llm import LocalLLM
from prompts import ANSWER_PROMPT


class RAGPipeline:

    def __init__(self):

        self.llm = LocalLLM()

    def ask(self, question):

        documents = search_documents(question)

        context = ""

        for doc in documents:
            context += doc.page_content
            context += "\n\n"

        prompt = ANSWER_PROMPT.format(
            context=context,
            question=question
        )

        answer = self.llm.generate(prompt)

        return answer