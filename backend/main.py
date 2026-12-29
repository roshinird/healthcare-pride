from fastapi import FastAPI
import sqlite3

# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Healthcare Analytics API",
    description="Backend API for Healthcare Analytics Dashboard",
    version="1.0.0"
)

# ============================================================
# DATABASE
# ============================================================

DATABASE_PATH = "data/database/healthcare.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


# ============================================================
# HOME
# ============================================================

@app.get("/")
def home():
    return {
        "message": "Healthcare Analytics API is running",
        "status": "success"
    }


# ============================================================
# TOTAL PATIENTS
# ============================================================

@app.get("/patients/count")
def patient_count():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM patients"
    )

    count = cursor.fetchone()[0]

    connection.close()

    return {
        "patient_count": count
    }


# ============================================================
# BILLING SUMMARY
# ============================================================

@app.get("/patients/billing")
def billing_summary():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            AVG([Billing Amount]),
            MIN([Billing Amount]),
            MAX([Billing Amount])
        FROM patients
    """)

    result = cursor.fetchone()

    connection.close()

    return {
        "average_billing": round(result[0], 2),
        "minimum_billing": round(result[1], 2),
        "maximum_billing": round(result[2], 2)
    }


# ============================================================
# HOSPITAL STAY
# ============================================================

@app.get("/patients/hospital-stay")
def hospital_stay():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            AVG([Hospital Stay]),
            MIN([Hospital Stay]),
            MAX([Hospital Stay])
        FROM patients
    """)

    result = cursor.fetchone()

    connection.close()

    return {
        "average_stay": round(result[0], 2),
        "minimum_stay": result[1],
        "maximum_stay": result[2]
    }


# ============================================================
# MEDICAL CONDITIONS
# ============================================================

@app.get("/patients/conditions")
def medical_conditions():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Medical Condition],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Medical Condition]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "medical_condition": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# ADMISSION TYPES
# ============================================================

@app.get("/patients/admission-types")
def admission_types():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Admission Type],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Admission Type]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "admission_type": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# GENDER
# ============================================================

@app.get("/patients/gender")
def gender_distribution():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            Gender,
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY Gender
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "gender": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# INSURANCE PROVIDER
# ============================================================

@app.get("/patients/insurance")
def insurance_providers():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Insurance Provider],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Insurance Provider]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "insurance_provider": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# ALL PATIENTS
# ============================================================

@app.get("/patients")
def get_patients():

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]


from fastapi import FastAPI
import sqlite3

# ============================================================
# FASTAPI APPLICATION

# ============================================================
# FASTAPI APPLICATION
# ============================================================

app = FastAPI(
    title="Healthcare Analytics API",
    description="Backend API for Healthcare Analytics Dashboard",
    version="1.0.0"
)

# ============================================================
# DATABASE
# ============================================================

DATABASE_PATH = "data/database/healthcare.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


# ============================================================
# HOME
# ============================================================

@app.get("/")
def home():
    return {
        "message": "Healthcare Analytics API is running",
        "status": "success"
    }


# ============================================================
# TOTAL PATIENTS
# ============================================================

@app.get("/patients/count")
def patient_count():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM patients"
    )

    count = cursor.fetchone()[0]

    connection.close()

    return {
        "patient_count": count
    }


# ============================================================
# BILLING SUMMARY
# ============================================================

@app.get("/patients/billing")
def billing_summary():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            AVG([Billing Amount]),
            MIN([Billing Amount]),
            MAX([Billing Amount])
        FROM patients
    """)

    result = cursor.fetchone()

    connection.close()

    return {
        "average_billing": round(result[0], 2),
        "minimum_billing": round(result[1], 2),
        "maximum_billing": round(result[2], 2)
    }


# ============================================================
# HOSPITAL STAY
# ============================================================

@app.get("/patients/hospital-stay")
def hospital_stay():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            AVG([Hospital Stay]),
            MIN([Hospital Stay]),
            MAX([Hospital Stay])
        FROM patients
    """)

    result = cursor.fetchone()

    connection.close()

    return {
        "average_stay": round(result[0], 2),
        "minimum_stay": result[1],
        "maximum_stay": result[2]
    }


# ============================================================
# MEDICAL CONDITIONS
# ============================================================

@app.get("/patients/conditions")
def medical_conditions():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Medical Condition],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Medical Condition]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "medical_condition": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# ADMISSION TYPES
# ============================================================

@app.get("/patients/admission-types")
def admission_types():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Admission Type],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Admission Type]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "admission_type": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# GENDER
# ============================================================

@app.get("/patients/gender")
def gender_distribution():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            Gender,
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY Gender
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "gender": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# INSURANCE PROVIDER
# ============================================================

@app.get("/patients/insurance")
def insurance_providers():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            [Insurance Provider],
            COUNT(*) AS Patient_Count
        FROM patients
        GROUP BY [Insurance Provider]
        ORDER BY Patient_Count DESC
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        {
            "insurance_provider": row[0],
            "patient_count": row[1]
        }
        for row in rows
    ]


# ============================================================
# ALL PATIENTS
# ============================================================

@app.get("/patients")
def get_patients():

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM patients
    """)

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]