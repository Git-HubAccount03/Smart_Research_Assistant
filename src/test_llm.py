from llm import LocalLLM

llm = LocalLLM()

question = input("Ask anything: ")

answer = llm.generate(question)

print("\nAnswer:\n")
print(answer)