import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()

print("\nCTE - Average Billing by Medical Condition")

cursor.execute("""
WITH condition_billing AS (
    SELECT
        "Medical Condition",
        ROUND(AVG("Billing Amount"), 2) AS Average_Billing
    FROM patients
    GROUP BY "Medical Condition"
)
SELECT
    "Medical Condition",
    Average_Billing
FROM condition_billing
WHERE Average_Billing > 25500
ORDER BY Average_Billing DESC
""")

for row in cursor.fetchall():
    print(row)

connection.close()

print("\nCTE query executed successfully!")