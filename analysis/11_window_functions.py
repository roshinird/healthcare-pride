import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()

print("\nWINDOW FUNCTIONS - Billing Ranking")

cursor.execute("""
SELECT
    Name,
    "Medical Condition",
    "Billing Amount",

    ROW_NUMBER() OVER (
        ORDER BY "Billing Amount" DESC
    ) AS Row_Number,

    RANK() OVER (
        ORDER BY "Billing Amount" DESC
    ) AS Billing_Rank,

    DENSE_RANK() OVER (
        ORDER BY "Billing Amount" DESC
    ) AS Dense_Rank

FROM patients
LIMIT 10
""")

for row in cursor.fetchall():
    print(row)

connection.close()

print("\nWindow functions executed successfully!")