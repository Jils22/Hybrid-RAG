import numpy as np


def _normalize(scores):
    max_score = float(np.max(scores))
    if max_score <= 0:
        return np.zeros_like(scores)
    return scores / max_score


def hybrid_search(query,
                  bm25,
                  chunk_embeddings,
                  chunks,
                  semantic_search_func,
                  top_k=3):
    bm25_scores = bm25.get_scores(query.split())
    semantic_score = semantic_search_func(query, chunk_embeddings)

    bm25_scores = _normalize(bm25_scores) * 0.5
    semantic_score = _normalize(semantic_score) * 0.5

    final_scores = bm25_scores + semantic_score
    ranked_indices = np.argsort(final_scores)[::-1][:top_k]

    return [(chunks[i], float(final_scores[i])) for i in ranked_indices]