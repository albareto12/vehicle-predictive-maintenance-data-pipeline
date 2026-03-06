import pandas as pd
from src.config import RAW_DATA


def ingest_dataset(file_path):

    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path, encoding="latin1")

    elif file_path.endswith(".xlsx"):
        df = pd.read_excel(file_path)

    else:
        raise ValueError("Unsupported format")

    return df