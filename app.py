from pathlib import Path

from chunking import chunk_python_code
from embedding import create_embeddings, create_user_embedding
from similarity import similar_chunks
from context import create_context
from llm import ask_llm


project_path = Path("project")

all_chunks = []


for file_path in project_path.rglob("*.py"):

    with open(file_path, encoding="utf-8") as f:
        code = f.read()

    chunks = chunk_python_code(
        code,
        str(file_path)
    )

    all_chunks.extend(chunks)


all_chunks = create_embeddings(all_chunks)


convo_history = []


while True:

    user = input("\nAsk about the code: ")

    if user.lower() == "bye":
        print("Good bye")
        break

    user_embedding = create_user_embedding(user)

    retrieved_chunks = similar_chunks(
        user_embedding,
        all_chunks
    )

    context = create_context(retrieved_chunks)

    history = "\n".join(convo_history)

    ans = ask_llm(
        context,
        user,
        history
    )

    print("\nAI:", ans)

    convo_history.append(
        f"User: {user}\nAI: {ans}"
    )