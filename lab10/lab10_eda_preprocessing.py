import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("StudentsPerformance.csv")

print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nData types and non-null values:")
df.info()

print("\nDescriptive statistics:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())
print("\nDuplicate rows:", df.duplicated().sum())

print("\nGender counts:")
print(df["gender"].value_counts())
print("\nTest preparation counts:")
print(df["test preparation course"].value_counts())

plt.hist(df["math score"], bins=10, color="steelblue", edgecolor="white")
plt.xlabel("Math score")
plt.ylabel("Number of students")
plt.title("Distribution of Math Scores")
plt.savefig("math_score_histogram.png")
plt.close()

avg_math = df.groupby("test preparation course")["math score"].mean()
print("\nAverage math score by test preparation:")
print(avg_math)

avg_math.plot(kind="bar")
plt.xlabel("Test preparation course")
plt.ylabel("Average math score")
plt.title("Average Math Score by Test Preparation")
plt.xticks(rotation=0)
plt.savefig("test_preparation_math_average.png")
plt.close()

print("\nRows before cleaning:", len(df))

clean_df = df.copy()
clean_df = clean_df.drop_duplicates()

clean_df["math score"] = clean_df["math score"].fillna(clean_df["math score"].median())
clean_df["reading score"] = clean_df["reading score"].fillna(clean_df["reading score"].median())
clean_df["writing score"] = clean_df["writing score"].fillna(clean_df["writing score"].median())

clean_df["math score"] = clean_df["math score"].astype(int)
clean_df["reading score"] = clean_df["reading score"].astype(int)
clean_df["writing score"] = clean_df["writing score"].astype(int)

clean_df = clean_df.dropna()

clean_df = pd.get_dummies(clean_df,
    columns=["gender", "race/ethnicity",
    "parental level of education", "lunch",
    "test preparation course"],
    drop_first=True, dtype=int)

print("Rows after cleaning:", len(clean_df))
print("Shape after encoding:", clean_df.shape)
print("\nFirst five rows of cleaned data:")
print(clean_df.head())

clean_df.to_csv("StudentsPerformance_cleaned.csv", index=False)
print("\nCleaned file saved as StudentsPerformance_cleaned.csv")
