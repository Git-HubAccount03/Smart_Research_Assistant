import sys
import os

# Add agents folder to Python path
agents_path = os.path.join(os.path.dirname(__file__), "agents")
sys.path.append(agents_path)

from orchestrator import Orchestrator

assistant = Orchestrator()

while True:

    question = input("\nAsk Question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = assistant.run(question)

    print("\n==============================")
    print("FINAL ANSWER")
    print("==============================")
    print(answer)