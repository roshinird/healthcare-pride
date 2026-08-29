import pandas as pd
import sqlite3
import os

# Load the cleaned dataset
df = pd.read_csv("../data/healthcare_cleaned.csv")

# Create database folder
os.makedirs("../data/database", exist_ok=True)

# Create SQLite database
database_path = "../data/database/healthcare.db"

connection = sqlite3.connect(database_path)

# Store the dataframe as a SQL table
df.to_sql("patients", connection, if_exists="replace", index=False)

connection.close()

print("SQL database created successfully!")
print("Database:", database_path)
print("Table: patients")
print("Rows inserted:", len(df))