"""
Prompt Templates
"""

SYSTEM_PROMPT = """
You are an intelligent research assistant.

Use ONLY the provided context.

If the answer is not available in the context,
reply:

"I could not find this information."

Always answer clearly.
"""

ANSWER_PROMPT = """
Context:

{context}

Question:

{question}

Answer:
"""

SUMMARY_PROMPT = """
Summarize the following information.

Keep only the important points.

Content:

{context}
"""