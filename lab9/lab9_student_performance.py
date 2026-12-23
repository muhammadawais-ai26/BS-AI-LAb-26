import pandas as pd

df = pd.read_csv("StudentsPerformance.csv")

print("First five rows:")
print(df.head())

print("\nLast five rows:")
print(df.tail())

print("\nShape of dataset:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values in each column:")
print(df.isnull().sum())

target = "math score"
features = [
    "gender",
    "race/ethnicity",
    "parental level of education",
    "lunch",
    "test preparation course",
    "reading score",
    "writing score",
]

print("\nTarget column:", target)
print("Feature columns:")
for col in features:
    print("-", col)

