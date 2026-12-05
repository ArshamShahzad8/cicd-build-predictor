"""
train.py - Trains a Random Forest model that predicts CI/CD build outcome.
Author : Aarsham Shahzad (FA23-BSE-130)
Usage  : python train.py
Output : model.pkl  (model + feature list, saved with joblib)
"""
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, train_test_split

DATA_FILE = "data/cicd_build_training_dataset.csv"
MODEL_FILE = "model.pkl"
TARGET = "build_status"
FEATURES = [
    "changed_files",
    "build_duration",
    "previous_test_failures",
    "dependency_changes",
    "previous_build_errors",
]


def main():
    df = pd.read_csv(DATA_FILE)
    print(f"[train] Loaded {len(df)} rows from {DATA_FILE}")
    print(f"[train] Class balance (build_status):\n{df[TARGET].value_counts()}\n")

    X = df[FEATURES]          # build_id and build_status are NOT used as inputs
    y = df[TARGET]

    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.25, random_state=130, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=130,
        n_jobs=-1,
    )

    cv = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")
    print(f"[train] 5-fold CV accuracy: {cv.mean():.3f} (+/- {cv.std():.3f})")

    model.fit(X_train, y_train)
    pred = model.predict(X_val)
    print(f"[train] Validation accuracy: {accuracy_score(y_val, pred):.3f}")
    print("[train] Confusion matrix:\n", confusion_matrix(y_val, pred))
    print(classification_report(y_val, pred, target_names=["FAILURE (0)", "SUCCESS (1)"]))

    print("[train] Feature importance:")
    for name, imp in sorted(zip(FEATURES, model.feature_importances_), key=lambda t: -t[1]):
        print(f"   {name:<24} {imp:.3f}")

    # Refit on the full dataset before saving
    model.fit(X, y)
    joblib.dump({"model": model, "features": FEATURES}, MODEL_FILE)
    print(f"\n[train] Model saved to {MODEL_FILE}")


if __name__ == "__main__":
    main()
