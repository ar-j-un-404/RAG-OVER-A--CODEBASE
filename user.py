from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLm-L6-v2")

user=input("Ask a question: ")
user_embedding=model.encode(user)
print(user_embedding)