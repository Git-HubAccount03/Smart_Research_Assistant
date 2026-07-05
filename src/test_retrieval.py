from retrieval import search_documents

question = input("Ask a question: ")

results = search_documents(question)

print("\nRetrieved Documents:\n")

for i, doc in enumerate(results, start=1):
    print("=" * 60)
    print(f"Document Chunk {i}")
    print("=" * 60)
    print(doc.page_content)
    print()