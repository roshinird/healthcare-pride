import pandas as pd

# ==========================================
# LOAD HEALTHCARE DATASET
# ==========================================

df = pd.read_csv("../data/healthcare_dataset.csv")

print("==========================================")
print("       HEALTHCARE DATASET LOADING")
print("==========================================")

print("\nDataset loaded successfully!")

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Number of rows and columns
print("\nNumber of Records:", df.shape[0])
print("Number of Columns:", df.shape[1])

# Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
df.info()

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nNumber of Duplicate Records:")
print(df.duplicated().sum())

print("\n==========================================")
print("       DATASET LOADING COMPLETED")
print("==========================================")