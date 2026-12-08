# models/model_utils.py
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score

def train_models():
    # Đọc dữ liệu
    data_path = Path(__file__).resolve().parents[1] / "pima-indians-diabetes.csv"
    df = pd.read_csv(data_path)

    X = df.drop("Class", axis=1)
    y = df["Class"]

    # Chia train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Khởi tạo 3 mô hình
    models = {
        "Linear Regression": LinearRegression(),
        "KNN": KNeighborsClassifier(n_neighbors=5),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42)
    }

    trained_models = {}
    scores = {}

    for name, model in models.items():
        model.fit(X_train, y_train)

        # Linear Regression: cần chuyển output sang nhị phân
        if name == "Linear Regression":
            y_pred = model.predict(X_test)
            y_pred_class = [1 if p >= 0.5 else 0 for p in y_pred]
        else:
            y_pred_class = model.predict(X_test)

        acc = accuracy_score(y_test, y_pred_class)
        f1 = f1_score(y_test, y_pred_class)

        trained_models[name] = model
        scores[name] = {
            "accuracy": round(acc * 100, 2),
            "f1_score": round(f1 * 100, 2)
        }

    return trained_models, scores
