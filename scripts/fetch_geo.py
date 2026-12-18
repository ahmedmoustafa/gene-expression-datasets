"""Retrieve the archived GEO inputs or verify a local cache, from the repository root."""
import csv
import hashlib
import shutil
import sys
import tempfile
import urllib.request
from pathlib import Path

def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1048576), b""):
            h.update(block)
    return h.hexdigest()

if len(sys.argv) != 2:
    sys.exit("Usage: python3 scripts/fetch_geo.py CACHE")
cache = Path(sys.argv[1])
cache.mkdir(parents=True, exist_ok=True)
with open("provenance/geo-files.tsv") as manifest:
    entries = list(csv.reader(manifest, delimiter="\t"))[1:]
with open("provenance/curation-inputs.csv") as manifest:
    for name, expected, url in entries + list(csv.reader(manifest))[1:]:
        if Path(name).name != name or not url.startswith(("https://ftp.ncbi.nlm.nih.gov/geo/", "https://bioconductor.org/packages/3.24/data/experiment/src/contrib/")):
            sys.exit("Invalid manifest entry")
        target = cache / name
        if target.exists():
            if digest(target) != expected:
                sys.exit(f"Check local file {target}. Hash differs from the manifest.")
        else:
            with tempfile.TemporaryDirectory(dir=cache) as folder:
                tmp = Path(folder) / name
                with urllib.request.urlopen(url, timeout=180) as src, tmp.open("wb") as out:
                    shutil.copyfileobj(src, out)
                if digest(tmp) != expected:
                    sys.exit(f"Check GEO revision for {name} before updating the manifest.")
                tmp.replace(target)
        print("Verified", name)
