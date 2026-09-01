import streamlit as st
import pandas as pd


# ============================================================
# PAGE CONFIG
# ============================================================



# ============================================================
# CSS
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #07111f;
    }

    h1, h2, h3 {
        color: white !important;
    }

    p {
        color: #d5dfeb;
    }

    [data-testid="stMetric"] {
        background-color: #10233c;
        border: 1px solid #294867;
        padding: 18px;
        border-radius: 14px;
    }

    [data-testid="stMetricLabel"] {
        color: #9aacc0 !important;
    }

    [data-testid="stMetricValue"] {
        color: white !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# LOAD DATA
# ============================================================

DATA_PATH = "data/healthcare_cleaned.csv"

try:

    df = pd.read_csv(DATA_PATH)

except Exception as e:

    st.error("Unable to load healthcare dataset.")

    st.write(e)

    st.stop()


# ============================================================
# TITLE
# ============================================================

st.title("👥 Patient Analytics")

st.write(
    "Explore patient demographics, medical conditions, "
    "admissions and billing information."
)


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📊 Patient Overview")


total_patients = len(df)


if "Age" in df.columns:

    average_age = df["Age"].mean()

else:

    average_age = 0


if "Gender" in df.columns:

    gender_count = df["Gender"].nunique()

else:

    gender_count = 0


if "Medical Condition" in df.columns:

    condition_count = df["Medical Condition"].nunique()

else:

    condition_count = 0


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.metric(
        "👥 Total Patients",
        f"{total_patients:,}"
    )


with kpi2:

    st.metric(
        "🎂 Average Age",
        f"{average_age:.1f}"
    )


with kpi3:

    st.metric(
        "⚧️ Gender Groups",
        f"{gender_count}"
    )


with kpi4:

    st.metric(
        "🩺 Medical Conditions",
        f"{condition_count}"
    )


# ============================================================
# FILTER
# ============================================================

st.markdown("## 🔎 Patient Search")


search = st.text_input(
    "Search patient by name",
    placeholder="Enter patient name..."
)


filtered_df = df.copy()


if search:

    if "Name" in filtered_df.columns:

        filtered_df = filtered_df[
            filtered_df["Name"]
            .astype(str)
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]


# ============================================================
# PATIENT TABLE
# ============================================================

st.markdown("## 👥 Patient Records")


display_columns = [
    "Name",
    "Age",
    "Gender",
    "Blood Type",
    "Medical Condition",
    "Admission Type",
    "Insurance Provider",
    "Billing Amount"
]


available_columns = [
    column
    for column in display_columns
    if column in filtered_df.columns
]


if len(filtered_df) > 0:

    st.dataframe(
        filtered_df[available_columns],
        width="stretch",
        height=450,
        hide_index=True
    )

    st.caption(
        f"Showing {len(filtered_df):,} patient records"
    )

else:

    st.warning(
        "No patients found."
    )


# ============================================================
# AGE DISTRIBUTION
# ============================================================

st.markdown("## 🎂 Age Distribution")


if "Age" in filtered_df.columns:

    age_data = (
        filtered_df["Age"]
        .value_counts()
        .sort_index()
    )

    st.bar_chart(
        age_data,
        width="stretch"
    )


# ============================================================
# GENDER DISTRIBUTION
# ============================================================

st.markdown("## 👥 Gender Distribution")


if "Gender" in filtered_df.columns:

    gender_data = (
        filtered_df["Gender"]
        .value_counts()
    )

    st.bar_chart(
        gender_data,
        width="stretch"
    )


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export")


csv_data = filtered_df.to_csv(
    index=False
)


st.download_button(
    label="📥 Download Patient Data",
    data=csv_data,
    file_name="patient_data.csv",
    mime="text/csv",
    width="stretch"
)