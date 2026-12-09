from pathlib import Path
import mlflow
import mlflow.sklearn
import pandas as pd
import skops.io as sio
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

def train(n_estimators: int = 100, max_depth: int = 5):
    # 1. Load DVC-tracked dataset
    df = pd.read_csv("data/iris.csv")
    X = df.drop(columns=["target"])
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 2. Track experiment in MLflow
    mlflow.set_experiment("iris-classifier-lab")

    with mlflow.start_run():
        model = RandomForestClassifier(
            n_estimators=n_estimators, max_depth=max_depth, random_state=42
        )
        model.fit(X_train, y_train)

        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_metric("accuracy", acc)
        mlflow.sklearn.log_model(
            model,
            name="model",
            # we add the skops trusted types as it is a security feature of skops
            # because RandomForestClassifier relies on a low-level cython structure
            # therefore skops blocks it by default until u explicitely allow it
            skops_trusted_types=["sklearn.tree._tree.Tree"],
        )

        # 3. Export model artifact for FastAPI serving
        Path("models").mkdir(exist_ok=True)
        sio.dump(model, "models/iris_model.skops")

        print(f"Run complete | accuracy={acc:.4f} | saved models/iris_model.skops")

if __name__ == "__main__":
    train(n_estimators=100, max_depth=5)