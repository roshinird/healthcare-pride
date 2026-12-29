import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("data/healthcare_cleaned.csv")

# Create visualization folder
os.makedirs("data/visualizations", exist_ok=True)

# Set clean visualization style
sns.set_theme(style="whitegrid")


# ==========================================
# 1. MEDICAL CONDITION
# Horizontal Bar Chart
# ==========================================

condition_counts = df["Medical Condition"].value_counts().sort_values()

plt.figure(figsize=(10, 6))

bars = plt.barh(
    condition_counts.index,
    condition_counts.values
)

plt.title(
    "Patient Case Mix by Medical Condition",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Number of Patients", fontsize=12)
plt.ylabel("Medical Condition", fontsize=12)

plt.grid(axis="x", linestyle="--", alpha=0.3)
plt.grid(axis="y", visible=False)

for bar in bars:
    width = bar.get_width()

    plt.text(
        width + condition_counts.max() * 0.01,
        bar.get_y() + bar.get_height() / 2,
        f"{int(width):,}",
        va="center",
        fontsize=10
    )

plt.tight_layout()

plt.savefig(
    "data/visualizations/medical_condition.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 1 saved successfully.")


# ==========================================
# 2. ADMISSION TYPE
# Donut Chart
# ==========================================

admission_counts = df["Admission Type"].value_counts()

plt.figure(figsize=(8, 7))

plt.pie(
    admission_counts.values,
    labels=admission_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.78,
    wedgeprops={
        "width": 0.38,
        "edgecolor": "white"
    }
)

plt.text(
    0,
    0,
    f"{len(df):,}\nENCOUNTERS",
    ha="center",
    va="center",
    fontsize=14,
    fontweight="bold"
)

plt.title(
    "Admission Type Distribution",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.tight_layout()

plt.savefig(
    "data/visualizations/admission_type.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 2 saved successfully.")


# ==========================================
# 3. AGE GROUP
# Bar Chart
# ==========================================

age_counts = df["Age Group"].value_counts()

plt.figure(figsize=(10, 6))

bars = plt.bar(
    age_counts.index,
    age_counts.values
)

plt.title(
    "Patient Distribution by Age Group",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Age Group", fontsize=12)
plt.ylabel("Number of Patients", fontsize=12)

plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.grid(axis="x", visible=False)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + age_counts.max() * 0.01,
        f"{int(height):,}",
        ha="center",
        fontsize=10
    )

plt.tight_layout()

plt.savefig(
    "data/visualizations/age_group.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 3 saved successfully.")


# ==========================================
# 4. BILLING AMOUNT
# Box Plot
# ==========================================

plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="Medical Condition",
    y="Billing Amount"
)

plt.title(
    "Billing Amount Distribution by Condition",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Medical Condition", fontsize=12)
plt.ylabel("Billing Amount", fontsize=12)

plt.xticks(rotation=30)

plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.grid(axis="x", visible=False)

plt.tight_layout()

plt.savefig(
    "data/visualizations/average_billing.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 4 saved successfully.")


# ==========================================
# 5. HOSPITAL STAY
# Box Plot
# ==========================================

plt.figure(figsize=(11, 6))

sns.boxplot(
    data=df,
    x="Medical Condition",
    y="Hospital Stay"
)

plt.title(
    "Hospital Stay Distribution by Condition",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Medical Condition", fontsize=12)
plt.ylabel("Hospital Stay (Days)", fontsize=12)

plt.xticks(rotation=30)

plt.grid(axis="y", linestyle="--", alpha=0.3)
plt.grid(axis="x", visible=False)

plt.tight_layout()

plt.savefig(
    "data/visualizations/average_hospital_stay.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 5 saved successfully.")


# ==========================================
# 6. INSURANCE PROVIDER
# Horizontal Bar Chart
# ==========================================

insurance_counts = (
    df["Insurance Provider"]
    .value_counts()
    .sort_values()
)

plt.figure(figsize=(10, 6))

bars = plt.barh(
    insurance_counts.index,
    insurance_counts.values
)

plt.title(
    "Patient Distribution by Insurance Provider",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Number of Patients", fontsize=12)
plt.ylabel("Insurance Provider", fontsize=12)

plt.grid(axis="x", linestyle="--", alpha=0.3)
plt.grid(axis="y", visible=False)

for bar in bars:

    width = bar.get_width()

    plt.text(
        width + insurance_counts.max() * 0.01,
        bar.get_y() + bar.get_height() / 2,
        f"{int(width):,}",
        va="center",
        fontsize=10
    )

plt.tight_layout()

plt.savefig(
    "data/visualizations/insurance_provider.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 6 saved successfully.")


# ==========================================
# 7. CORRELATION HEATMAP
# Numerical Healthcare Variables
# ==========================================

numerical_columns = [
    "Age",
    "Billing Amount",
    "Hospital Stay"
]

# Select columns that exist in the dataset
available_columns = [
    column
    for column in numerical_columns
    if column in df.columns
]

correlation = df[available_columns].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    linewidths=1,
    square=True
)

plt.title(
    "Correlation Between Healthcare Variables",
    fontsize=18,
    fontweight="bold",
    loc="left"
)

plt.xlabel("Healthcare Variables")
plt.ylabel("Healthcare Variables")

plt.tight_layout()

plt.savefig(
    "data/visualizations/correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Visualization 7 saved successfully.")


# ==========================================
# FINAL MESSAGE
# ==========================================

print("\n==============================================")
print("ALL VISUALIZATIONS CREATED SUCCESSFULLY")
print("==============================================")

print("1. Medical Condition - Horizontal Bar Chart")
print("2. Admission Type - Donut Chart")
print("3. Age Group - Bar Chart")
print("4. Billing Amount - Box Plot")
print("5. Hospital Stay - Box Plot")
print("6. Insurance Provider - Horizontal Bar Chart")
print("7. Healthcare Variables - Correlation Heatmap")

print("==============================================")
print("Saved inside: data/visualizations/")
print("==============================================")
