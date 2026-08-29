# Healthcare Analytics

## 1. Project Aim

The aim of this project is to analyze healthcare data using SQL and Python to understand patient conditions, admission patterns, billing, hospital stays, and insurance information. The project helps identify useful patterns and generate data-driven insights for better healthcare decision-making.

## 2. Project Objectives

- Load and understand a real-world healthcare dataset.
- Clean and preprocess the data using Pandas and NumPy.
- Store and analyze the data using SQL.
- Perform exploratory data analysis (EDA).
- Create meaningful visualizations using Matplotlib.
- Identify important healthcare patterns and trends.
- Generate business insights and recommendations.

## 3. Dataset Description

The healthcare dataset contains patient information such as:

- Name
- Age
- Gender
- Blood Type
- Medical Condition
- Date of Admission
- Doctor
- Hospital
- Insurance Provider
- Billing Amount
- Room Number
- Admission Type
- Discharge Date
- Medication
- Test Results

The original dataset contained 55,500 rows and 15 columns.

## 4. Data Loading

The dataset was loaded using Python and Pandas.

The file `01_load_dataset.py` was used to:

- Load the CSV dataset.
- Display the first five records.
- Check the number of rows and columns.
- Display column names.
- Check data types.
- Check missing values.
- Generate numerical statistics.

## 5. Data Preprocessing / Cleaning

The healthcare data was cleaned before performing analysis.

The following steps were performed:

- Checked for missing values.
- Checked for duplicate records.
- Identified 108 negative billing records.
- Removed the invalid billing records.
- Removed duplicate records.
- Converted admission and discharge dates into datetime format.
- Calculated hospital stay in days.
- Created age groups: Child, Young Adult, Middle Aged, and Senior.

### Cleaning Results

- Original records: 55,500
- Negative billing records: 108
- Records after removing invalid billing: 55,392
- Final cleaned records: 54,860

## 6. Data Analysis / EDA

The file `02_data_analysis.py` was used to perform exploratory data analysis using Pandas.

The following analyses were performed:

### 6.1 Patients by Medical Condition

Arthritis has the highest number of patients with 9,207 records.

### 6.2 Patients by Admission Type

Elective admissions are the highest with 18,437 patients.

### 6.3 Patients by Age Group

Senior patients are the largest group with 20,908 patients.

### 6.4 Average Billing by Medical Condition

Obesity has the highest average billing amount at approximately 25,859.

### 6.5 Average Hospital Stay by Medical Condition

Asthma has the highest average hospital stay at approximately 15.68 days.

### 6.6 Patients by Insurance Provider

Cigna has the highest number of patients with 11,115 records.

## 7. Data Visualization

The file `03_visualization.py` was used to create visualizations using Matplotlib.

Six visualizations were created:

1. Patients by Medical Condition
2. Patients by Admission Type
3. Patients by Age Group
4. Average Billing by Medical Condition
5. Average Hospital Stay by Medical Condition
6. Patients by Insurance Provider

The file `04_visualization_summary.py` was also created to display all six visualizations together in a single 2 × 3 layout.

The combined visualization is saved as:

`data/visualizations/all_visualizations.png`

## 8. Data Insights and Recommendations

### Insight 1: Senior patients are the largest age group

Senior patients are the largest age group with 20,908 patients.

**Recommendation:** Hospitals can plan resources and services according to the needs of senior patients.

### Insight 2: Arthritis has the highest number of patients

Arthritis has the highest number of patients with 9,207 records.

**Recommendation:** Hospitals can ensure sufficient resources and treatment facilities for arthritis patients.

### Insight 3: Obesity has the highest average billing

Obesity has the highest average billing amount at approximately 25,859.

**Recommendation:** Healthcare providers can study the reasons for higher treatment costs and promote preventive healthcare programs.

### Insight 4: Asthma has the highest average hospital stay

Asthma has the highest average hospital stay at approximately 15.68 days.

**Recommendation:** Hospitals can analyze asthma treatment and recovery processes to improve patient care.

### Insight 5: Elective admissions are the most common

Elective admissions are the most common admission type with 18,437 patients.

**Recommendation:** Hospitals can plan staff, rooms, and other resources according to elective admission demand.

### Insight 6: Cigna has the highest number of patients

Cigna has the highest number of patients with 11,115 records.

**Recommendation:** Hospitals can maintain efficient coordination with major insurance providers.

## 9. SQL Database

The cleaned healthcare dataset was stored in a SQLite database.

The file `05_create_database.py` was used to create the database.

Database location:

`data/database/healthcare.db`

The main table created is:

`patients`

The cleaned dataset contains 54,860 records.

## 10. SQL Operations

### 10.1 Basic SQL Operations

The file `06_basic_queries.py` demonstrates:

- SELECT
- WHERE
- ORDER BY

These operations were used to retrieve, filter, and sort patient information.

### 10.2 Aggregate Functions, GROUP BY and HAVING

The file `07_groupby_queries.py` demonstrates:

- COUNT()
- AVG()
- GROUP BY
- HAVING

These operations were used to summarize patient counts and average billing amounts.

### 10.3 JOIN

The file `08_join_query.py` demonstrates SQL JOIN.

An additional `insurance_providers` table was created and joined with the `patients` table using the insurance provider name.

### 10.4 Subquery

The file `09_subquery.py` uses a subquery to calculate the overall average billing amount and identify patients whose billing is above the average.

### 10.5 CTE

The file `10_cte_query.py` uses a Common Table Expression (CTE) to calculate average billing by medical condition and filter the results.

### 10.6 Window Functions

The file `11_window_functions.py` demonstrates:

- ROW_NUMBER()
- RANK()
- DENSE_RANK()

These functions were used to rank patients according to their billing amount.

## 11. SQL Results Export to Python

The file `12_sql_to_python.py` was used to execute a SQL query and import the result into Python using Pandas.

The SQL result was also saved as:

`data/sql_analysis_result.csv`

This demonstrates the connection between SQL analysis and Python analysis.

## 12. Pandas and NumPy

Pandas was used throughout the project for:

- Loading the dataset
- Data cleaning
- Data transformation
- Data analysis
- Reading SQL results

NumPy was explicitly used in `13_numpy_analysis.py` for numerical calculations such as:

- Mean
- Median
- Minimum
- Maximum
- Standard deviation

## 13. Tools and Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SQLite
- SQL
- VS Code

## 14. Conclusion

This project analyzed a real-world healthcare dataset using both SQL and Python.

The data was first loaded and cleaned, followed by exploratory data analysis and visualization. SQL was then used for database management and advanced data analysis. Finally, the SQL results were exported to Python for further analysis.

The project helped identify important patterns related to medical conditions, patient age groups, admission types, billing amounts, hospital stays, and insurance providers.

These insights and recommendations can help healthcare organizations make better data-driven decisions.