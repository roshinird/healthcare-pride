import pandas as pd

# Load the healthcare dataset
df = pd.read_csv("data/healthcare_dataset.csv")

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