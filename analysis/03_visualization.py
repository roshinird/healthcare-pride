import pandas as pd
import matplotlib.pyplot as plt
import os

# Load the cleaned dataset
df = pd.read_csv("../data/healthcare_cleaned.csv")

# Create folder for visualizations
os.makedirs("../data/visualizations", exist_ok=True)


# ==========================================
# Visualization 1: Patients by Medical Condition
# ==========================================

condition_counts = df["Medical Condition"].value_counts()

plt.figure(figsize=(8, 5))
condition_counts.plot(kind="bar")

plt.title("Patients by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Number of Patients")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../data/visualizations/medical_condition.png", dpi=300)
plt.show()

print("Visualization 1 saved successfully.")


# ==========================================
# Visualization 2: Patients by Admission Type
# ==========================================

admission_counts = df["Admission Type"].value_counts()

plt.figure(figsize=(8, 5))
admission_counts.plot(kind="bar")

plt.title("Patients by Admission Type")
plt.xlabel("Admission Type")
plt.ylabel("Number of Patients")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("../data/visualizations/admission_type.png", dpi=300)
plt.show()

print("Visualization 2 saved successfully.")
# ==========================================
# Visualization 3: Patients by Age Group
# ==========================================

age_counts = df["Age Group"].value_counts()

plt.figure(figsize=(8, 5))
age_counts.plot(kind="bar")

plt.title("Patients by Age Group")
plt.xlabel("Age Group")
plt.ylabel("Number of Patients")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("../data/visualizations/age_group.png", dpi=300)
plt.show()

print("Visualization 3 saved successfully.")
# ==========================================
# Visualization 4: Average Billing by Medical Condition
# ==========================================

avg_billing = (
    df.groupby("Medical Condition")["Billing Amount"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
avg_billing.plot(kind="bar")

plt.title("Average Billing Amount by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Average Billing Amount")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../data/visualizations/average_billing.png", dpi=300)
plt.show()

print("Visualization 4 saved successfully.")
# ==========================================
# Visualization 5: Average Hospital Stay by Medical Condition
# ==========================================

avg_stay = (
    df.groupby("Medical Condition")["Hospital Stay"]
    .mean()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))
avg_stay.plot(kind="bar")

plt.title("Average Hospital Stay by Medical Condition")
plt.xlabel("Medical Condition")
plt.ylabel("Average Hospital Stay (Days)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../data/visualizations/average_hospital_stay.png", dpi=300)
plt.show()

print("Visualization 5 saved successfully.")
# ==========================================
# Visualization 6: Patients by Insurance Provider
# ==========================================

insurance_counts = df["Insurance Provider"].value_counts()

plt.figure(figsize=(8, 5))
insurance_counts.plot(kind="bar")

plt.title("Patients by Insurance Provider")
plt.xlabel("Insurance Provider")
plt.ylabel("Number of Patients")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("../data/visualizations/insurance_provider.png", dpi=300)
plt.show()

print("Visualization 6 saved successfully.")