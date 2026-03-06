import pandas as pd

def load_dataset(file, filename):

    if filename.lower().endswith(".csv"):
        return pd.read_csv(file, encoding="latin1", sep=None, engine="python")

    if filename.lower().endswith((".xls", ".xlsx")):
        return pd.read_excel(file)

    raise ValueError("Unsupported file format")