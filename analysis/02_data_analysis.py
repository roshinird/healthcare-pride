import pandas as pd

# Load the cleaned healthcare dataset
df = pd.read_csv("../data/healthcare_cleaned.csv")

print("Cleaned dataset loaded successfully!")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# Analysis 1: Patients by Medical Condition
print("\nPatients by Medical Condition:")
print(df["Medical Condition"].value_counts())
# Analysis 2: Patients by Admission Type
print("\nPatients by Admission Type:")
print(df["Admission Type"].value_counts())
# Analysis 3: Patients by Age Group
print("\nPatients by Age Group:")
print(df["Age Group"].value_counts())
# Analysis 4: Average billing amount by medical condition
print("\nAverage Billing Amount by Medical Condition:")
print(
    df.groupby("Medical Condition")["Billing Amount"]
    .mean()
    .sort_values(ascending=False)
)
# Analysis 5: Average hospital stay by medical condition
print("\nAverage Hospital Stay by Medical Condition:")
print(
    df.groupby("Medical Condition")["Hospital Stay"]
    .mean()
    .sort_values(ascending=False)
)
# Analysis 6: Patients by Insurance Provider
print("\nPatients by Insurance Provider:")
print(df["Insurance Provider"].value_counts())