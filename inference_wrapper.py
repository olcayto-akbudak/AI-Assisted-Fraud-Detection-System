
import joblib
import numpy as np
import pandas as pd

scaler = joblib.load('scaler.joblib')
rf = joblib.load('rf_model.joblib')
iso = joblib.load('iso_model.joblib')

W_SUP = 0.7
W_UNSUP = 0.3

def score_transaction(df: pd.DataFrame):
    # df: pandas DataFrame with same feature columns used in training
    Xs = scaler.transform(df.values)
    rf_probs = rf.predict_proba(Xs)[:,1]
    iso_scores_raw = -iso.decision_function(Xs)
    iso_scores = (iso_scores_raw - iso_scores_raw.min()) / (iso_scores_raw.max() - iso_scores_raw.min() + 1e-12)
    ensemble = W_SUP * rf_probs + W_UNSUP * iso_scores
    return ensemble, rf_probs, iso_scores
