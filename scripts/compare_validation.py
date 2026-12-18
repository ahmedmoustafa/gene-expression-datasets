"""Compare regenerated biological results allowing only numerical roundoff."""
from pathlib import Path
import sys
import pandas as pd
for name in ("groups","influence","markers","design","covid"):
    def load(folder):
        return pd.read_csv(Path(folder)/(name+".tsv"),sep="\t",keep_default_na=False,na_values=["NA"])
    if name=="covid" and not (Path(sys.argv[1])/"covid.tsv").exists():
        print("Source-level COVID check requires the separate GEO cache")
        continue
    pd.testing.assert_frame_equal(load("validation"),load(sys.argv[1]),rtol=1e-7,atol=1e-10,check_dtype=False)
    print(name,"agrees")
