import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
import os

n_samples = 200
x1 = np.linspace(0, 10, n_samples)
x2 = x1 ** 2
x3 = x1 ** 3

X = np.stack([x1, x2, x3], axis=1)

y = 2.0 * x1 + 0.5 * x2 - 0.1 * x3

model = LinearRegression()
model.fit(X, y)

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/model_v1.pkl")

print("Saved models/model_v1.pkl (3 features expected)")
