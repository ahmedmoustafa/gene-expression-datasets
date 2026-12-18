"""Run both published examples for every ZIP and compare all analysis values."""
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

import numpy as np

root = Path(__file__).resolve().parents[1]
guide = (root / "curated/README.md").read_text(encoding="utf-8")
python, r = [guide.split("```" + lang + "\n")[1].split("```")[0] for lang in ("python", "r")]
if not __debug__:
    raise RuntimeError("Run without -O")
for entry in json.loads((root / "curated/supplied_catalog.json").read_text()):
    k = entry["study"]
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / k
        with zipfile.ZipFile(root / "curated" / entry["archive"]) as archive:
            archive.extractall(tmp)
        env = {}
        exec(python.replace('"primates_diet"', json.dumps(folder.as_posix())), env)
        x, y = env["x"], env["analysis"]
        assert y.values.index.equals(x.index) and y.values.columns.equals(x.columns)
        expected = {"medulloblastoma": "x / ln(2)", "cognitive_aging": "log2(x + 1)", "irf6": "log2(x)",
                    "hdac1": "log2(x)", "african_apes": "log2(x)"}.get(k, "unchanged")
        assert y.rule == expected
        if k == "medulloblastoma":
            np.testing.assert_allclose(y.values * np.log(2), x, atol=1e-13, rtol=0)
        elif expected == "unchanged":
            assert y.values.equals(x)
        else:
            np.testing.assert_allclose(np.exp2(y.values), x + int(k == "cognitive_aging"), atol=1e-12, rtol=1e-13)
        code = r.replace('"analysis.R"', json.dumps((root / "scripts/analysis.R").as_posix())).replace('"primates_diet"', json.dumps(folder.as_posix()))
        code += '\nstopifnot(identical(dimnames(x), dimnames(analysis$values)))\n'
        code += 'writeLines(c(analysis$scale, analysis$rule), "rule.txt")\n'
        code += 'writeBin(as.double(analysis$values), "matrix.bin", endian="little")\n'
        subprocess.run(["Rscript", "--vanilla", "-"], input=code, text=True, cwd=tmp, check=True)
        assert (Path(tmp) / "rule.txt").read_text().splitlines() == [y.scale, y.rule]
        other = np.fromfile(Path(tmp) / "matrix.bin", dtype="<f8")
        np.testing.assert_allclose(other, y.values.to_numpy().ravel(order="F"), atol=1e-13, rtol=0)
        print(k, y.rule, "passed")
