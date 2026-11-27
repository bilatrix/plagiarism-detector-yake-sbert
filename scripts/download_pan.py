import argparse
import zipfile
from pathlib import Path

import requests

URLS = {
    "pan13": "https://zenodo.org/records/3715980/files/pan13-text-alignment-test-and-training.zip?download=1",
    "pan14": "https://zenodo.org/records/3716022/files/pan14-text-alignment-test-corpus3-2014-05-14.zip?download=1", 
}

def download(url: str, dest:Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(dest, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1 << 20):
                f.write(chunk)

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", choices=URLS, default="pan13")
    ap.add_argument("--out", default="data")
    args = ap.parse_args()

    out = Path(args.out)
    zip_path = out / f"{args.corpus}.zip"
    if not zip_path.exists():
        print(f"Downloading {args.corpus} ...")
        download(URLS[args.corpus], zip_path)
    print("Extracting ...")
    target = out / args.corpus
    with zipfile.ZipFile(zip_path) as z:
        z.extractall(target)
    # PAN archives sometimes contain zips inside the zip: extract those too
    for inner in list(target.rglob("*.zip")):
        with zipfile.ZipFile(inner) as z:
            z.extractall(inner.parent)
    corpora = sorted(p.parent for p in target.rglob("05-summary-obfuscation") if p.is_dir())
    print("Corpus folders found (use one as --corpus):")
    for c in corpora:
        print("  ", c)
    if not corpora:
        print(f"None found. Inspect the layout with: ls -R {target} | head")


if __name__ == "__main__":
    main()