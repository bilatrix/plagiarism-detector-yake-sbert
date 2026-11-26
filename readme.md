# Idea Plagiarism Detection: YAKE + Sentence Transformers

Re-implementation of my final project at Universitas Gadjah Mada (2023):
*Accuracy analysis of idea-plagiarism detection using YAKE and Sentence Transformer*.

## Methods compared
| Method | Idea |
|--------|------|
| `yake` | keyword overlap: \|A∩B\| / (\|A\|+\|B\|) |
| `yake_modif1` | Jaccard keyword overlap: \|A∩B\| / \|A∪B\| |
| `sbert` | cosine similarity of Sentence-Transformer embeddings of full texts |
| `sbert_yake` | embeddings of the YAKE keywords only, then cosine similarity |

## Dataset
PAN13 text alignment corpus (summary obfuscation). Not stored in this repo.

## Status
Work in progress — built step by step during my #100DaysOfCode.