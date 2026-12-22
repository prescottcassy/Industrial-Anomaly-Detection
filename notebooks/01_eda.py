from pathlib import Path
import pandas as pd
from preprocess
from preprocess import dataset_dir

files = list(Path(preprocess.dataset_dir).rglob("*.parquet"))
inv = pd.DataFrame({
    "event": [f.parent.name for f in files], 
    "source": [f.stem.split("_")[0] for f in files],
})
inv["source"] = inv["source"].where(~inv["source"].str.startswith("WELL"), "REAL")
print(pd.crosstab(inv["event"], inv["source"]))