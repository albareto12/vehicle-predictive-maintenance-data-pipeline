def compute_adherence(df, adherence_cols):

    df["adherence_pct"] = df[adherence_cols].mean(axis=1)

    return df