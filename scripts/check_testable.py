"""List features that a two-sample test cannot evaluate, and verify the published list.

A t test fails with "data are essentially constant" when both groups have no
variation. This happens when a feature has the same value in every sample of two
or more groups, for example at a detection floor or at zero. The script finds
those features in every supplied archive, by group and by the design cells formed
with a second recorded factor (batch or severity).

Run from the repository root:
    python scripts/check_testable.py            verify qc/qc_untestable_features.tsv
    python scripts/check_testable.py --write    regenerate the table
"""
import csv
import io
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

root = Path(__file__).resolve().parents[1]
target = root / "qc" / "qc_untestable_features.tsv"
options = dict(sep="\t", quoting=csv.QUOTE_NONE, keep_default_na=False)


def constant_cells(values, labels):
    """Return, for each feature, the labels of the cells in which it never varies."""
    names = list(dict.fromkeys(labels))
    flags = []
    for name in names:
        cell = values[:, np.asarray(labels) == name]
        flags.append(cell.max(axis=1) == cell.min(axis=1))
    return names, np.array(flags)


rows = []
for entry in json.loads((root / "curated" / "supplied_catalog.json").read_text(encoding="utf8")):
    study = entry["study"]
    with zipfile.ZipFile(root / "curated" / entry["archive"]) as archive:
        samples = pd.read_csv(io.BytesIO(archive.read(study + "/samples.tsv")), dtype=str, **options)
        x = pd.read_csv(io.BytesIO(archive.read(study + "/expression.tsv.gz")), compression="gzip",
                        dtype={"id": str}, **options).set_index("id")
    values = x.to_numpy()
    scopes = [("groups", samples.group.tolist())]
    for factor in ("batch", "severity"):
        if factor in samples:
            scopes.append((f"group x {factor}", (samples.group + " " + samples[factor]).tolist()))
    listed = set()
    for scope, labels in scopes:
        names, flags = constant_cells(values, labels)
        for i in np.flatnonzero(flags.sum(axis=0) >= 2):
            if x.index[i] not in listed:
                listed.add(x.index[i])
                rows.append(dict(study=study, id=x.index[i], scope=scope,
                                 constant_in="; ".join(n for n, f in zip(names, flags[:, i]) if f)))
    print(f"{study}: {len(listed)} of {len(x)} features", flush=True)

table = pd.DataFrame(rows, columns=["study", "id", "scope", "constant_in"])
text = table.to_csv(sep="\t", index=False, lineterminator="\n")
if "--write" in sys.argv:
    target.write_text(text, encoding="utf8")
elif target.read_text(encoding="utf8") != text:
    sys.exit("qc/qc_untestable_features.tsv is out of date. Review the change, then rerun with --write.")
print(len(table), "untestable features listed")
