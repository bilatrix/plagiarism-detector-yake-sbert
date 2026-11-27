from pandet.keywords import extract_keywords, keyword_set

TEXT = (
    "Machine learning models learn patterns from data. "
    "Deep learning is a branch of machine learning that uses neural networks."
)


def test_extract_returns_scored_keywords():
    kws = extract_keywords(TEXT, top=5)
    assert 0 < len(kws) <= 5
    assert all(isinstance(score, float) for _, score in kws)


def test_keyword_set_is_lowercase():
    assert all(k == k.lower() for k in keyword_set(TEXT))