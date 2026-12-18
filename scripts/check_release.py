"""Check the analysis archives, the published matrix values and the two IRF6 notebooks."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import zipfile
import numpy as np
import pandas as pd
from analysis import prepare_expression

os.environ["MPLBACKEND"] = "Agg"
if not __debug__:
    raise RuntimeError("Do not use -O")
def code(name):
    path = Path("notebooks") / ("explore_"+name+".ipynb")
    doc = json.loads(path.read_text(encoding="utf8"))
    try:
        import nbformat
    except ImportError:
        print("Install nbformat to also validate notebook schema")
    else:
        nbformat.validate(nbformat.from_dict(doc))
    return "\n".join("".join(c["source"]) for c in doc["cells"] if c["cell_type"]=="code")

python, r = code("python"),code("r")
base = Path("analysis")
catalog = json.loads(Path("curated/supplied_catalog.json").read_text(encoding="utf8"))
index = list(csv.DictReader((base/"analysis_index.tsv").read_text().splitlines(),delimiter="\t"))
assert len(index)==len(catalog)==12
assert (base/"analysis_checksums.sha256").read_text()=="".join(f"{m['sha256']}  {m['archive']}\n" for m in index)
for m,entry in zip(catalog,index):
    k = m["study"]
    assert k==entry["study"] and entry["input_sha256"]==m["sha256"]
    path = base / entry["archive"]
    assert hashlib.sha256(path.read_bytes()).hexdigest()==entry["sha256"]
    folder = k+"_analysis/"
    with zipfile.ZipFile(path) as z,zipfile.ZipFile(Path("curated")/m["archive"]) as src:
        sums = z.read(folder+"checksums.sha256").decode().splitlines()
        assert len(sums)==6 and len(z.namelist())==7
        for line in sums:
            digest,f = line.split()
            assert hashlib.sha256(z.read(folder+f)).hexdigest()==digest
        for name in ("samples.tsv","features.tsv"):
            assert z.read(folder+name)==src.read(k+"/"+name)
        assert json.loads(z.read(folder+"provenance.json"))["input"]==m
        with src.open(k+"/expression.tsv.gz") as f:
            data = pd.read_csv(f,compression="gzip",quoting=3,sep="\t",na_filter=False,
                               dtype={"id":str},float_precision="round_trip").set_index("id")
    with zipfile.ZipFile(path) as z:
        with z.open(folder+"analysis.tsv.gz") as f:
            x = pd.read_csv(f,compression="gzip",quoting=3,sep="\t",na_filter=False,
                            dtype={"id":str},float_precision="round_trip").set_index("id")
        units = pd.read_csv(io.BytesIO(z.read(folder+"units.tsv")),sep="\t",dtype=str).iloc[0]
    expected = prepare_expression(data,k,m["scale"])
    assert expected.scale==units.units and expected.rule==units.rule
    assert x.index.equals(expected.values.index) and x.columns.equals(expected.values.columns)
    np.testing.assert_allclose(x,expected.values,atol=1e-13,rtol=0)
    script = f'''source("scripts/analysis.R")
study = "{k}"
tmp = tempfile()
unzip(file.path("analysis",paste0(study,"_analysis.zip")),exdir=tmp)
folder = file.path(tmp,paste0(study,"_analysis"))
x = as.matrix(read.delim(file.path(folder,"analysis.tsv.gz"),row.names=1,quote="",check.names=FALSE))
meta = read.delim(file.path(folder,"units.tsv"),quote="",colClasses="character")
source_data = readRDS(file.path("curated",paste0(study,".rds")))
target = prepare_expression(source_data$expression,study,source_data$scale)
stopifnot(identical(dimnames(x),dimnames(target$values)),target$scale==meta$units,
          max(abs(x-target$values))<1e-13)
'''
    subprocess.run(["Rscript","--vanilla","-"],text=True,input=script,check=True)
    print(k,"verified",flush=True)

# The notebooks read irf6_analysis.zip from their own folder. Run both in a
# temporary folder and compare the starter result and the PCA between languages.
root = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    shutil.copy(base/"irf6_analysis.zip",tmp)
    os.chdir(tmp)
    try:
        env,alt = {},{}
        exec(python,env)
        exec(python.replace("1448745_s_at","1420183_at"),alt)
    finally:
        os.chdir(root)
    env["plt"].close("all")
    assert abs(env["delta"]+3.05743235841)<1e-8 and abs(alt["delta"]+2.62987269684)<1e-8
    res = subprocess.run(["Rscript","--vanilla","-"],text=True,cwd=tmp,stdout=subprocess.PIPE,check=True,
                         input="pdf(NULL)\n"+r+'\ncat("CHECK",sprintf("%.10f",c(pct,delta)),"\\n")\n')
    values = np.array(res.stdout.split("CHECK ")[-1].split(),dtype=float)
    np.testing.assert_allclose(values[:2],env["pct"],atol=1e-7,rtol=0)
    assert abs(values[2]+3.05743235841)<1e-8
print("notebooks verified",flush=True)
