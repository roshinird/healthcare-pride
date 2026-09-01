import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# LOAD DATA
# ============================================================

df = pd.read_csv("data/healthcare_cleaned.csv")

print("Cleaned dataset loaded successfully.")
print("Total Patients:", len(df))


# ============================================================
# DATA
# ============================================================

condition_counts = df["Medical Condition"].value_counts()
admission_counts = df["Admission Type"].value_counts()
age_group_counts = df["Age Group"].value_counts()
gender_counts = df["Gender"].value_counts()
insurance_counts = df["Insurance Provider"].value_counts()


# ============================================================
# MATHEMATICAL VALUES
# ============================================================

average_billing = df["Billing Amount"].mean()
median_billing = df["Billing Amount"].median()
minimum_billing = df["Billing Amount"].min()
maximum_billing = df["Billing Amount"].max()
std_billing = df["Billing Amount"].std()

average_age = df["Age"].mean()
median_age = df["Age"].median()

average_stay = df["Hospital Stay"].mean()
minimum_stay = df["Hospital Stay"].min()
maximum_stay = df["Hospital Stay"].max()


# ============================================================
# CREATE FIGURE
# ============================================================

fig = plt.figure(figsize=(18, 22))

fig.suptitle(
    "Healthcare Analytics - Data Visualization",
    fontsize=24,
    fontweight="bold",
    y=0.98
)


# ============================================================
# 1. MEDICAL CONDITION - PIE
# ============================================================

ax1 = plt.subplot(3, 2, 1)

ax1.pie(
    condition_counts.values,
    labels=condition_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    textprops={"fontsize": 9}
)

ax1.set_title(
    "Medical Conditions",
    fontsize=15,
    fontweight="bold",
    pad=15
)


# ============================================================
# 2. ADMISSION TYPE - BAR
# ============================================================

ax2 = plt.subplot(3, 2, 2)

bars = ax2.bar(
    admission_counts.index,
    admission_counts.values
)

ax2.set_title(
    "Admission Types",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax2.set_xlabel("Admission Type")
ax2.set_ylabel("Patients")

ax2.tick_params(axis="x", rotation=0)

for bar in bars:
    height = bar.get_height()

    ax2.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{int(height):,}",
        ha="center",
        va="bottom",
        fontsize=9
    )


# ============================================================
# 3. AGE GROUP - BAR
# ============================================================

ax3 = plt.subplot(3, 2, 3)

bars = ax3.bar(
    age_group_counts.index,
    age_group_counts.values
)

ax3.set_title(
    "Age Groups",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax3.set_xlabel("Age Group")
ax3.set_ylabel("Patients")

ax3.tick_params(
    axis="x",
    rotation=15
)


# ============================================================
# 4. GENDER - PIE
# ============================================================

ax4 = plt.subplot(3, 2, 4)

ax4.pie(
    gender_counts.values,
    labels=gender_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    textprops={"fontsize": 11}
)

ax4.set_title(
    "Gender Distribution",
    fontsize=15,
    fontweight="bold",
    pad=15
)


# ============================================================
# 5. INSURANCE - BAR
# ============================================================

ax5 = plt.subplot(3, 2, 5)

bars = ax5.bar(
    insurance_counts.index,
    insurance_counts.values
)

ax5.set_title(
    "Insurance Providers",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax5.set_xlabel("Insurance Provider")
ax5.set_ylabel("Patients")

ax5.tick_params(
    axis="x",
    rotation=25
)


# ============================================================
# 6. BILLING - HISTOGRAM
# ============================================================

ax6 = plt.subplot(3, 2, 6)

ax6.hist(
    df["Billing Amount"],
    bins=25
)

ax6.set_title(
    "Billing Distribution",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax6.set_xlabel("Billing Amount")
ax6.set_ylabel("Patients")


# ============================================================
# 7. HOSPITAL STAY
# ============================================================

fig2, ax7 = plt.subplots(
    figsize=(12, 6)
)

ax7.hist(
    df["Hospital Stay"],
    bins=30
)

ax7.set_title(
    "Hospital Stay Distribution",
    fontsize=18,
    fontweight="bold",
    pad=15
)

ax7.set_xlabel("Hospital Stay (Days)")
ax7.set_ylabel("Number of Patients")

plt.tight_layout()

plt.savefig(
    "data/visualizations/hospital_stay_distribution.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

plt.close(fig2)


# ============================================================
# 8. MATHEMATICAL ANALYSIS
# ============================================================

print("\n")
print("=" * 60)
print("MATHEMATICAL ANALYSIS")
print("=" * 60)

print("\nBilling:")
print(f"Mean       : {average_billing:,.2f}")
print(f"Median     : {median_billing:,.2f}")
print(f"Minimum    : {minimum_billing:,.2f}")
print(f"Maximum    : {maximum_billing:,.2f}")
print(f"Std. Dev.  : {std_billing:,.2f}")

print("\nAge:")
print(f"Mean       : {average_age:.1f}")
print(f"Median     : {median_age:.1f}")

print("\nHospital Stay:")
print(f"Mean       : {average_stay:.1f} days")
print(f"Minimum    : {minimum_stay} days")
print(f"Maximum    : {maximum_stay} days")


# ============================================================
# SHOW MAIN VISUALIZATION
# ============================================================

plt.tight_layout(
    rect=[0, 0, 1, 0.96],
    h_pad=4,
    w_pad=4
)

plt.savefig(
    "data/visualizations/healthcare_visualization_summary.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

plt.close(fig)


# ============================================================
# KEY INSIGHTS - TERMINAL
# ============================================================

print("\n")
print("=" * 60)
print("KEY INSIGHTS")
print("=" * 60)

print(
    f"\n1. {condition_counts.idxmax()} is the most common condition "
    f"with {condition_counts.max():,} patients."
)

print(
    f"2. {admission_counts.idxmax()} is the most common admission "
    f"type with {admission_counts.max():,} patients."
)

print(
    f"3. {age_group_counts.idxmax()} is the largest age group "
    f"with {age_group_counts.max():,} patients."
)

print(
    f"4. Male and female patient counts are almost equal."
)

print(
    f"5. {insurance_counts.idxmax()} has the highest number "
    f"of patients."
)

print(
    f"6. Average billing is {average_billing:,.2f}."
)

print(
    f"7. Average hospital stay is {average_stay:.1f} days."
)

print("\n" + "=" * 60)

print(
    "Visualization and analysis completed successfully."
)

print("=" * 60)