import pandas as pd
import matplotlib.pyplot as plt
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score

df = pd.read_csv("train.csv")
print(df.head())
print(df.tail())
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print(df.dtypes)
print("Missing values:")
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Survived counts:")
print(df["Survived"].value_counts())
print("Survival rate by sex:")
print(df.groupby("Sex")["Survived"].mean())
print("Survival rate by class:")
print(df.groupby("Pclass")["Survived"].mean())

df["Survived"].value_counts().plot(kind="bar")
plt.xlabel("Survived")
plt.ylabel("Number of passengers")
plt.show()

df.groupby("Pclass")["Survived"].mean().plot(kind="bar")
plt.xlabel("Passenger class")
plt.ylabel("Survival rate")
plt.show()

X = df[["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]]
y = df["Survived"]
print("Features shape:", X.shape)
print("Target shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
print("Training rows:", len(X_train))
print("Testing rows:", len(X_test))

numeric_features = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
categorical_features = ["Sex", "Embarked"]

numeric_steps = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])
categorical_steps = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])
preprocessor = ColumnTransformer([
    ("num", numeric_steps, numeric_features),
    ("cat", categorical_steps, categorical_features)
])

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42),
    "SVM": SVC()
}

results = {}
for name, model in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])
    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    results[name] = accuracy
    print(name, "accuracy:", round(accuracy, 4))

best_name = max(results, key=results.get)
print("Best model:", best_name)

best_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", models[best_name])
])
best_pipeline.fit(X_train, y_train)
joblib.dump(best_pipeline, "titanic_model.pkl")
print("Model saved as titanic_model.pkl")

loaded_model = joblib.load("titanic_model.pkl")
sample = X_test.iloc[[0]]
print("Sample passenger:")
print(sample)
print("Prediction from loaded model:", loaded_model.predict(sample)[0])
print("Actual value:", y_test.iloc[0])
