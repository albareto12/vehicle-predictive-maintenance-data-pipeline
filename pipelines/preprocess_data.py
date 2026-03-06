def normalize_columns(df):

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


def detect_adherence_columns(df):

    cols = [c for c in df.columns if "adherencia" in c]

    if not cols:
        raise ValueError("Adherence columns not found")

    return cols