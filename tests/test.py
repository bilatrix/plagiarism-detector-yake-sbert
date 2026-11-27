from pandet.keywords import extract_keywords

hasil = extract_keywords("Solar panels convert sunlight into electricity using photovoltaic cells.", top=5)
for kw, score in hasil:
    print(f"{score:.4f}  {kw}")