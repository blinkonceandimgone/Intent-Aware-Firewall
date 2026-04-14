from models.predict import predict
from features.extractor import extract_features
from features.preprocessor import preprocess

def classify(packet):
    features = extract_features(packet)
    features = preprocess(features)
    return predict(features)