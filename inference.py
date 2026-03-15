import joblib
from sklearn.datasets import load_iris


def load_model(path="model.joblib"):
    return joblib.load(path)


def predict(model, data):
    iris = load_iris()
    prediction = model.predict([list(data.values())])[0]
    return iris.target_names[prediction]
