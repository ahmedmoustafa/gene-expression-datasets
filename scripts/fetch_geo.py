"""Retrieve the archived GEO inputs or verify a local cache, from the repository root."""
import csv
import hashlib
import shutil
import sys
import tempfile
import urllib.request
import urllib.error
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
with open("provenance/geo_files.tsv") as manifest:
    entries = list(csv.reader(manifest, delimiter="\t"))[1:]
with open("provenance/curation_inputs.csv") as manifest:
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
                try:
                    response = urllib.request.urlopen(url, timeout=180)
                except urllib.error.URLError:
                    if not url.startswith("https://bioconductor.org/packages/3.24/"):
                        raise
                    mirror = url.replace("https://bioconductor.org/", "https://bioconductor.statistik.tu-dortmund.de/", 1)
                    print("Checking the Bioconductor mirror against the original digest", name, flush=True)
                    response = urllib.request.urlopen(mirror, timeout=180)
                with response as src, tmp.open("wb") as out:
                    shutil.copyfileobj(src, out)
                if digest(tmp) != expected:
                    sys.exit(f"Check GEO revision for {name} before updating the manifest.")
                tmp.replace(target)
        print("Verified", name)
