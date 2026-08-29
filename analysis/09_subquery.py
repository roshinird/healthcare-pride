import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()

print("\nSUBQUERY - Patients with Above Average Billing")

cursor.execute("""
SELECT
    Name,
    "Medical Condition",
    "Billing Amount"
FROM patients
WHERE "Billing Amount" > (
    SELECT AVG("Billing Amount")
    FROM patients
)
ORDER BY "Billing Amount" DESC
LIMIT 10
""")

for row in cursor.fetchall():
    print(row)

connection.close()

print("\nSubquery executed successfully!")