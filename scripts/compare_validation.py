"""Compare regenerated biological results allowing only numerical roundoff."""
from pathlib import Path
import sys
import pandas as pd
for name in ("groups","markers"):
    def load(folder):
        return pd.read_csv(Path(folder)/("validation_"+name+".tsv"),sep="\t",keep_default_na=False,na_values=["NA"])
    pd.testing.assert_frame_equal(load("validation"),load(sys.argv[1]),rtol=1e-7,atol=1e-10,check_dtype=False)
    print(name,"agrees")
