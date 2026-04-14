import pickle
from config import MODEL_PATH

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

def predict(features):
    return model.predict([features])[0]