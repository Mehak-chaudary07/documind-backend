from langchain_core.documents import Document

from api.reranker import ChunkScore, RerankResult, rerank


class FakeLLM:
    def with_structured_output(self, schema):
        return self

    def invoke(self, messages):
        return RerankResult(
            scores=[ChunkScore(id=0, score=5), ChunkScore(id=1, score=1), ChunkScore(id=2, score=9)]
        )


class BrokenLLM:
    def with_structured_output(self, schema):
        raise RuntimeError("boom")


def test_rerank_orders_by_score():
    docs = [Document(page_content=t) for t in ["a", "b", "c"]]
    out = rerank(FakeLLM(), "q", docs, top_n=2)
    assert [d.page_content for d in out] == ["c", "a"]


def test_rerank_falls_back_on_error():
    docs = [Document(page_content=t) for t in ["a", "b", "c"]]
    out = rerank(BrokenLLM(), "q", docs, top_n=2)
    assert [d.page_content for d in out] == ["a", "b"]
