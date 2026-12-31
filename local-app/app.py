import argparse
import re
from pathlib import Path

def answer(question, documents, limit=3):
    words = set(re.findall(r"\w+", question.lower()))
    ranked = []
    for name, text in documents:
        for sentence in re.split(r"(?<=[.!?])\s+|\n+", text):
            overlap = words & set(re.findall(r"\w+", sentence.lower()))
            if overlap:
                ranked.append((len(overlap), name, sentence))
    ranked.sort(key=lambda x: -x[0])
    return [{"source": name, "quote": sentence} for _,name,sentence in ranked[:limit]]

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("question")
    p.add_argument("files", nargs="+", type=Path)
    a = p.parse_args()
    import json
    print(json.dumps(answer(a.question, [(str(f), f.read_text()) for f in a.files]), indent=2))
