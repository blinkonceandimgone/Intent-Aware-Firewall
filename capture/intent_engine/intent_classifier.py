from capture.models.predict import predict
from capture.features.extractor import extract_features
from capture.features.preprocessor import preprocess

def classify(packet):
    features = extract_features(packet)
    features = preprocess(features)
    return predict(features)
