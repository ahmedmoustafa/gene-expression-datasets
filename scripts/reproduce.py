"""Validate a release or rebuild it from checked inputs in an empty directory."""
import argparse
import gzip
import hashlib
import json
import platform
from pathlib import Path
import subprocess
import sys
import zipfile
import zlib

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--cache", type=Path, help="download or reuse checksummed inputs")
parser.add_argument("--out", type=Path, help="new directory for a full reconstruction")
parser.add_argument("--strict", action="store_true", help="require byte-identical ZIP archives")
parser.add_argument("--portable", action="store_true", help="allow only documented floating-point differences in a cross-platform rebuild")
args = parser.parse_args()
if args.portable and (not args.out or args.strict):
    parser.error("--portable requires a full rebuild without --strict")
if bool(args.out) != bool(args.cache) or (args.strict and not args.out):
    parser.error("Use --cache and --out together for a rebuild. --strict requires a rebuild.")
if not __debug__:
    sys.exit("Disable Python optimization for validation")

def run(script,*params):
    command = ["Rscript","--vanilla"] if script.endswith(".R") else [sys.executable]
    subprocess.run(command+["scripts/"+script,*map(str,params)],check=True,cwd=root)

def verify(base, manifest):
    for line in (base/manifest).read_text().splitlines():
        expected,name=line.split()
        if hashlib.sha256((base/name).read_bytes()).hexdigest()!=expected:
            sys.exit("Checksum mismatch: "+name)

def compare(p,q):
    if p.read_bytes()!=q.read_bytes():
        sys.exit("Mismatch: "+str(q))

release=root/"curated"
print(platform.platform(),sys.version,zlib.ZLIB_RUNTIME_VERSION,flush=True)
subprocess.run(["Rscript","--version"],check=True)
verify(release,"rds_checksums.sha256")
verify(release,"supplied_checksums.sha256")
run("check_curated.R")
run("check_portable.py")
if args.out:
    cache,out=args.cache.resolve(),args.out.resolve()
    out.mkdir(parents=True,exist_ok=False)
    work,geo,tables,archives=[out/name for name in ("objects","geo","tables","archives")]
    run("check_matrices.py")
    run("fetch_geo.py",cache)
    run("verify_geo.R",cache,geo)
    for name in ("geo_comparison.csv","cell_cycle_discordant_features.txt"):
        compare(root/"provenance"/name,geo/name)
    run("curate.R",cache,geo,work)
    run("check_curated.R",work)
    for name in ("supplied_inventory.csv","cell_cycle_excluded_features.txt","cell_cycle_source_comparison.csv"):
        compare(release/name,work/name)
    run("export_tables.R",work,tables)
    run("matrices.py",tables)
    run("package_studies.py",tables,archives)
    run("check_portable.py",archives,work)
    for m in json.loads((release/"supplied_catalog.json").read_text(encoding="utf8")):
        name=m["archive"]
        with zipfile.ZipFile(release/name) as a, zipfile.ZipFile(archives/name) as b:
            if a.namelist()!=b.namelist():
                sys.exit("Archive members differ: "+name)
            for member in a.namelist():
                if member.endswith("checksums.sha256"):
                    continue  # verified independently for each build
                left,right=a.read(member),b.read(member)
                if member.endswith(".gz"):
                    left,right=gzip.decompress(left),gzip.decompress(right)
                if args.portable and member.endswith("/expression.tsv.gz") and left!=right:
                    import io, pandas as pd, numpy as np
                    def matrix(buf):
                        return pd.read_csv(io.BytesIO(buf),sep="\t",index_col=0,dtype={"id":str},
                                           na_filter=False,float_precision="round_trip")
                    x,y=matrix(left),matrix(right)
                    assert x.index.equals(y.index) and x.columns.equals(y.columns)
                    delta=np.abs(x.to_numpy()-y.to_numpy())
                    print(name,"different numeric entries",np.count_nonzero(delta),"max absolute error",delta.max(),flush=True)
                    # Golub values are standardized by column. Match the 1e-12
                    # source-object tolerance for this reduction across platforms.
                    limit = 1e-12 if name=="leukemia.zip" else 1e-13
                    assert np.isfinite(delta).all() and delta.max()<=limit
                    continue
                if left!=right:
                    sys.exit("Table or documentation mismatch: "+member)
        if args.strict:
            compare(release/name,archives/name)
    if args.strict:
        compare(release/"supplied_catalog.json",archives/"supplied_catalog.json")
    print("Reconstruction passed",flush=True)
print("Release checks passed",flush=True)
