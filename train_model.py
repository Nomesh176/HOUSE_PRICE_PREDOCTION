import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Sample house data
data = {
    "area": [1000, 1500, 2000, 2500, 3000],
    "bedrooms": [2, 3, 3, 4, 5],
    "bathrooms": [1, 2, 2, 3, 4],
    "price": [3000000, 4500000, 6000000, 7500000, 9000000]
}

df = pd.DataFrame(data)

# Features and target
X = df[["area", "bedrooms", "bathrooms"]]
y = df["price"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open("model.pkl", "wb"))

print("Model trained and saved successfully!")