"""Generate portable analysis packages for v1.1.0. No network or R required."""
from pathlib import Path
import csv, gzip, hashlib, io, json, sys, zipfile
import numpy as np
import pandas as pd
from analysis import prepare_expression

root = Path(__file__).resolve().parents[1]
base = root / "curated"
out = Path(sys.argv[1]) if len(sys.argv)>1 else root / "analysis"
out.mkdir(parents=True,exist_ok=True)
digest = lambda data: hashlib.sha256(data).hexdigest()
qc = {r["study"]:r for r in csv.DictReader((root/"qc/qc_normalization.tsv").read_text(encoding="utf8").splitlines(),delimiter="\t")}
rows = []
for m in json.loads((base/"supplied_catalog.json").read_text(encoding="utf8")):
    k = m["study"]
    path = base/m["archive"]
    if digest(path.read_bytes())!=m["sha256"]:
        raise ValueError(k)
    with zipfile.ZipFile(path) as z:
        read = lambda name: z.read(k+"/"+name)
        raw = read("expression.tsv.gz")
        x = pd.read_csv(io.BytesIO(raw),compression="gzip",sep="\t",dtype={"id":str},
                        na_filter=False,quoting=3,float_precision="round_trip").set_index("id")
        a = prepare_expression(x,k,m["scale"])
        if (a.rule,a.scale)!=(qc[k]["analysis_rule"],qc[k]["analysis_units"]):
            raise ValueError(k)
        if a.rule == "unchanged":
            data = raw
        else:
            buf = io.BytesIO()
            with gzip.GzipFile(fileobj=buf,mode="wb",mtime=0,compresslevel=9) as f:
                a.values.to_csv(f,sep="\t",index_label="id",float_format="%.13f",quoting=3,lineterminator="\n")
            data = buf.getvalue()
        files = {"analysis.tsv.gz":data,"samples.tsv":read("samples.tsv"),"features.tsv":read("features.tsv")}
    info = dict(study=k,collection="1.1.0",input_version=m["version"],input_sha256=m["sha256"],
                input_scale=m["scale"],rule=a.rule,units=a.scale,source=m["source"],paper=m["paper_url"])
    files["units.tsv"] = ("\t".join(info)+"\n"+"\t".join(info.values())+"\n").encode()
    files["provenance.json"] = (json.dumps(dict(input=m,normalization=qc[k],analysis=info),indent=2,ensure_ascii=False)+"\n").encode()
    files["README.md"] = (f"""# {m['title']}

Analysis edition v1.1.0 · {m['rows']:,} features × {m['samples']} profiles

Use analysis.tsv.gz directly in **{a.scale}** units. Source scale: {m['scale']}. Transformation: {a.rule}. Do not repeat it. Use the matched IDs in samples.tsv and features.tsv. Keep each study separate.

{qc[k]['interpretation']}

{m['citation']} {m['paper_url']} · {m['source_url']}

{m['reuse']} Collection contributions are dedicated under CC0. Original depositor terms remain applicable. The provenance record includes the original archive digest and processing description.

[Study guide](https://github.com/ahmedmoustafa/gene-expression-datasets/tree/main/datasets/{k}) · [Reuse](https://github.com/ahmedmoustafa/gene-expression-datasets/blob/main/reuse_and_citation.md)
""").encode()
    files["checksums.sha256"] = "".join(f"{digest(value)}  {name}\n" for name,value in files.items()).encode()
    archive = out/f"{k}_analysis.zip"
    with zipfile.ZipFile(archive,"w") as z:
        for name,value in files.items():
            entry = zipfile.ZipInfo(k+"_analysis/"+name,(2026,12,18,0,0,0))
            entry.create_system = 3
            entry.external_attr = 0o100644<<16
            z.writestr(entry,value,compress_type=zipfile.ZIP_STORED if name.endswith(".gz") else zipfile.ZIP_DEFLATED)
    rows.append(dict(info,archive=archive.name,sha256=digest(archive.read_bytes())))
    print(k,a.rule,flush=True)
with (out/"analysis_index.tsv").open("w",encoding="utf8",newline="") as f:
    writer = csv.DictWriter(f,delimiter="\t",fieldnames=rows[0].keys(),lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
(out/"analysis_checksums.sha256").write_bytes("".join(f"{r['sha256']}  {r['archive']}\n" for r in rows).encode())
