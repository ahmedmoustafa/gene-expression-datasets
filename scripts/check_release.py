"""Check the two notebooks, analysis archives and published matrix values."""
import csv
import hashlib
import json
import os
from pathlib import Path
import subprocess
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
    env = {}
    exec(python.replace('study = "irf6"',f'study = "{k}"'),env)
    expected = prepare_expression(data,k,m["scale"])
    assert expected.scale==env["meta"].units and expected.rule==env["meta"].rule
    np.testing.assert_allclose(env["x"],expected.values,atol=1e-13,rtol=0)
    env["plt"].close("all")
    script = 'pdf(NULL)\nsource("scripts/analysis.R")\n'+r.replace('study = "irf6"',f'study = "{k}"')
    script += '''
source_data = readRDS(file.path("curated",paste0(study,".rds")))
target = prepare_expression(source_data$expression,study,source_data$scale)
stopifnot(identical(dimnames(x),dimnames(target$values)),target$scale==meta$units,
          max(abs(x-target$values))<1e-13)
cat("PCA",sprintf("%.10f",pct),"\\n")
'''
    res = subprocess.run(["Rscript","--vanilla","-"],text=True,input=script,stdout=subprocess.PIPE,check=True)
    np.testing.assert_allclose(np.array(res.stdout.split("PCA ")[-1].split(),dtype=float),env["pct"],atol=1e-7,rtol=0)
    if k=="irf6":
        assert abs(env["delta"]+3.05743235841)<1e-8
        alt = {}
        exec(python.replace("1448745_s_at","1420183_at").replace("3.05743235841","2.62987269684"),alt)
        assert abs(alt["delta"]+2.62987269684)<1e-8
        subprocess.run(["Rscript","--vanilla","-"],input=script.replace("1448745_s_at","1420183_at").replace("3.05743235841","2.62987269684"),text=True,check=True,stdout=subprocess.PIPE)
    print(k,"verified",flush=True)
