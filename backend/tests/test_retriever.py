"""Similarity scores must stay in [0, 1], whatever the reranker returns."""
import pytest

from rag import retriever


class FakeCollection:
    def __init__(self, candidate_ids):
        self.ids = candidate_ids

    def count(self):
        return len(self.ids)

    def query(self, **_):
        return {
            "documents": [[f"resume {cid}" for cid in self.ids]],
            "metadatas": [[{"candidate_id": cid} for cid in self.ids]],
        }


def scores_for(monkeypatch, logits):
    class Vector:
        def tolist(self):
            return [0.0]

    class Embedder:
        def encode(self, _):
            return Vector()

    class Reranker:
        def predict(self, _):
            return list(logits.values())

    class Client:
        def get_collection(self, _):
            return FakeCollection(list(logits))

    monkeypatch.setenv("RAG_ENABLED", "1")
    monkeypatch.setattr(retriever, "get_client", Client)
    monkeypatch.setattr(retriever, "get_embedder", Embedder)
    monkeypatch.setattr(retriever, "get_reranker", Reranker)
    return retriever.retrieve_for_jd("jd text", "jd-1")


@pytest.mark.parametrize("logit", [-6.4, 0.0, 4.1])
def test_single_candidate_score_is_between_zero_and_one(monkeypatch, logit):
    assert 0 < scores_for(monkeypatch, {"a": logit})["a"] < 1


def test_several_candidates_are_scaled_against_each_other(monkeypatch):
    assert scores_for(monkeypatch, {"a": 4.0, "b": 0.0, "c": 2.0}) == {"a": 1.0, "b": 0.0, "c": 0.5}
