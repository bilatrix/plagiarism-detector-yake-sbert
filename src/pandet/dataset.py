from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

PAIR_RE = re.compile(r"^(suspicious-document\d+)-(source-document\d+)$")

@dataclass(frozen=True)
class Pair:
    suspicious: Path
    source: Path
    label : int

def load_pairs(
    corpus_dir: str | Path,
    plagiarized_dir: str = "05-summary-obfuscation",
    clean_dir: str = "01-no-plagiarism",
) -> list[Pair]:
    root = Path(corpus_dir)
    pairs: list[Pair] = []
    for label, folder in ((1, plagiarized_dir), (0, clean_dir)):
        for xml in sorted((root / folder).glob("*.xml")):
            m = PAIR_RE.match(xml.stem)
            if not m:
                continue
            susp = root / "susp" / f"{m.group(1)}.txt"
            src = root / "src" / f"{m.group(2)}.txt"
            if susp.exists() and src.exists():
                pairs.append(Pair(susp, src, label))
    return pairs

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def find_corpora(root: str | Path, marker: str = "05-summary-obfuscation") -> list[Path]:
    """Return every folder under ``root`` that looks like a PAN text-alignment corpus."""
    return sorted(p.parent for p in Path(root).rglob(marker) if p.is_dir())
