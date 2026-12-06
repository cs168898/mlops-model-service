import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

def train(n_estimators: int = 100, max_depth: int = 5):
    # 1. Load & split data
    data = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        data.data, data.target, test_size=0.2, random_state=42
    )

    # 2. Point MLflow to a local experiment
    mlflow.set_experiment("iris-classifier-lab")

    # 3. Start a tracked run
    with mlflow.start_run():
        model = RandomForestClassifier(
            n_estimators=n_estimators, max_depth=max_depth, random_state=42
        )
        model.fit(X_train, y_train)

        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)

        # Log hyperparameters, metrics, and the serialized model artifact
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_metric("accuracy", acc)
        # we add the skops trusted types as it is a security feature of skops
        # because RandomForestClassifier relies on a low-level cython structure
        # therefore skops blocks it by default until u explicitely allow it
        mlflow.sklearn.log_model(
            model,
            name="model",
            skops_trusted_types=["sklearn.tree._tree.Tree"],
        )

        print(f"Run complete | n_estimators={n_estimators}, max_depth={max_depth}, accuracy={acc:.4f}")

if __name__ == "__main__":
    train(n_estimators=50, max_depth=3)
    train(n_estimators=100, max_depth=5)