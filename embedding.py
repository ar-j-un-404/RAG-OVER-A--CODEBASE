from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):

    for chunk in chunks:
        chunk["embedding"] = model.encode(chunk["text"])

    return chunks

def create_user_embedding(user):

    user_embed=model.encode(user)

    return user_embed