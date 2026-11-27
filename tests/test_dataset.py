from pandet.dataset import load_pairs, read_text


def test_load_pairs_labels(mini_corpus):
    pairs = load_pairs(mini_corpus)
    assert len(pairs) == 2
    assert sorted(p.label for p in pairs) == [0, 1]
    assert "Solar" in read_text(next(p for p in pairs if p.label == 1).suspicious)