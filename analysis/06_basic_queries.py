import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()


# ==========================================
# 1. SELECT
# ==========================================

print("\n1. SELECT - First 5 Patients")

cursor.execute("""
SELECT Name, Age, Gender, "Medical Condition"
FROM patients
LIMIT 5
""")

for row in cursor.fetchall():
    print(row)


# ==========================================
# 2. WHERE
# ==========================================

print("\n2. WHERE - Patients with Diabetes")

cursor.execute("""
SELECT Name, Age, "Medical Condition"
FROM patients
WHERE "Medical Condition" = 'Diabetes'
LIMIT 5
""")

for row in cursor.fetchall():
    print(row)


# ==========================================
# 3. ORDER BY
# ==========================================

print("\n3. ORDER BY - Highest Billing Amounts")

cursor.execute("""
SELECT Name, "Medical Condition", "Billing Amount"
FROM patients
ORDER BY "Billing Amount" DESC
LIMIT 5
""")

for row in cursor.fetchall():
    print(row)


# Close database connection
connection.close()

print("\nBasic SQL queries executed successfully!")