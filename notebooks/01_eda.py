from pathlib import Path
import sys
import pandas as pd
import preprocess

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


files = list(Path(preprocess.dataset_dir).rglob("*.parquet"))
inv = pd.DataFrame({
    "event": [f.parent.name for f in files], 
    "source": [f.stem.split("_")[0] for f in files],
})
inv["source"] = inv["source"].where(~inv["source"].str.startswith("WELL"), "REAL")
print(pd.crosstab(inv["event"], inv["source"]))