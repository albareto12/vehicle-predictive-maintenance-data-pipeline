def validate_dataframe(df):

    if df.empty:
        raise ValueError("Dataset is empty")

    if df.shape[0] < 5:
        raise ValueError("Dataset too small")

    return True