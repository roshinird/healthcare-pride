import pandas as pd

# Load the healthcare dataset
df = pd.read_csv("../data/healthcare_dataset.csv")

# Display the first 5 rows
print(df.head())

# Display number of rows and columns
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
# Display column names
print("Column names:")
print(df.columns.tolist())
# Display data types
print("Data types:")
print(df.dtypes)
# Check for missing values
print("Missing values:")
print(df.isnull().sum())
# Check for duplicate records
print("Duplicate records:", df.duplicated().sum())
# Check numerical data statistics
print("Numerical data statistics:")
print(df.describe())
# Check for negative billing amounts
negative_billing = (df["Billing Amount"] < 0).sum()
print("Negative billing records:", negative_billing)
# Remove records with negative billing amounts
df = df[df["Billing Amount"] >= 0]

print("Rows after removing invalid billing records:", df.shape[0])
# Remove duplicate records
df = df.drop_duplicates()

print("Rows after removing duplicates:", df.shape[0])
# Convert date columns to datetime format
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])
df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])

print("Date columns converted successfully.")
print(df[["Date of Admission", "Discharge Date"]].dtypes)
# Calculate hospital stay in days
df["Hospital Stay"] = (
    df["Discharge Date"] - df["Date of Admission"]
).dt.days

print("Hospital Stay statistics:")
print(df["Hospital Stay"].describe())
# Create age groups
def age_group(age):
    if age < 18:
        return "Child"
    elif age < 35:
        return "Young Adult"
    elif age < 60:
        return "Middle Aged"
    else:
        return "Senior"

df["Age Group"] = df["Age"].apply(age_group)

print("Age Group distribution:")
print(df["Age Group"].value_counts())
# Save the cleaned dataset
df.to_csv("../data/healthcare_cleaned.csv", index=False)

print("Cleaned dataset saved successfully.")
