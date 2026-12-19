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

if not __debug__:
    raise RuntimeError("Do not use -O")
def code(name):
    path = Path("notebooks") / ("irf6_analysis_"+name+".ipynb")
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

# Each notebook reads irf6_analysis.zip from its own folder. Run both in a temporary
# folder and check the results that the text of the notebooks reports.
os.environ["MPLBACKEND"] = "Agg"
checks = '''
stopifnot(abs(means["KO"]-means["WT"]+3.05743235841)<1e-8,
          sum(p<0.05)==5097, sum(q<=0.05)==9, sum(bonferroni<=0.05)==2,
          nrow(significant)==9, nrow(candidates)==1463,
          sum(p.adjust(p_equal,method="BH")<=0.05)==253,
          identical(pct[1:2],c(27.0,21.0)))
cat("CHECK",sprintf("%.12g",c(difference,p,q,bonferroni,p_equal,pct)),"\\n")
'''
root = Path.cwd()
with tempfile.TemporaryDirectory() as tmp:
    shutil.copy(base/"irf6_analysis.zip",tmp)
    res = subprocess.run(["Rscript","--vanilla","-"],text=True,cwd=tmp,check=True,stdout=subprocess.PIPE,
                         input="pdf(NULL)\n"+r+checks)
    other = np.array(res.stdout.split("CHECK ")[-1].split(),dtype=float)
    os.chdir(tmp)
    try:
        env = {}
        exec(python,env)
    finally:
        os.chdir(root)
    env["plt"].close("all")
    # Orientation is KO divided by WT, on the geometric mean scale.
    effect = env["difference"].loc["1453218_at"]
    np.testing.assert_allclose(2.0**effect, 0.00062296, rtol=1e-4)
    means = env["means"]
    assert abs(means["KO"]-means["WT"]+3.05743235841)<1e-8
    assert (env["p"]<0.05).sum()==5097 and (env["q"]<=0.05).sum()==9 and (env["bonferroni"]<=0.05).sum()==2
    assert len(env["significant"])==9 and len(env["candidates"])==1463
    assert (env["stats"].false_discovery_control(env["p_equal"],method="bh")<=0.05).sum()==253
    assert list(env["pct"][:2])==[27.0,21.0]
    # R and Python must agree on every difference and every P value.
    np.testing.assert_allclose(other,np.concatenate([env["difference"].to_numpy(),env["p"],env["q"],env["bonferroni"],env["p_equal"],env["pct"]]),rtol=1e-8,atol=1e-12)
    assert len(env["pct"])==6 and env["pct"][5]==0
    # Six centered points on a line give one component carrying all variance.
    line = np.outer(np.arange(6, dtype=float), [1., 2., -1.])
    singular = np.linalg.svd(line-line.mean(axis=0), compute_uv=False)
    assert np.isclose(singular[0]**2 / (singular**2).sum(), 1.)
    prose = (root/"irf6_worked_example.md").read_text()
    assert "first component cannot carry" not in prose
    assert "27.0%" in prose and "21.0%" in prose
print("notebooks verified",flush=True)
