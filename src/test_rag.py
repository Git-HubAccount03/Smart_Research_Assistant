from rag_pipeline import RAGPipeline

rag = RAGPipeline()

while True:
    question = input("\nAsk a question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = rag.ask(question)

    print("\nAnswer:\n")
    print(answer)