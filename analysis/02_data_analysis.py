import pandas as pd

# ============================================================
# LOAD CLEANED DATASET
# ============================================================

df = pd.read_csv("data/healthcare_cleaned.csv")

print("============================================================")
print("              HEALTHCARE DATA ANALYSIS")
print("============================================================")

print("\nCleaned dataset loaded successfully!")
print("Total Patients:", len(df))
print("Columns:", len(df.columns))


# ============================================================
# 1. PATIENTS BY MEDICAL CONDITION
# ============================================================

print("\n1. PATIENTS BY MEDICAL CONDITION")
print("----------------------------------------")

condition_counts = (
    df["Medical Condition"]
    .value_counts()
)

print(condition_counts)

print(
    "\nMost common condition:",
    condition_counts.idxmax()
)


# ============================================================
# 2. PATIENTS BY ADMISSION TYPE
# ============================================================

print("\n2. PATIENTS BY ADMISSION TYPE")
print("----------------------------------------")

admission_counts = (
    df["Admission Type"]
    .value_counts()
)

print(admission_counts)

print(
    "\nMost common admission type:",
    admission_counts.idxmax()
)


# ============================================================
# 3. AGE BAND DISTRIBUTION
# ============================================================

print("\n3. AGE BAND DISTRIBUTION")
print("----------------------------------------")


def create_age_band(age):

    if age <= 17:
        return "Pediatric (0-17)"

    elif age <= 64:
        return "Adult (18-64)"

    else:
        return "Senior (65+)"


df["Age Band"] = df["Age"].apply(create_age_band)

age_band_counts = (
    df["Age Band"]
    .value_counts()
)

print(age_band_counts)

print(
    "\nLargest age band:",
    age_band_counts.idxmax()
)


# ============================================================
# 4. GENDER DISTRIBUTION
# ============================================================

print("\n4. GENDER DISTRIBUTION")
print("----------------------------------------")

gender_counts = (
    df["Gender"]
    .value_counts()
)

print(gender_counts)

print(
    "\nLargest gender group:",
    gender_counts.idxmax()
)


# ============================================================
# 5. BLOOD TYPE DISTRIBUTION
# ============================================================

print("\n5. BLOOD TYPE DISTRIBUTION")
print("----------------------------------------")

blood_counts = (
    df["Blood Type"]
    .value_counts()
)

print(blood_counts)

print(
    "\nMost common blood type:",
    blood_counts.idxmax()
)


# ============================================================
# 6. TEST RESULTS BY ADMISSION TYPE
# ============================================================

print("\n6. TEST RESULTS BY ADMISSION TYPE")
print("----------------------------------------")

test_results = pd.crosstab(
    df["Admission Type"],
    df["Test Results"]
)

print(test_results)


# ============================================================
# 7. BILLING BY INSURANCE PROVIDER
# ============================================================

print("\n7. BILLING BY INSURANCE PROVIDER")
print("----------------------------------------")

billing_by_insurance = (
    df.groupby("Insurance Provider")["Billing Amount"]
    .agg(["sum", "mean"])
    .sort_values("sum", ascending=False)
)

billing_by_insurance.columns = [
    "Total Billing",
    "Average Billing"
]

print(
    billing_by_insurance.round(2)
)


# ============================================================
# 8. BILLING BY ADMISSION TYPE
# ============================================================

print("\n8. BILLING BY ADMISSION TYPE")
print("----------------------------------------")

billing_by_admission = (
    df.groupby("Admission Type")["Billing Amount"]
    .mean()
    .sort_values(ascending=False)
)

print(
    billing_by_admission.round(2)
)


# ============================================================
# 9. ABOVE-AVERAGE BILLING
# ============================================================

print("\n9. ABOVE-AVERAGE BILLING")
print("----------------------------------------")

overall_mean = df["Billing Amount"].mean()

above_average = (
    df["Billing Amount"] > overall_mean
).sum()

print(
    "Overall mean billing:",
    round(overall_mean, 2)
)

print(
    "Patients above average:",
    above_average
)


# ============================================================
# 10. IQR OUTLIER ANALYSIS
# ============================================================

print("\n10. BILLING OUTLIER ANALYSIS (IQR)")
print("----------------------------------------")

Q1 = df["Billing Amount"].quantile(0.25)
Q3 = df["Billing Amount"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df["Billing Amount"] < lower_limit) |
    (df["Billing Amount"] > upper_limit)
]

print("Q1:", round(Q1, 2))
print("Q3:", round(Q3, 2))
print("IQR:", round(IQR, 2))
print("Number of IQR outliers:", len(outliers))


# ============================================================
# 11. AVERAGE BILLING BY MEDICAL CONDITION
# ============================================================

print("\n11. AVERAGE BILLING BY MEDICAL CONDITION")
print("----------------------------------------")

billing_condition = (
    df.groupby("Medical Condition")["Billing Amount"]
    .mean()
    .sort_values(ascending=False)
)

print(
    billing_condition.round(2)
)

print(
    "\nHighest average billing condition:",
    billing_condition.idxmax()
)


# ============================================================
# 12. AVERAGE HOSPITAL STAY BY CONDITION
# ============================================================

print("\n12. AVERAGE HOSPITAL STAY BY MEDICAL CONDITION")
print("----------------------------------------")

stay_condition = (
    df.groupby("Medical Condition")["Hospital Stay"]
    .mean()
    .sort_values(ascending=False)
)

print(
    stay_condition.round(2)
)

print(
    "\nLongest average stay condition:",
    stay_condition.idxmax()
)


# ============================================================
# 13. MONTHLY ADMISSIONS TREND
# ============================================================

print("\n13. MONTHLY ADMISSIONS TREND")
print("----------------------------------------")

df["Date of Admission"] = pd.to_datetime(
    df["Date of Admission"],
    errors="coerce"
)

monthly_admissions = (
    df.groupby(
        df["Date of Admission"].dt.to_period("M")
    )
    .size()
)

print(monthly_admissions)

# 3-month rolling average
rolling_average = (
    monthly_admissions
    .rolling(3)
    .mean()
)

print("\n3-Month Rolling Average:")
print(rolling_average.round(2))


# ============================================================
# 14. TOP 10 HOSPITALS
# ============================================================

print("\n14. TOP 10 HOSPITALS BY PATIENT COUNT")
print("----------------------------------------")

hospital_counts = (
    df["Hospital"]
    .value_counts()
    .head(10)
)

print(hospital_counts)


# ============================================================
# 15. OVERALL BILLING SUMMARY
# ============================================================

print("\n15. OVERALL BILLING SUMMARY")
print("----------------------------------------")

print(
    "Average Billing:",
    round(df["Billing Amount"].mean(), 2)
)

print(
    "Median Billing:",
    round(df["Billing Amount"].median(), 2)
)

print(
    "Minimum Billing:",
    round(df["Billing Amount"].min(), 2)
)

print(
    "Maximum Billing:",
    round(df["Billing Amount"].max(), 2)
)


# ============================================================
# KEY INSIGHTS
# ============================================================

print("\n============================================================")
print("                    KEY INSIGHTS")
print("============================================================")

print(
    f"1. {condition_counts.idxmax()} is the most common medical condition."
)

print(
    f"2. {admission_counts.idxmax()} is the most common admission type."
)

print(
    f"3. {age_band_counts.idxmax()} is the largest age band."
)

print(
    f"4. {billing_condition.idxmax()} has the highest average billing."
)

print(
    f"5. {stay_condition.idxmax()} has the longest average hospital stay."
)

print(
    f"6. {above_average:,} patients have billing above the overall mean."
)

print(
    f"7. {hospital_counts.index[0]} has the highest patient count among hospitals."
)


# ============================================================
# COMPLETED
# ============================================================

print("\n============================================================")
print("              ANALYSIS COMPLETED SUCCESSFULLY")
print("============================================================")