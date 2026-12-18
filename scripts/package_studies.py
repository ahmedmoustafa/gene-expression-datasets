"""Create reproducible ZIPs from staged TSV files. Run from the repository root."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED

stage, dest = map(Path, sys.argv[1:])
version = "2026-12-18.2"
studies = json.loads(Path("scripts/studies.json").read_text(encoding="utf8"))
root = "https://github.com/ahmedmoustafa/gene-expression-datasets"
geo = "https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc="
policy = "https://www.ncbi.nlm.nih.gov/home/about/policies/"
package = "https://bioconductor.org/packages/3.24/data/experiment/html/golubEsets.html"

def text(path, body):
    path.write_bytes(body.encode("utf-8"))

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def readme(m):
    version = m["version"]
    k = m["study"]
    return f"""# {m['title']}

{m['design']}

| Attribute | Value |
|---|---|
| Organism | {m['organism']} |
| Tissue | {m['tissue']} |
| Study | [{m['source']}]({m['source_url']}) |
| Platform | [{m['platform']}]({geo}{m['platform']}) |
| Scale | {m['scale']} |
| Dimensions | {m['rows']:,} features × {m['samples']} samples |
| Groups | {', '.join(f'{key} ({n})' for key,n in m['groups'].items())} |
| Release | {version} |

## Processing

{m['processing']}

{m['annotation']}

## Read the tables

Extract the ZIP once and work in the extracted `{k}` directory. Keep `expression.tsv.gz` compressed. The matrix contains features in rows and samples in columns. Empty fields indicate missing metadata. Preserve literal identifiers and the recorded category `unknown`.

### Python with pandas

```python
import pandas as pd

options = dict(sep="\\t", keep_default_na=False, na_values=[""], quoting=3)
samples = pd.read_csv("samples.tsv", dtype=str, **options)
features = pd.read_csv("features.tsv", dtype=str, **options)
x = pd.read_csv("expression.tsv.gz", dtype={{"id": str}}, float_precision="round_trip", **options).set_index("id")
assert x.columns.tolist() == samples["id"].tolist()
assert x.index.tolist() == features["id"].tolist()
print(x.shape)
```

### R

```r
tab = function(path, types) read.delim(path, check.names=FALSE, quote="",
    colClasses=types, na.strings="", stringsAsFactors=FALSE)
samples = tab("samples.tsv", "character")
features = tab("features.tsv", "character")
d = tab("expression.tsv.gz", c("character", rep("numeric", nrow(samples))))
x = as.matrix(d[-1])
rownames(x) = d$id
stopifnot(identical(colnames(x), samples$id), identical(rownames(x), features$id))
print(dim(x))
```

These examples preserve metadata as text. Convert numerical covariates before modeling. See the [data dictionary]({root}/blob/main/curated/DICTIONARY.md) for field types and [provenance]({root}/tree/main/provenance) for source files. The JSON record contains the full study description. The one-row study table contains the essential fields for software without a JSON reader. Verify the extracted files with `shasum -a 256 -c checksums.sha256`.

## Citation and reuse

{m['citation']} [PubMed]({m['paper_url']}). Cite the source accession or package, this collection and release {version}.

{m['reuse']} See [reuse guidance]({root}/blob/main/REUSE.md).
"""

def build(row):
    k = row["study"]
    path = stage/k
    info = dict(studies[k])
    for key in ("rows","samples","controls","duplicates","no_symbol","ambiguous"):
        row[key] = int(row[key])
    m = dict(version="2026-12-18.3" if k=="medulloblastoma" else version, **row, **info)
    with (path/"samples.tsv").open(encoding="utf8") as f:
        m["groups"] = dict(Counter(r["group"] for r in csv.DictReader(f,delimiter="\t")))
    m["source_url"] = package if k=="leukemia" else geo+m["source"]
    m["paper_url"] = "https://pubmed.ncbi.nlm.nih.gov/"+m["pmid"]+"/"
    m["reuse"] = ("The source package golubEsets 1.56.0 lists LGPL. See "+package+" for its license and attribution." if k=="leukemia" else
                  "Review the NCBI data policy and any applicable contributor terms at "+policy)
    if m["controls"]:
        m["processing"] += f" Removed {m['controls']} AFFX control probes to separate assay controls from biological features."
    m["annotation"] = {"cell_cycle":"Feature IDs are ORFs. Names come from GPL59.",
                       "covid19":"The gene symbols are the supplied row labels. No additional gene ID mapping was inferred."}.get(k,
                       "Feature IDs are probe sets. The GEO platform annotation preserves multiple assignments separated by ///. Retain the probe ID when a symbol is ambiguous or missing.")
    fields = ["study","version","source","platform","scale","rows","samples"]
    text(path/"study.tsv","\t".join(fields)+"\n"+"\t".join(str(m[x]) for x in fields)+"\n")
    text(path/"metadata.json",json.dumps(m,ensure_ascii=False,indent=2)+"\n")
    text(path/"README.md",readme(m))
    files = ["expression.tsv.gz","samples.tsv","features.tsv","study.tsv","metadata.json","README.md"]
    text(path/"checksums.sha256","".join(f"{digest(path/f)}  {f}\n" for f in files))
    archive = dest/(k+".zip")
    with ZipFile(archive,"w") as z:
        for name in files+["checksums.sha256"]:
            entry=ZipInfo(k+"/"+name,(2026,12,18,0,0,0))
            entry.create_system=3
            entry.external_attr=0o100644<<16
            z.writestr(entry,(path/name).read_bytes(),compress_type=ZIP_STORED if name.endswith(".gz") else ZIP_DEFLATED)
    return dict(m,archive=archive.name,sha256=digest(archive),bytes=archive.stat().st_size)

dest.mkdir(parents=True,exist_ok=True)
with open("curated/supplied_inventory.csv",encoding="utf8") as src:
    catalog = [build(r) for r in sorted(csv.DictReader(src),key=lambda r:r["study"])]
assert set(studies)=={m["study"] for m in catalog}
text(dest/"supplied_catalog.json",json.dumps(catalog,ensure_ascii=False,indent=2)+"\n")
text(dest/"supplied_checksums.sha256","".join(f"{m['sha256']}  {m['archive']}\n" for m in catalog))
