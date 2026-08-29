import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned dataset
df = pd.read_csv("../data/healthcare_cleaned.csv")

# Create a 2 x 3 layout for all 6 visualizations
fig, axes = plt.subplots(2, 3, figsize=(18, 10))

# 1. Patients by Medical Condition
df["Medical Condition"].value_counts().plot(
    kind="bar",
    ax=axes[0, 0]
)
axes[0, 0].set_title("Patients by Medical Condition")
axes[0, 0].set_xlabel("Medical Condition")
axes[0, 0].set_ylabel("Number of Patients")
axes[0, 0].tick_params(axis="x", rotation=45)

# 2. Patients by Admission Type
df["Admission Type"].value_counts().plot(
    kind="bar",
    ax=axes[0, 1]
)
axes[0, 1].set_title("Patients by Admission Type")
axes[0, 1].set_xlabel("Admission Type")
axes[0, 1].set_ylabel("Number of Patients")

# 3. Patients by Age Group
df["Age Group"].value_counts().plot(
    kind="bar",
    ax=axes[0, 2]
)
axes[0, 2].set_title("Patients by Age Group")
axes[0, 2].set_xlabel("Age Group")
axes[0, 2].set_ylabel("Number of Patients")

# 4. Average Billing by Medical Condition
df.groupby("Medical Condition")["Billing Amount"].mean().sort_values(
    ascending=False
).plot(
    kind="bar",
    ax=axes[1, 0]
)
axes[1, 0].set_title("Average Billing by Medical Condition")
axes[1, 0].set_xlabel("Medical Condition")
axes[1, 0].set_ylabel("Average Billing")
axes[1, 0].tick_params(axis="x", rotation=45)

# 5. Average Hospital Stay by Medical Condition
df.groupby("Medical Condition")["Hospital Stay"].mean().sort_values(
    ascending=False
).plot(
    kind="bar",
    ax=axes[1, 1]
)
axes[1, 1].set_title("Average Hospital Stay by Medical Condition")
axes[1, 1].set_xlabel("Medical Condition")
axes[1, 1].set_ylabel("Average Stay (Days)")
axes[1, 1].tick_params(axis="x", rotation=45)

# 6. Patients by Insurance Provider
df["Insurance Provider"].value_counts().plot(
    kind="bar",
    ax=axes[1, 2]
)
axes[1, 2].set_title("Patients by Insurance Provider")
axes[1, 2].set_xlabel("Insurance Provider")
axes[1, 2].set_ylabel("Number of Patients")
axes[1, 2].tick_params(axis="x", rotation=45)

# Overall title
fig.suptitle(
    "Healthcare Analytics - Data Visualizations",
    fontsize=18
)

# Adjust layout
plt.tight_layout()

# Save the complete page
plt.savefig(
    "../data/visualizations/all_visualizations.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
print("All 6 visualizations saved successfully.")