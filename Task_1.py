import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, "train.csv")
if not os.path.exists(csv_path):
    raise FileNotFoundError(
        f"Required dataset not found: {csv_path}\nPlace train.csv in the same folder as Task_1.py"
    )

df = pd.read_csv(csv_path)

print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df.drop("Cabin", axis=1, inplace=True)

df.drop_duplicates(inplace=True)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

df["Sex"] = df["Sex"].map({"male": 0, "female": 1})

df["Embarked"] = df["Embarked"].map({
    "S": 0,
    "C": 1,
    "Q": 2
})

print("\nData After Preprocessing:")
print(df.head())

print("\nSummary Statistics:")
print(df.describe())
plt.figure(figsize=(5, 4))
sns.countplot(x="Survived", data=df)
plt.title("Survival Count")
plt.show()

plt.figure(figsize=(6, 4))
plt.hist(df["Age"], bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True)
plt.title("Correlation Heatmap")
plt.show()

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

print("\nNew Feature Created:")
print(df[["FamilySize"]].head())

df.to_csv("titanic_processed.csv", index=False)

print("\nProcessed dataset saved as titanic_processed.csv")
