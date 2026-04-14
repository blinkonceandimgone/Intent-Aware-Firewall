import pickle
from sklearn.ensemble import RandomForestClassifier

# Dummy dataset (replace with CICIDS later)
X = [
    [60, 6], [70, 6], [1500, 17], [2000, 17], [50, 1]
]
y = [
    "normal", "normal", "suspicious", "malicious", "normal"
]

model = RandomForestClassifier()
model.fit(X, y)

with open("models/saved_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model trained and saved")