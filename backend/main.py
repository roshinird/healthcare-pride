from fastapi import FastAPI
import sqlite3

app = FastAPI(
    title="Healthcare Analytics API",
    description="API for the Healthcare Analytics project",
    version="1.0.0"
)

DATABASE_PATH = "data/database/healthcare.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


@app.get("/")
def home():
    return {
        "message": "Healthcare Analytics API is running"
    }


@app.get("/patients/count")
def patient_count():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")
    count = cursor.fetchone()[0]

    connection.close()

    return {
        "patient_count": count
    }


@app.get("/patients/conditions")
def patients_by_condition():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT [Medical Condition], COUNT(*) AS patient_count
        FROM patients
        GROUP BY [Medical Condition]
        ORDER BY patient_count DESC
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


@app.get("/patients/admission-types")
def patients_by_admission_type():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT [Admission Type], COUNT(*) AS patient_count
        FROM patients
        GROUP BY [Admission Type]
        ORDER BY patient_count DESC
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


@app.get("/patients/gender")
def patients_by_gender():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT Gender, COUNT(*) AS patient_count
        FROM patients
        GROUP BY Gender
        ORDER BY patient_count DESC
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


@app.get("/patients/insurance")
def patients_by_insurance():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT [Insurance Provider], COUNT(*) AS patient_count
        FROM patients
        GROUP BY [Insurance Provider]
        ORDER BY patient_count DESC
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

    row = cursor.fetchone()

    connection.close()

    return {
        "average_billing": row[0],
        "minimum_billing": row[1],
        "maximum_billing": row[2]
    }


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

    row = cursor.fetchone()

    connection.close()

    return {
        "average_stay": row[0],
        "minimum_stay": row[1],
        "maximum_stay": row[2]
    }