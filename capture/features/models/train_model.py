import os
import pickle
from config import MODEL_PATH

# Small dataset used for demo/testing. Replace with real dataset for production.
X = [
    [60, 6], [70, 6], [1500, 17], [2000, 17], [50, 1]
]
y = [
    "normal", "normal", "suspicious", "malicious", "normal"
]

def _build_fallback_model():
    class DummyModel:
        def __init__(self, X, y):
            self.X = X
            self.y = y

        def predict(self, X_in):
            # Simple rule-based prediction for demo: if length>1000 -> malicious/suspicious
            out = []
            for f in X_in:
                length = f[0]
                proto = f[1]
                if length > 1500:
                    out.append("malicious")
                elif length > 500:
                    out.append("suspicious")
                else:
                    out.append("normal")
            return out

    return DummyModel(X, y)

def train_and_save():
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    try:
        from sklearn.ensemble import RandomForestClassifier

        model = RandomForestClassifier()
        model.fit(X, y)
        print("Trained RandomForest model")
    except Exception:
        model = _build_fallback_model()
        print("sklearn not available — using fallback DummyModel")

    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    print("Model trained and saved to", MODEL_PATH)

if __name__ == "__main__":
    train_and_save()
