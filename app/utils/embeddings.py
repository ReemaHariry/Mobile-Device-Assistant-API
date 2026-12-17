class DenseIndex:
    def __init__(self, documents: list[str]):
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer("BAAI/bge-small-en-v1.5")
        self.document_vectors = self.model.encode(documents, normalize_embeddings=True)

    def rank(self, query: str) -> list[int]:
        query_vector = self.model.encode(query, normalize_embeddings=True)
        scores = self.document_vectors @ query_vector
        return sorted(range(len(scores)), key=lambda index: -scores[index])
