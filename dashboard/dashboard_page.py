import streamlit as st
import pandas as pd
import requests
import plotly.express as px


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    page_icon="🏥",
    layout="wide"
)


# ============================================================
# DATA PATH
# ============================================================

DATA_PATH = "data/healthcare_cleaned.csv"

API_URL = "http://127.0.0.1:8000"


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


df = load_data()


# ============================================================
# FASTAPI CONNECTION CHECK
# ============================================================

api_status = False

try:
    response = requests.get(
        f"{API_URL}/patients/count",
        timeout=3
    )

    if response.status_code == 200:
        api_status = True

except:
    api_status = False


# ============================================================
# TITLE
# ============================================================

st.title("🏥 Healthcare Analytics Dashboard")

st.markdown(
    """
    ### Welcome to the Healthcare Analytics Dashboard

    This dashboard provides an interactive analysis of healthcare
    data using Python, Pandas, SQL, SQLite, FastAPI and Streamlit.
    Use the filters below to explore patient information,
    billing, hospital stay and healthcare patterns.
    """
)


# ============================================================
# API STATUS
# ============================================================

if api_status:
    st.success("FastAPI Backend Connected Successfully")
else:
    st.warning(
        "FastAPI Backend is not connected. "
        "Dashboard analysis is still available."
    )


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.header("🔍 Filters")

# Medical Condition
medical_conditions = sorted(
    df["Medical Condition"].dropna().unique()
)

selected_condition = st.sidebar.multiselect(
    "Medical Condition",
    medical_conditions,
    default=medical_conditions
)


# Gender
genders = sorted(
    df["Gender"].dropna().unique()
)

selected_gender = st.sidebar.multiselect(
    "Gender",
    genders,
    default=genders
)


# Admission Type
admission_types = sorted(
    df["Admission Type"].dropna().unique()
)

selected_admission = st.sidebar.multiselect(
    "Admission Type",
    admission_types,
    default=admission_types
)


# Insurance Provider
insurance_providers = sorted(
    df["Insurance Provider"].dropna().unique()
)

selected_insurance = st.sidebar.multiselect(
    "Insurance Provider",
    insurance_providers,
    default=insurance_providers
)


# ============================================================
# APPLY FILTERS
# ============================================================

filtered_df = df[
    df["Medical Condition"].isin(selected_condition)
    & df["Gender"].isin(selected_gender)
    & df["Admission Type"].isin(selected_admission)
    & df["Insurance Provider"].isin(selected_insurance)
].copy()


# ============================================================
# SESSION STATE
# ============================================================

st.session_state.filtered_data = filtered_df


# ============================================================
# CALCULATE HOSPITAL STAY
# ============================================================

if (
    "Date of Admission" in filtered_df.columns
    and "Discharge Date" in filtered_df.columns
):

    admission_dates = pd.to_datetime(
        filtered_df["Date of Admission"],
        errors="coerce"
    )

    discharge_dates = pd.to_datetime(
        filtered_df["Discharge Date"],
        errors="coerce"
    )

    filtered_df["Hospital Stay"] = (
        discharge_dates - admission_dates
    ).dt.days


# ============================================================
# KPI CALCULATIONS
# ============================================================

total_patients = len(filtered_df)

if "Billing Amount" in filtered_df.columns:
    average_billing = filtered_df["Billing Amount"].mean()
    max_billing = filtered_df["Billing Amount"].max()
else:
    average_billing = 0
    max_billing = 0


if "Hospital Stay" in filtered_df.columns:
    average_stay = filtered_df["Hospital Stay"].mean()
else:
    average_stay = 0


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "👥 Total Patients",
        f"{total_patients:,}"
    )

with col2:
    st.metric(
        "💰 Average Billing",
        f"{average_billing:,.2f}"
    )

with col3:
    st.metric(
        "🏥 Average Hospital Stay",
        f"{average_stay:.2f} days"
    )

with col4:
    st.metric(
        "💵 Maximum Billing",
        f"{max_billing:,.2f}"
    )


# ============================================================
# MODIFIED VISUALIZATIONS
# ============================================================

st.markdown("---")
st.markdown("## 📊 Healthcare Visualizations")

viz_df = filtered_df.copy()


# ============================================================
# CREATE AGE GROUP
# ============================================================

if "Age Group" not in viz_df.columns and "Age" in viz_df.columns:

    viz_df["Age Group"] = pd.cut(
        viz_df["Age"],
        bins=[0, 18, 35, 60, 100],
        labels=[
            "Children",
            "Young Adults",
            "Adults",
            "Senior Adults"
        ],
        include_lowest=True
    )


# ============================================================
# CREATE HOSPITAL STAY
# ============================================================

if "Hospital Stay" not in viz_df.columns:

    if (
        "Date of Admission" in viz_df.columns
        and "Discharge Date" in viz_df.columns
    ):

        admission_dates = pd.to_datetime(
            viz_df["Date of Admission"],
            errors="coerce"
        )

        discharge_dates = pd.to_datetime(
            viz_df["Discharge Date"],
            errors="coerce"
        )

        viz_df["Hospital Stay"] = (
            discharge_dates - admission_dates
        ).dt.days


# ============================================================
# 1. MEDICAL CONDITION
# ============================================================

st.markdown("### 🩺 Medical Condition")

if "Medical Condition" in viz_df.columns:

    condition_data = (
        viz_df["Medical Condition"]
        .value_counts()
        .sort_values()
        .reset_index()
    )

    condition_data.columns = [
        "Medical Condition",
        "Patients"
    ]

    fig1 = px.bar(
        condition_data,
        x="Patients",
        y="Medical Condition",
        orientation="h",
        title="Patients by Medical Condition",
        labels={
            "Patients": "Number of Patients",
            "Medical Condition": "Medical Condition"
        }
    )

    fig1.update_layout(
        height=450,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig1,
        width="stretch"
    )


# ============================================================
# 2. ADMISSION TYPE - DONUT CHART
# ============================================================

st.markdown("### 🚑 Admission Type")

if "Admission Type" in viz_df.columns:

    admission_data = (
        viz_df["Admission Type"]
        .value_counts()
        .reset_index()
    )

    admission_data.columns = [
        "Admission Type",
        "Patients"
    ]

    fig2 = px.pie(
        admission_data,
        values="Patients",
        names="Admission Type",
        hole=0.55,
        title="Admission Type Distribution"
    )

    fig2.update_layout(
        height=450,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig2,
        width="stretch"
    )


# ============================================================
# 3. AGE GROUP
# ============================================================

st.markdown("### 👥 Age Group")

if "Age Group" in viz_df.columns:

    age_data = (
        viz_df["Age Group"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    age_data.columns = [
        "Age Group",
        "Patients"
    ]

    fig3 = px.bar(
        age_data,
        x="Age Group",
        y="Patients",
        title="Patients by Age Group",
        labels={
            "Age Group": "Age Group",
            "Patients": "Number of Patients"
        }
    )

    fig3.update_layout(
        height=450,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig3,
        width="stretch"
    )


# ============================================================
# 4. BILLING AMOUNT BY MEDICAL CONDITION - BOX PLOT
# ============================================================

st.markdown("### 💰 Billing Amount by Medical Condition")

if (
    "Medical Condition" in viz_df.columns
    and "Billing Amount" in viz_df.columns
):

    billing_data = viz_df[
        [
            "Medical Condition",
            "Billing Amount"
        ]
    ].dropna()

    fig4 = px.box(
        billing_data,
        x="Medical Condition",
        y="Billing Amount",
        title="Billing Amount by Medical Condition",
        labels={
            "Medical Condition": "Medical Condition",
            "Billing Amount": "Billing Amount"
        },
        points=False
    )

    fig4.update_layout(
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig4,
        width="stretch"
    )


# ============================================================
# 5. HOSPITAL STAY BY MEDICAL CONDITION - BOX PLOT
# ============================================================

st.markdown("### 🏥 Hospital Stay by Medical Condition")

if (
    "Medical Condition" in viz_df.columns
    and "Hospital Stay" in viz_df.columns
):

    stay_data = viz_df[
        [
            "Medical Condition",
            "Hospital Stay"
        ]
    ].dropna()

    fig5 = px.box(
        stay_data,
        x="Medical Condition",
        y="Hospital Stay",
        title="Hospital Stay by Medical Condition",
        labels={
            "Medical Condition": "Medical Condition",
            "Hospital Stay": "Hospital Stay (Days)"
        },
        points=False
    )

    fig5.update_layout(
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig5,
        width="stretch"
    )


# ============================================================
# 6. INSURANCE PROVIDER
# ============================================================

st.markdown("### 🏦 Insurance Provider")

if "Insurance Provider" in viz_df.columns:

    insurance_data = (
        viz_df["Insurance Provider"]
        .value_counts()
        .sort_values()
        .reset_index()
    )

    insurance_data.columns = [
        "Insurance Provider",
        "Patients"
    ]

    fig6 = px.bar(
        insurance_data,
        x="Patients",
        y="Insurance Provider",
        orientation="h",
        title="Patients by Insurance Provider",
        labels={
            "Patients": "Number of Patients",
            "Insurance Provider": "Insurance Provider"
        }
    )

    fig6.update_layout(
        height=450,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig6,
        width="stretch"
    )


# ============================================================
# 7. CORRELATION HEATMAP
# ============================================================

st.markdown("### 🔥 Correlation Heatmap")

correlation_columns = [
    "Age",
    "Billing Amount",
    "Hospital Stay"
]

available_correlation_columns = [
    column
    for column in correlation_columns
    if column in viz_df.columns
]

if len(available_correlation_columns) >= 2:

    correlation = viz_df[
        available_correlation_columns
    ].corr()

    fig7 = px.imshow(
        correlation,
        text_auto=".2f",
        aspect="auto",
        title="Correlation Between Healthcare Variables",
        labels={
            "x": "Healthcare Variables",
            "y": "Healthcare Variables",
            "color": "Correlation"
        }
    )

    fig7.update_layout(
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    st.plotly_chart(
        fig7,
        width="stretch"
    )


# ============================================================
# PATIENT TABLE
# ============================================================

st.markdown("---")
st.markdown("## 👤 Patient Data")

st.dataframe(
    filtered_df,
    width="stretch",
    height=400
)


# ============================================================
# KEY INSIGHTS
# ============================================================

st.markdown("---")
st.markdown("## 💡 Key Insights")

if not filtered_df.empty:

    most_common_condition = (
        filtered_df["Medical Condition"]
        .value_counts()
        .idxmax()
    )

    most_common_admission = (
        filtered_df["Admission Type"]
        .value_counts()
        .idxmax()
    )

    most_common_insurance = (
        filtered_df["Insurance Provider"]
        .value_counts()
        .idxmax()
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            f"🩺 Most Common Medical Condition: "
            f"**{most_common_condition}**"
        )

    with col2:
        st.info(
            f"🚑 Most Common Admission Type: "
            f"**{most_common_admission}**"
        )

    with col3:
        st.info(
            f"🏦 Most Common Insurance Provider: "
            f"**{most_common_insurance}**"
        )


# ============================================================
# DOWNLOAD FILTERED DATA
# ============================================================

st.markdown("---")
st.markdown("## 📥 Download Filtered Data")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered CSV",
    data=csv_data,
    file_name="filtered_healthcare_data.csv",
    mime="text/csv"
)


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;">
        <p>
        <b>Healthcare Analytics Dashboard</b>
        </p>
        <p>
        Developed using
        SQL • SQLite • Python • Pandas • NumPy • FastAPI • Streamlit • Plotly
        </p>
    </div>
    """,
    unsafe_allow_html=True
)