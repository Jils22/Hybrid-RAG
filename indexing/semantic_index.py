from models.embedding import model

def create_embeddings(chunks):
    
    embeddings = model.encode(chunks)
    
    return embeddings

from sklearn.metrics.pairwise import cosine_similarity

def semantic_search(query, chunks_embeddings):
    
    query_embedding = model.encode([query])
    
    scores = cosine_similarity(query_embedding, chunks_embeddings).flatten()
    
    return scores