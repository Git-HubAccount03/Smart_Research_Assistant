"""
Query Agent

Responsibilities:
1. Understand the user's question.
2. Extract keywords.
3. Create a better search query.
"""


class QueryAgent:

    def process(self, question):

        print("\n========== Query Agent ==========")

        search_query = question.strip()

        print("Original Question:")
        print(question)

        print("\nSearch Query:")
        print(search_query)

        return search_query