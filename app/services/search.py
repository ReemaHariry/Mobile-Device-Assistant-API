from functools import lru_cache

from app.data.devices import DEVICE_DOCUMENTS
from app.utils.bm25_index import BM25Index
from app.utils.embeddings import DenseIndex

sparse_index = BM25Index(DEVICE_DOCUMENTS)


@lru_cache(maxsize=1)
def dense_index() -> DenseIndex:
    return DenseIndex(DEVICE_DOCUMENTS)


def hybrid_search(query: str, k: int = 3) -> list[tuple[str, float]]:
    scores = [0.0] * len(DEVICE_DOCUMENTS)
    for ranking in (sparse_index.rank(query), dense_index().rank(query)):
        for rank, index in enumerate(ranking, start=1):
            scores[index] += 1 / (60 + rank)

    ranked = sorted(range(len(scores)), key=lambda index: -scores[index])
    return [(DEVICE_DOCUMENTS[index], scores[index]) for index in ranked[:max(0, k)]]
