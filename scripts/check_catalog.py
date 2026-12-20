"""Validate local documentation links and consistency with the ZIP catalog."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
def read(path):
    return (root/path).read_text(encoding="utf-8")

catalog = json.loads(read("curated/supplied_catalog.json"))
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

import csv
def records(name):
    return list(csv.DictReader(read(f"qc/qc_{name}.tsv").splitlines(),delimiter="\t"))

for table in ("normalization","studies"):
    data = records(table)
    if [r["study"] for r in data] != [m["study"] for m in catalog]:
        raise ValueError(table)
    for m,r in zip(catalog,data):
        if r["version"]!=m["version"] or r.get("supplied_scale",r.get("supplied"))!=m["scale"]:
            raise ValueError(m["study"])
profiles = records("samples")
if len(profiles)!=sum(m["samples"] for m in catalog):
    raise ValueError("Wrong profile count")
for m,r,n in zip(catalog,records("studies"),records("normalization")):
    k = m["study"]
    rows = [s for s in profiles if s["study"]==k]
    if (len(rows)!=m["samples"] or len({s["id"] for s in rows})!=len(rows)
        or n["analysis_rule"]!=r["rule"] or n["analysis_units"]!=r["units"]):
        raise ValueError(k)
    # PCA scores, review flags and figures are published for the worked study only.
    figure = (root/"qc"/(k+"_qc.svg")).is_file()
    if k=="irf6":
        complete = figure and all(s["pc1"] and s["pc2"] for s in rows) and r["pc1_pct"] and r["pc2_pct"]
        if not complete or sum(bool(s["review"]) for s in rows)!=int(r["review"]):
            raise ValueError(k)
    elif figure or r["review"] or r["pc1_pct"] or r["pc2_pct"] or any(s["pc1"] or s["pc2"] or s["review"] for s in rows):
        raise ValueError("Diagnostics are published for irf6 only: "+k)
print(len(profiles),"profile records checked")

# Verify both direct downloads, anchors and every notebook Markdown link.
from urllib.parse import unquote
def check_targets(doc,body):
    for url in re.findall(r"\]\(([^)]+)\)",body):
        target,_,anchor = url.partition("#")
        prefix = "https://raw.githubusercontent.com/ahmedmoustafa/gene-expression-datasets/main/"
        if target.startswith(prefix):
            path = root/target[len(prefix):]
        elif target.startswith(("http://","https://")):
            continue
        else:
            path = doc.parent/unquote(target) if target else doc
        if not path.exists():
            raise ValueError(f"{doc}: {url}")
        if anchor and path.suffix==".md":
            headings = re.findall(r"^#+ (.+)$",read(path),re.MULTILINE)
            slugs = {re.sub(r"[^\w -]","",h.lower()).replace(" ","-") for h in headings}
            if unquote(anchor) not in slugs:
                raise ValueError(f"{doc}: {url}")
for doc in docs:
    check_targets(doc,read(doc))
for book in (root/"notebooks").glob("*.ipynb"):
    for cell in json.loads(read(book))["cells"]:
        if cell["cell_type"]=="markdown":
            check_targets(book,"".join(cell["source"]))
for entry in catalog:
    k = entry["study"]
    for body in (home,read(f"datasets/{k}/README.md")):
        for name in (f"/analysis/{k}_analysis.zip)",f"/curated/{k}.zip)"):
            if body.count(name)!=1:
                raise ValueError(name)
if json.loads(read(".zenodo.json"))["version"]!="1.1.3" or 'version: "1.1.3"' not in read("CITATION.cff"):
    raise ValueError("Collection version mismatch")
assert "Collection v1.1.3" in home and "## v1.1.3 " in read("CHANGELOG.md")
print("Both download editions, local anchors and citation versions checked")

fixed = read("downloads-v1.1.0.md")
pin = "d1f391989497c01487f1b107e771d9e291bfe267"
for entry in catalog:
    k = entry["study"]
    for path in (f"curated/{k}.zip", f"analysis/{k}_analysis.zip"):
        assert fixed.count(f"/{pin}/{path})") == 1, path
