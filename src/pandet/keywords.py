"""Keyword extraction with YAKE (unsupervised)."""
from __future__ import annotations

from pathlib import Path

import yake


def extract_keywords(text: str, top: int = 20, n: int = 3, lan: str = "en") -> list[tuple[str, float]]:
    """Return [(keyword, score)]; a LOWER YAKE score means a MORE relevant keyword."""
    extractor = yake.KeywordExtractor(lan=lan, n=n, top=top)
    return extractor.extract_keywords(text)


def keyword_set(text: str, **kwargs) -> set[str]:
    return {kw.lower() for kw, _ in extract_keywords(text, **kwargs)}


def save_keywords(keywords: list[tuple[str, float]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(f"{kw}\t{score:.6f}" for kw, score in keywords), encoding="utf-8")