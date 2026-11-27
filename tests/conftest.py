import pytest


@pytest.fixture
def mini_corpus(tmp_path):
    """Tiny synthetic PAN-like corpus: 1 plagiarized pair, 1 clean pair."""
    (tmp_path / "susp").mkdir()
    (tmp_path / "src").mkdir()
    (tmp_path / "01-no-plagiarism").mkdir()
    (tmp_path / "05-summary-obfuscation").mkdir()

    docs = {
        "susp/suspicious-document00001.txt": "Solar panels convert sunlight into electricity using photovoltaic cells.",
        "src/source-document00001.txt": "Photovoltaic cells in solar panels turn sunlight into electrical energy.",
        "susp/suspicious-document00002.txt": "The medieval castle was built on a hill near the river.",
        "src/source-document00002.txt": "Quantum computers use qubits to perform probabilistic calculations.",
    }
    for rel, text in docs.items():
        (tmp_path / rel).write_text(text, encoding="utf-8")

    (tmp_path / "05-summary-obfuscation" / "suspicious-document00001-source-document00001.xml").write_text("<x/>")
    (tmp_path / "01-no-plagiarism" / "suspicious-document00002-source-document00002.xml").write_text("<x/>")
    return tmp_path