"""Preprocessing dependencies for the industrial anomaly detection dataset.
"""
import pandas as pd
import numpy as py
import matplotlib.pyplot as plt
import kagglehub
from pathlib import Path

# Download the dataset from Kaggle
dataset_dir = Path(kagglehub.dataset_download("afrniomelo/3w-dataset"))
print("Downloaded to:", dataset_dir)

# Find all data files
files = sorted(
    p for p in dataset_dir.rglob("*")
    if p.is_file() and p.suffix in {".parquet", ".csv"}
)
print(f"{len(files)} data files found")
for f in files[:10]:
    print(" ", f.relative_to(dataset_dir))

# Load the first data file into a DataFrame
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)
pd.set_option('display.max_colwidth', None)
first = files[0]
df = pd.read_parquet(first)
print(df.head(10))
