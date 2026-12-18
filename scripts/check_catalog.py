"""Validate local documentation links and consistency with the ZIP catalog."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def read(path):
    return (root/path).read_text(encoding="utf-8")

catalog = json.loads(read("curated/catalog.json"))
home = read("README.md")
docs = [*root.glob("*.md"), *root.glob("*/*.md"), *root.glob("datasets/*/README.md")]
for doc in docs:
    for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
        path = link.split("#")[0]
        if path and not path.startswith(("http://","https://")) and not (doc.parent/path).exists():
            raise ValueError(f"{doc}: missing target {path}")
for entry in catalog:
    k = entry["study"]
    record = read(f"datasets/{k}/README.md")
    for value in (entry["title"],entry["archive"],f"{entry['rows']:,}",entry["scale"]):
        if value not in record or value not in home:
            raise ValueError(f"Missing field for {k}: {value}")
    for key in ("paper_url","source_url","version","platform"):
        if entry[key] not in record:
            raise ValueError(f"Missing {key} for {k}")
    if home.count("/curated/"+k+".zip)")!=1:
        raise ValueError(f"Expected one ZIP link for {k}")
print(len(docs),"documents and",len(catalog),"study entries checked")
