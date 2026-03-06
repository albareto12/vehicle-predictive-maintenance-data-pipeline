import numpy as np


def detect_drift(train_df, new_df):

    common_cols = set(train_df.columns).intersection(new_df.columns)

    drift_scores = []

    for col in common_cols:

        if np.issubdtype(train_df[col].dtype, np.number):

            diff = abs(train_df[col].mean() - new_df[col].mean())
            std = train_df[col].std()

            drift_scores.append(diff / (std + 1e-6))

    return np.mean(drift_scores)