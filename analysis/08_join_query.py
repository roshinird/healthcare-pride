import sqlite3

# Connect to the healthcare database
connection = sqlite3.connect("../data/database/healthcare.db")
cursor = connection.cursor()

# Create a second table for insurance providers
cursor.execute("""
CREATE TABLE IF NOT EXISTS insurance_providers (
    Provider_Name TEXT PRIMARY KEY,
    Provider_Type TEXT
)
""")

# Insert insurance provider information
providers = [
    ("Cigna", "Private"),
    ("Medicare", "Government"),
    ("UnitedHealthcare", "Private"),
    ("Blue Cross", "Private"),
    ("Aetna", "Private")
]

cursor.executemany("""
INSERT OR IGNORE INTO insurance_providers
(Provider_Name, Provider_Type)
VALUES (?, ?)
""", providers)

connection.commit()


# ==========================================
# JOIN
# ==========================================

print("\nJOIN - Patients with Insurance Provider Details")

cursor.execute("""
SELECT
    p.Name,
    p.Age,
    p."Medical Condition",
    p."Insurance Provider",
    i.Provider_Type
FROM patients p
JOIN insurance_providers i
ON p."Insurance Provider" = i.Provider_Name
LIMIT 10
""")

for row in cursor.fetchall():
    print(row)


connection.close()

print("\nJOIN query executed successfully!")