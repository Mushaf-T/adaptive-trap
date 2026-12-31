import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

# Small documented dataset covering Benign + 3 Attack Categories
DATA = [
    # service_type (0=ssh, 1=web), failed_logins, req_rate, unique_paths, has_sql, has_sensitive, payload_len, label
    [0, 0, 1, 1, 0, 0, 0, "Benign"],
    [0, 1, 1, 1, 0, 0, 0, "Benign"],
    [1, 0, 2, 1, 0, 0, 10, "Benign"],
    [1, 0, 3, 2, 0, 0, 15, "Benign"],
    [0, 0, 2, 1, 0, 0, 0, "Benign"],
    [1, 0, 1, 1, 0, 0, 5, "Benign"],
    # Brute Force
    [0, 6, 6, 1, 0, 0, 0, "Brute Force"],
    [0, 10, 10, 1, 0, 0, 0, "Brute Force"],
    [0, 15, 12, 1, 0, 0, 0, "Brute Force"],
    [0, 8, 8, 1, 0, 0, 0, "Brute Force"],
    [0, 20, 18, 1, 0, 0, 0, "Brute Force"],
    [0, 7, 7, 1, 0, 0, 0, "Brute Force"],
    # SQL Injection
    [1, 0, 2, 1, 1, 0, 28, "SQL Injection"],
    [1, 0, 3, 1, 1, 0, 42, "SQL Injection"],
    [1, 0, 4, 2, 1, 0, 35, "SQL Injection"],
    [1, 0, 1, 1, 1, 0, 50, "SQL Injection"],
    [1, 0, 5, 1, 1, 0, 30, "SQL Injection"],
    [1, 0, 2, 1, 1, 0, 22, "SQL Injection"],
    # Scanning
    [1, 0, 15, 8, 0, 1, 0, "Scanning"],
    [1, 0, 20, 12, 0, 1, 0, "Scanning"],
    [1, 0, 12, 6, 0, 1, 0, "Scanning"],
    [1, 0, 25, 15, 0, 1, 0, "Scanning"],
    [1, 0, 18, 10, 0, 1, 0, "Scanning"],
    [1, 0, 14, 7, 0, 1, 0, "Scanning"],
]

COLUMNS = [
    "service_type",
    "failed_login_count",
    "request_rate",
    "unique_paths_count",
    "has_sql_keyword",
    "has_sensitive_path",
    "payload_length",
    "label",
]


def main():
    df = pd.DataFrame(DATA, columns=COLUMNS)
    df.to_csv("detection/sample_data.csv", index=False)

    X = df.drop("label", axis=1)
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    print("=== Actual ML Evaluation Report ===")
    print(classification_report(y_test, y_pred, zero_division=0))

    joblib.dump(model, "detection/model.pkl")
    print("Model saved to detection/model.pkl")


if __name__ == "__main__":
    main()
