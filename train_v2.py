import numpy as np
from sklearn.ensemble import RandomForestRegressor
import joblib
import os

n_samples = 200
x1 = np.linspace(0, 10, n_samples)
x2 = x1 ** 2
x3 = x1 ** 3

X = np.stack([x1, x2, x3], axis=1)

y = 0.5 * x1 + 0.3 * x2 - 0.2 * x3

model = RandomForestRegressor(
    n_estimators=50,
    random_state=42
)
model.fit(X, y)

os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/model_v2.pkl")

print("Saved models/model_v2.pkl (3 features expected)")
