"""Preprocessing dependencies for the industrial anomaly detection dataset.
"""
import pandas as pd
import numpy as py
import matplotlib.pyplot as plt
import kagglehub
from kagglehub import KaggleDatasetAdapter

""" Load the dataset
"""
file_path = ""

# Load the latest version
df = kagglehub.load_dataset(
  KaggleDatasetAdapter.PANDAS,
  "afrniomelo/3w-dataset",
  file_path,
  # Provide any additional arguments like 
  # sql_query or pandas_kwargs. See the 
  # documenation for more information:
  # https://github.com/Kaggle/kagglehub/blob/main/README.md#kaggledatasetadapterpandas
)

print("First 5 records:", df.head())
