"""Reconcile the eighteenth workbook with the published records and independent images."""
import hashlib
import json
from pathlib import Path

import openpyxl
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

def validate():
    audit = {row["id"]: row for row in json.loads((ROOT / "docs/vocabulary-images-20261212.json").read_text(encoding="utf-8"))["jobs"]}
    review_path = ROOT / "docs/group18-image-review.json"
    review = {row["id"]: row for row in json.loads(review_path.read_text(encoding="utf-8"))["items"]} if review_path.exists() else {}
    workbook = openpyxl.load_workbook(ROOT / "data-source/英语单词_英美音标_释义_固定搭配_例句_第十八组.xlsx", read_only=True, data_only=True)
    try:
        rows = list(workbook["Vocabulary"].values)[1:]
    finally:
        workbook.close()
    words = [word for path in sorted((ROOT / "public/data").glob("list*.json"))
             for word in json.loads(path.read_text(encoding="utf-8"))["items"] if 304 <= int(word["id"][1:]) <= 387]
    assert len(words) == len(rows) == 84
    hashes = set()
    for row, word in zip(rows, words):
        actual = [word["word"], word["partOfSpeech"], word["ipa"]["uk"], word["ipa"]["us"], word["meaning"],
                  word["collocation"]["en"], word["collocation"]["zh"], word["example"]["zh"], word["example"]["en"]]
        assert actual == [str(value).strip() for value in row], f"Workbook mismatch: {word['id']}"
        assert len(word["images"]) == 1, word["id"]
        path = ROOT / "public" / word["images"][0]["src"]
        with Image.open(path) as image:
            assert image.size == (2100, 900) and image.format == "WEBP", word["id"]
            image.load()
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        assert digest not in hashes, f"Duplicate image: {word['id']}"
        hashes.add(digest)
        record = audit[word["id"]]
        assert record["output"] == path.relative_to(ROOT).as_posix(), word["id"]
        assert record["sha256"] == digest and record["example"] == word["example"]["en"], word["id"]
        if review:
            reviewed = review[word["id"]]
            assert reviewed["status"] in ("reviewed", "regenerated_reviewed"), word["id"]
            assert reviewed["finalSha256"] == digest, word["id"]
            assert (reviewed["originalSha256"] == digest) == (reviewed["action"] == "retain"), word["id"]
    print("Group 18: 84/84 Excel rows match; 84 unique, decodable 2100x900 WebP photographs.")

if __name__ == "__main__":
    validate()
