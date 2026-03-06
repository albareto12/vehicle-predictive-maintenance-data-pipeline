import joblib
import numpy as np
from src.config import MODEL_PATH

def load_model():

    return joblib.load(MODEL_PATH)

def predict(model, X):

    preds = model.predict(X)

    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(X)[:,1]
    else:
        probs = np.where(preds == 1, 0.9, 0.1)

    return preds, probs