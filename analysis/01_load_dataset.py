import pandas as pd


# ============================================================
# 1. LOAD THE HEALTHCARE DATASET
# ============================================================

df = pd.read_csv("data/healthcare_dataset.csv")

print("Dataset loaded successfully!")


# ============================================================
# 2. DISPLAY THE FIRST 5 ROWS
# ============================================================

print("\nFirst 5 rows:")
print(df.head())


# ============================================================
# 3. DISPLAY NUMBER OF ROWS AND COLUMNS
# ============================================================

print("\nDataset Shape:")

print("Rows:", df.shape[0])

print("Columns:", df.shape[1])


# ============================================================
# 4. DISPLAY COLUMN NAMES
# ============================================================

print("\nColumn names:")

print(df.columns.tolist())


# ============================================================
# 5. DISPLAY DATA TYPES
# ============================================================

print("\nData types:")

print(df.dtypes)


# ============================================================
# 6. CHECK FOR MISSING VALUES
# ============================================================

print("\nMissing values:")

print(df.isnull().sum())


# ============================================================
# 7. CHECK FOR DUPLICATE RECORDS
# ============================================================

print("\nDuplicate records:")

print(df.duplicated().sum())


# ============================================================
# 8. NUMERICAL DATA STATISTICS
# ============================================================

print("\nNumerical data statistics:")

print(df.describe())


# ============================================================
# 9. CHECK FOR NEGATIVE BILLING AMOUNTS
# ============================================================

negative_billing = (
    df["Billing Amount"] < 0
).sum()

print(
    "\nNegative billing records:",
    negative_billing
)


# ============================================================
# 10. REMOVE NEGATIVE BILLING RECORDS
# ============================================================

df = df[
    df["Billing Amount"] >= 0
]

print(
    "Rows after removing invalid billing records:",
    df.shape[0]
)


# ============================================================
# 11. REMOVE DUPLICATE RECORDS
# ============================================================

df = df.drop_duplicates()

print(
    "Rows after removing duplicates:",
    df.shape[0]
)


# ============================================================
# 12. CONVERT DATE COLUMNS TO DATETIME
# ============================================================

df["Date of Admission"] = pd.to_datetime(
    df["Date of Admission"]
)

df["Discharge Date"] = pd.to_datetime(
    df["Discharge Date"]
)

print(
    "\nDate columns converted successfully."
)

print(
    df[
        ["Date of Admission", "Discharge Date"]
    ].dtypes
)


# ============================================================
# 13. CALCULATE HOSPITAL STAY
# ============================================================

df["Hospital Stay"] = (
    df["Discharge Date"]
    - df["Date of Admission"]
).dt.days

print("\nHospital Stay statistics:")

print(
    df["Hospital Stay"].describe()
)


# ============================================================
# 14. CREATE AGE GROUPS
# ============================================================

def age_group(age):

    if age < 18:
        return "Child"

    elif age < 35:
        return "Young Adult"

    elif age < 60:
        return "Middle Aged"

    else:
        return "Senior"


df["Age Group"] = (
    df["Age"].apply(age_group)
)


print("\nAge Group distribution:")

print(
    df["Age Group"].value_counts()
)


# ============================================================
# 15. SAVE THE CLEANED DATASET
# ============================================================

df.to_csv(
    "data/healthcare_cleaned.csv",
    index=False
)

print(
    "\nCleaned dataset saved successfully."
)

print(
    "Saved as: data/healthcare_cleaned.csv"
)