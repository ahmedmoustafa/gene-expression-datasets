"""Check ZIP contents with Python and base R against the compatibility objects."""
from pathlib import Path
import hashlib
import json
import sys
import re
import subprocess
import tempfile
import zipfile
import numpy as np
import pandas as pd

if not __debug__:
    sys.exit("Validation requires Python without -O")
base = Path(sys.argv[1] if len(sys.argv)>1 else "curated").resolve()
print("pandas",pd.__version__,"NumPy",np.__version__,flush=True)
catalog = json.loads((base/"supplied_catalog.json").read_text(encoding="utf8"))
assert len(catalog)==len(set(m["study"] for m in catalog))==12
for m in catalog:
    k = m["study"]
    assert re.fullmatch("[a-z0-9_]+", k) and m["archive"] == k+".zip"
    path = base/m["archive"]
    assert hashlib.sha256(path.read_bytes()).hexdigest()==m["sha256"]
    members = {"expression.tsv.gz","features.tsv","samples.tsv","metadata.json","study.tsv","README.md"}
    with tempfile.TemporaryDirectory() as temp, zipfile.ZipFile(path) as z:
        assert sorted(z.namelist())==sorted(k+"/"+f for f in members|{"checksums.sha256"})
        z.extractall(temp)
        d = Path(temp)/k
        sums = {f:h for h,f in (line.split() for line in (d/"checksums.sha256").read_text().splitlines())}
        assert set(sums)==members
        for f,h in sums.items():
            assert hashlib.sha256((d/f).read_bytes()).hexdigest()==h
        meta = json.loads((d/"metadata.json").read_text(encoding="utf8"))
        assert meta=={f:v for f,v in m.items() if f not in ("archive","bytes","sha256")}
        summary=pd.read_csv(d/"study.tsv",sep="\t",dtype=str).iloc[0]
        assert all(str(meta[key])==value for key,value in summary.items())
        opts = dict(sep="\t",keep_default_na=False,na_values=[""],quoting=3)
        s = pd.read_csv(d/"samples.tsv",dtype=str,**opts)
        f = pd.read_csv(d/"features.tsv",dtype=str,**opts)
        x = pd.read_csv(d/"expression.tsv.gz",dtype={"id":str},float_precision="round_trip",**opts).set_index("id")
        assert x.shape==(m["rows"],m["samples"]) and x.index.is_unique and x.columns.is_unique
        assert x.columns.tolist()==s.id.tolist() and x.index.tolist()==f.id.tolist()
        assert s.group.value_counts().to_dict()==meta["groups"]
        assert np.isfinite(x.to_numpy()).all()
        x.to_numpy(dtype="<f8").tofile(d/"python.bin")
        for table,name in [(s,"samples"),(f,"features")]:
            table.to_csv(d/(name+".check"),sep="\t",index=False,lineterminator="\n",quoting=3)
            assert (d/(name+".check")).read_bytes()==(d/(name+".tsv")).read_bytes()
        subprocess.run(["Rscript","--vanilla","scripts/check_portable.R",str(d),*sys.argv[2:]],check=True)
