from sentence_transformers.util import cos_sim

def similar_chunks(user_embedding,chunks):

    for chunk in chunks:
        score=cos_sim(user_embedding,chunk["embedding"]).item()

        chunk["score"]=score

    chunk=sorted(chunks,key=lambda chunk:chunk["score"],reverse=True)

    return chunks[:3]
    
