import pickle
from config import MODEL_PATH

def _load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)

_model = None

def predict(features):
    global _model
    if _model is None:
        _model = _load_model()
    return _model.predict([features])[0]
