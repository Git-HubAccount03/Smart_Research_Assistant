"""
Answer Agent

Responsibilities:
1. Read summary.
2. Answer user's question.
"""

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from llm import LocalLLM


class AnswerAgent:

    def __init__(self):

        self.llm = LocalLLM()

    def answer(self, question, summary):

        print("\n========== Answer Agent ==========")

        prompt = f"""
You are an intelligent research assistant.

Use ONLY the summary below.

If answer is unavailable,
say:

I could not find this information.

Summary:

{summary}

Question:

{question}

Answer:
"""

        return self.llm.generate(prompt)