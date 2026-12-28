import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

df = pd.read_csv("StudentsPerformance_cleaned.csv")
print("Shape:", df.shape)

X = df.drop("math score", axis=1)
y = df["math score"]

print("Features shape:", X.shape)
print("Target shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5
r2 = r2_score(y_test, predictions)

print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("R-squared:", round(r2, 2))

result = pd.DataFrame({
    "Actual math score": y_test.values[:10],
    "Predicted math score": predictions[:10].round(2)
})
print("\nFirst 10 predictions:")
print(result)

plt.scatter(y_test, predictions)
plt.xlabel("Actual math score")
plt.ylabel("Predicted math score")
plt.show()

joblib.dump(model, "math_score_model.pkl")
print("\nModel saved as math_score_model.pkl")

loaded_model = joblib.load("math_score_model.pkl")
sample_prediction = loaded_model.predict(X_test.iloc[[0]])
print("Prediction from loaded model:", round(sample_prediction[0], 2))
