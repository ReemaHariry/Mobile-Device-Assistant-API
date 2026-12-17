from rank_bm25 import BM25Okapi


class BM25Index:
    def __init__(self, documents: list[str]):
        self.index = BM25Okapi([document.lower().split() for document in documents])

    def rank(self, query: str) -> list[int]:
        scores = self.index.get_scores(query.lower().split())
        return sorted(range(len(scores)), key=lambda index: -scores[index])
