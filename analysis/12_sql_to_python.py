import sqlite3
import pandas as pd

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")

# SQL query
query = """
SELECT
    "Medical Condition",
    COUNT(*) AS Patient_Count,
    ROUND(AVG("Billing Amount"), 2) AS Average_Billing
FROM patients
GROUP BY "Medical Condition"
ORDER BY Patient_Count DESC
"""

# Execute SQL query and import the result into Pandas
result = pd.read_sql_query(query, connection)

print("\nSQL Result Imported into Python:")
print(result)

# Save the SQL result as a CSV file
result.to_csv("../data/sql_analysis_result.csv", index=False)

connection.close()

print("\nSQL results successfully exported to Python!")
print("Result saved as: ../data/sql_analysis_result.csv")