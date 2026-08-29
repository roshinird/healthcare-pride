import pandas as pd
import numpy as np

# Load the cleaned healthcare dataset
df = pd.read_csv("../data/healthcare_cleaned.csv")

# Get billing amounts as a NumPy array
billing = df["Billing Amount"].to_numpy()

# NumPy calculations
average_billing = np.mean(billing)
median_billing = np.median(billing)
minimum_billing = np.min(billing)
maximum_billing = np.max(billing)
standard_deviation = np.std(billing)

print("NumPy Analysis of Billing Amount")
print("--------------------------------")
print("Average Billing:", round(average_billing, 2))
print("Median Billing:", round(median_billing, 2))
print("Minimum Billing:", round(minimum_billing, 2))
print("Maximum Billing:", round(maximum_billing, 2))
print("Standard Deviation:", round(standard_deviation, 2))