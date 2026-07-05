from query_agent import QueryAgent
from search_agent import SearchAgent
from summarization_agent import SummarizationAgent
from answer_agent import AnswerAgent


class Orchestrator:

    def __init__(self):
        self.query_agent = QueryAgent()
        self.search_agent = SearchAgent()
        self.summary_agent = SummarizationAgent()
        self.answer_agent = AnswerAgent()

    def run(self, question):

        search_query = self.query_agent.process(question)

        docs = self.search_agent.search(search_query)

        summary = self.summary_agent.summarize(docs)

        answer = self.answer_agent.answer(question, summary)

        return answer