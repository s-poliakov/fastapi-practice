import numpy as np
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error


rng = np.random.default_rng(42)

n_samples = 5000

area = rng.uniform(20, 200, n_samples)
rooms = rng.integers(1, 7, n_samples)
distance = rng.uniform(0, 30, n_samples)

X = np.column_stack(
    [area,
     rooms,
     distance]
    )

noise = rng.normal(
    loc=0,
    scale=300_000,
    size=n_samples
    )

y = (
     area * 100_000 +
     rooms * 200_000 - 
     distance * 50_000 +
     noise
)

X_train, X_test, y_train, y_test = (
    train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )
    )

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(
    y_test,
    predictions
)

print(f"MAE: {mae:,.2f} RUB")

print("Coef_:", model.coef_)
print("Intercept:", model.intercept_)

joblib.dump(model, "model.joblib")
