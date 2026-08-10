from pathlib import Path
from langchain_ollama import ChatOllama
from chunking import chunk_python_code
from embedding import create_embeddings, create_user_embedding
from similarity import similar_chunks

llm = ChatOllama(
    model="qwen3:4b"
)

project_path = Path("projects")

files = project_path.rglob("*.py")

all_chunks = []


for file in files:

    with open(file, "r") as f:
        code = f.read()

    chunks = chunk_python_code(code, str(file))

    all_chunks.extend(chunks)


print("TOTAL CHUNKS:", len(all_chunks))


all_chunks = create_embeddings(all_chunks)

print("EMBEDDINGS CREATED")


user = input("Ask about the code: ")


user_embedding = create_user_embedding(user)


retrieved_chunks = similar_chunks(
    user_embedding,
    all_chunks
)


retrieved_chunks = [chunk["text"] for chunk in retrieved_chunks]

context = "\n\n".join(retrieved_chunks)


prompt = f"""
You are a code assistant.

Answer the user's question using the provided code context.

CODE CONTEXT:
{context}

USER QUESTION:
{user}
"""


response = llm.invoke(prompt)

print(response.content)