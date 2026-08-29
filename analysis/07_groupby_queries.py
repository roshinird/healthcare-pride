import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()


# ==========================================
# 1. COUNT + GROUP BY
# ==========================================

print("\n1. Number of Patients by Medical Condition")

cursor.execute("""
SELECT "Medical Condition", COUNT(*) AS Patient_Count
FROM patients
GROUP BY "Medical Condition"
ORDER BY Patient_Count DESC
""")

for row in cursor.fetchall():
    print(row)


# ==========================================
# 2. AVG + GROUP BY
# ==========================================

print("\n2. Average Billing by Medical Condition")

cursor.execute("""
SELECT "Medical Condition",
       ROUND(AVG("Billing Amount"), 2) AS Average_Billing
FROM patients
GROUP BY "Medical Condition"
ORDER BY Average_Billing DESC
""")

for row in cursor.fetchall():
    print(row)


# ==========================================
# 3. GROUP BY + HAVING
# ==========================================

print("\n3. Medical Conditions with More Than 9,150 Patients")

cursor.execute("""
SELECT "Medical Condition",
       COUNT(*) AS Patient_Count
FROM patients
GROUP BY "Medical Condition"
HAVING COUNT(*) > 9150
ORDER BY Patient_Count DESC
""")

for row in cursor.fetchall():
    print(row)


# Close connection
connection.close()

print("\nGROUP BY and aggregate queries executed successfully!")