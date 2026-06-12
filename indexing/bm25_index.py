from rank_bm25 import BM25Okapi

def create_bm25_index(chunks):
    
    tokenized_chunks = [chunk.split() for chunk in chunks]
    
    bm25 = BM25Okapi(tokenized_chunks)
    
    return bm25

def bm25_search(query, bm25):

    scores = bm25.get_scores(
        query.split()
    )

    return scores