"""
inference.py - Batch inference for CI/CD build failure prediction.
Author : Aarsham Shahzad (FA23-BSE-130)

Reads : /input/data/cicd_build_test_data.csv   (override with INPUT_FILE)
Writes: /output/predictions.csv                (override with OUTPUT_FILE)
"""
import os
import sys

import joblib
import pandas as pd

MODEL_FILE = os.getenv("MODEL_FILE", "model.pkl")
INPUT_FILE = os.getenv("INPUT_FILE", "/input/data/cicd_build_test_data.csv")
OUTPUT_FILE = os.getenv("OUTPUT_FILE", "/output/predictions.csv")
TARGET = "build_status"


def main():
    if not os.path.exists(INPUT_FILE):
        sys.exit(f"[inference] ERROR: input file not found: {INPUT_FILE}")

    bundle = joblib.load(MODEL_FILE)
    model, features = bundle["model"], bundle["features"]
    print(f"[inference] Model loaded from {MODEL_FILE}")

    df = pd.read_csv(INPUT_FILE)
    print(f"[inference] Read {len(df)} builds from {INPUT_FILE}")

    # The target column must never be used as an input feature
    X = df.drop(columns=[TARGET], errors="ignore")[features]

    labels = model.predict(X)
    fail_prob = model.predict_proba(X)[:, list(model.classes_).index(0)]

    out = pd.DataFrame({
        "build_id": df["build_id"],
        "predicted_build_status": labels,
        "prediction": ["SUCCESS" if v == 1 else "FAILURE" for v in labels],
        "failure_probability": fail_prob.round(3),
    })

    os.makedirs(os.path.dirname(OUTPUT_FILE) or ".", exist_ok=True)
    out.to_csv(OUTPUT_FILE, index=False)

    n_fail = int((labels == 0).sum())
    print(f"[inference] Predicted SUCCESS: {len(out) - n_fail} | FAILURE: {n_fail}")
    if TARGET in df.columns:   # test file happens to include labels -> report accuracy
        acc = (labels == df[TARGET]).mean()
        print(f"[inference] Accuracy against provided labels: {acc:.3f}")
    print(f"[inference] Predictions written to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
