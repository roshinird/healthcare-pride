import pandas as pd

# ==========================================
# LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("../data/healthcare_cleaned.csv")

print("==========================================")
print("       HEALTHCARE DATA ANALYSIS")
print("==========================================")

print("\nCleaned dataset loaded successfully!")

print("\nDataset Shape:")
print(df.shape)

# ==========================================
# BASIC STATISTICAL ANALYSIS
# ==========================================

print("\n==========================================")
print("       BASIC STATISTICS")
print("==========================================")

print(df.describe())

# ==========================================
# MEDICAL CONDITION ANALYSIS
# ==========================================

print("\n==========================================")
print("       MEDICAL CONDITION DISTRIBUTION")
print("==========================================")

print(df["Medical Condition"].value_counts())

# ==========================================
# ADMISSION TYPE ANALYSIS
# ==========================================

print("\n==========================================")
print("       ADMISSION TYPE DISTRIBUTION")
print("==========================================")

print(df["Admission Type"].value_counts())

# ==========================================
# INSURANCE PROVIDER ANALYSIS
# ==========================================

print("\n==========================================")
print("       INSURANCE PROVIDER DISTRIBUTION")
print("==========================================")

print(df["Insurance Provider"].value_counts())

# ==========================================
# BILLING ANALYSIS
# ==========================================

print("\n==========================================")
print("       BILLING ANALYSIS")
print("==========================================")

print("Average Billing Amount:",
      round(df["Billing Amount"].mean(), 2))

print("Median Billing Amount:",
      round(df["Billing Amount"].median(), 2))

print("Minimum Billing Amount:",
      round(df["Billing Amount"].min(), 2))

print("Maximum Billing Amount:",
      round(df["Billing Amount"].max(), 2))

# ==========================================
# HOSPITAL STAY ANALYSIS
# ==========================================

print("\n==========================================")
print("       HOSPITAL STAY ANALYSIS")
print("==========================================")

print("Average Hospital Stay:",
      round(df["Hospital Stay"].mean(), 2), "days")

print("Median Hospital Stay:",
      round(df["Hospital Stay"].median(), 2), "days")

print("Minimum Hospital Stay:",
      df["Hospital Stay"].min(), "days")

print("Maximum Hospital Stay:",
      df["Hospital Stay"].max(), "days")

# ==========================================
# AGE ANALYSIS
# ==========================================

print("\n==========================================")
print("       AGE ANALYSIS")
print("==========================================")

print("Average Age:",
      round(df["Age"].mean(), 2))

print("Median Age:",
      round(df["Age"].median(), 2))

print("Minimum Age:",
      df["Age"].min())

print("Maximum Age:",
      df["Age"].max())

# ==========================================
# AVERAGE BILLING BY MEDICAL CONDITION
# ==========================================

print("\n==========================================")
print("   AVERAGE BILLING BY MEDICAL CONDITION")
print("==========================================")

billing_by_condition = df.groupby(
    "Medical Condition"
)["Billing Amount"].mean().round(2)

print(billing_by_condition)

# ==========================================
# AVERAGE HOSPITAL STAY BY CONDITION
# ==========================================

print("\n==========================================")
print(" AVERAGE HOSPITAL STAY BY MEDICAL CONDITION")
print("==========================================")

stay_by_condition = df.groupby(
    "Medical Condition"
)["Hospital Stay"].mean().round(2)

print(stay_by_condition)

print("\n==========================================")
print("       DATA ANALYSIS COMPLETED")
print("==========================================")