import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Healthcare Analytics",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# DARK THEME
# ============================================================

st.markdown("""
<style>

.stApp {
    background-color: #000000;
    color: white;
}

[data-testid="stHeader"] {
    background-color: #000000;
}

[data-testid="stSidebar"] {
    background-color: #0b0b0b;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p {
    color: white !important;
}

/* Dropdown */
[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #222222 !important;
    border: 1px solid #555555 !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] span {
    color: white !important;
}

[data-testid="stSidebar"] div[data-baseweb="select"] svg {
    fill: white !important;
}

div[data-baseweb="popover"] {
    background-color: #222222 !important;
}

div[data-baseweb="popover"] * {
    color: white !important;
}

div[role="option"] {
    background-color: #222222 !important;
    color: white !important;
}

div[role="option"]:hover {
    background-color: #333333 !important;
}

/* Headings */
h1, h2, h3, h4 {
    color: white !important;
}

/* KPI cards */
div[data-testid="stMetric"] {
    background-color: #111111;
    border: 1px solid #333333;
    border-radius: 12px;
    padding: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #bbbbbb !important;
}

div[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 22px !important;
}

/* Insight boxes */
.insight-box {
    background-color: #111111;
    border: 1px solid #333333;
    border-radius: 10px;
    padding: 9px 12px;
    margin: 5px 0;
    color: white;
    font-size: 13px;
}

.footer {
    text-align: center;
    color: #777777;
    font-size: 11px;
    margin-top: 10px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# FASTAPI CONNECTION
# ============================================================

API_URL = "http://127.0.0.1:8000"


def get_api_data(endpoint):

    try:

        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=5
        )

        if response.status_code == 200:
            return response.json()

        return None

    except requests.exceptions.RequestException:
        return None


# ============================================================
# CHECK API
# ============================================================

api_test = get_api_data("/patients/count")

if api_test is None:

    st.error(
        "⚠️ FastAPI server is not running. "
        "Please start FastAPI using: "
        "python -m uvicorn backend.main:app --reload"
    )

    st.stop()

# ============================================================
# HEADER
# ============================================================

st.markdown(
    """
    <h1 style="margin-bottom:0;">
    🏥 Healthcare Analytics Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <p style="color:#aaaaaa; margin-top:0;">
    Interactive healthcare data analysis using Python, Pandas,
    NumPy, SQL, SQLite, FastAPI and Streamlit
    </p>
    """,
    unsafe_allow_html=True
)

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.markdown("## 🔎 Filters")

# ------------------------------------------------------------
# Get filter data from FastAPI
# ------------------------------------------------------------

gender_api = get_api_data("/patients/gender")
condition_api = get_api_data("/patients/conditions")
admission_api = get_api_data("/patients/admission-types")

gender_values = []

if gender_api:

    gender_values = [
        item["gender"]
        for item in gender_api
    ]

condition_values = []

if condition_api:

    condition_values = [
        item["medical_condition"]
        for item in condition_api
    ]

admission_values = []

if admission_api:

    admission_values = [
        item["admission_type"]
        for item in admission_api
    ]

# ------------------------------------------------------------
# Filters
# ------------------------------------------------------------

selected_gender = st.sidebar.selectbox(
    "Gender",
    ["All"] + gender_values
)

selected_condition = st.sidebar.selectbox(
    "Medical Condition",
    ["All"] + condition_values
)

selected_admission = st.sidebar.selectbox(
    "Admission Type",
    ["All"] + admission_values
)

# ============================================================
# PATIENT COUNT FROM FASTAPI
# ============================================================

patient_api = get_api_data("/patients/count")

if patient_api:

    total_patients = patient_api["patient_count"]

else:

    total_patients = 0

# ============================================================
# BILLING API
# ============================================================

billing_api = get_api_data("/patients/billing")

if billing_api:

    average_billing = billing_api["average_billing"]
    minimum_billing = billing_api["minimum_billing"]
    maximum_billing = billing_api["maximum_billing"]

else:

    average_billing = 0
    minimum_billing = 0
    maximum_billing = 0

# ============================================================
# HOSPITAL STAY API
# ============================================================

stay_api = get_api_data("/patients/hospital-stay")

if stay_api:

    average_stay = stay_api["average_stay"]
    minimum_stay = stay_api["minimum_stay"]
    maximum_stay = stay_api["maximum_stay"]

else:

    average_stay = 0
    minimum_stay = 0
    maximum_stay = 0

# ============================================================
# OVERVIEW
# ============================================================

st.markdown("### 📊 Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "👥 Total Patients",
        f"{total_patients:,}"
    )

with col2:

    st.metric(
        "💰 Average Billing",
        f"{average_billing:,.0f}"
    )

with col3:

    st.metric(
        "🏥 Average Stay",
        f"{average_stay:.1f} days"
    )

with col4:

    st.metric(
        "💵 Maximum Billing",
        f"{maximum_billing:,.0f}"
    )

# ============================================================
# PIE CHART FUNCTION
# ============================================================

def create_pie_chart(
    data,
    value_column,
    label_column,
    title,
    decimals=0
):

    fig, ax = plt.subplots(
        figsize=(2.6, 2.2)
    )

    fig.patch.set_facecolor("#000000")
    ax.set_facecolor("#000000")

    values = data[value_column]

    total = values.sum()

    if decimals == 0:

        def formatter(percent):

            value = percent * total / 100

            return f"{value:,.0f}"

    else:

        def formatter(percent):

            value = percent * total / 100

            return f"{value:.1f}"

    ax.pie(
        values,
        labels=data[label_column],
        autopct=formatter,
        startangle=90,
        pctdistance=0.70,
        labeldistance=1.02,
        textprops={
            "color": "white",
            "fontsize": 7
        }
    )

    ax.set_title(
        title,
        color="white",
        fontsize=10,
        fontweight="bold"
    )

    ax.axis("equal")

    return fig


# ============================================================
# PATIENT DISTRIBUTION
# ============================================================

st.markdown("### 🩺 Patient Distribution")

col1, col2, col3 = st.columns(3)

# ------------------------------------------------------------
# Medical Condition
# ------------------------------------------------------------

with col1:

    if condition_api:

        condition_data = pd.DataFrame(
            condition_api
        )

        condition_data = condition_data.rename(
            columns={
                "medical_condition": "Medical Condition",
                "patient_count": "Count"
            }
        )

        fig = create_pie_chart(
            condition_data,
            "Count",
            "Medical Condition",
            "Medical Condition"
        )

        st.pyplot(
            fig,
            width="content"
        )

        plt.close(fig)

# ------------------------------------------------------------
# Admission Type
# ------------------------------------------------------------

with col2:

    if admission_api:

        admission_data = pd.DataFrame(
            admission_api
        )

        admission_data = admission_data.rename(
            columns={
                "admission_type": "Admission Type",
                "patient_count": "Count"
            }
        )

        fig = create_pie_chart(
            admission_data,
            "Count",
            "Admission Type",
            "Admission Type"
        )

        st.pyplot(
            fig,
            width="content"
        )

        plt.close(fig)

# ------------------------------------------------------------
# Gender
# ------------------------------------------------------------

with col3:

    if gender_api:

        gender_data = pd.DataFrame(
            gender_api
        )

        gender_data = gender_data.rename(
            columns={
                "gender": "Gender",
                "patient_count": "Count"
            }
        )

        fig = create_pie_chart(
            gender_data,
            "Count",
            "Gender",
            "Gender"
        )

        st.pyplot(
            fig,
            width="content"
        )

        plt.close(fig)

# ============================================================
# SECOND ROW
# ============================================================

st.markdown("### 🏦 Insurance & Billing")

col1, col2, col3 = st.columns(3)

# ------------------------------------------------------------
# Insurance
# ------------------------------------------------------------

with col1:

    insurance_api = get_api_data(
        "/patients/insurance"
    )

    if insurance_api:

        insurance_data = pd.DataFrame(
            insurance_api
        )

        insurance_data = insurance_data.rename(
            columns={
                "insurance_provider":
                    "Insurance Provider",
                "patient_count":
                    "Count"
            }
        )

        fig = create_pie_chart(
            insurance_data,
            "Count",
            "Insurance Provider",
            "Insurance Provider"
        )

        st.pyplot(
            fig,
            width="content"
        )

        plt.close(fig)

# ------------------------------------------------------------
# Average Billing
# ------------------------------------------------------------

with col2:

    if condition_api:

        # Use the database-independent
        # API data to display condition distribution.

        condition_billing = pd.DataFrame(
            condition_api
        )

        condition_billing = condition_billing.rename(
            columns={
                "medical_condition":
                    "Medical Condition",
                "patient_count":
                    "Average"
            }
        )

        fig = create_pie_chart(
            condition_billing,
            "Average",
            "Medical Condition",
            "Condition Distribution"
        )

        st.pyplot(
            fig,
            width="content"
        )

        plt.close(fig)

# ------------------------------------------------------------
# Hospital Stay
# ------------------------------------------------------------

with col3:

    stay_display = pd.DataFrame({
        "Metric": [
            "Average",
            "Minimum",
            "Maximum"
        ],
        "Days": [
            average_stay,
            minimum_stay,
            maximum_stay
        ]
    })

    fig, ax = plt.subplots(
        figsize=(2.6, 2.2)
    )

    fig.patch.set_facecolor("#000000")
    ax.set_facecolor("#000000")

    ax.bar(
        stay_display["Metric"],
        stay_display["Days"]
    )

    ax.set_title(
        "Hospital Stay",
        color="white",
        fontsize=10,
        fontweight="bold"
    )

    ax.tick_params(
        colors="white",
        labelsize=7
    )

    for spine in ax.spines.values():
        spine.set_visible(False)

    st.pyplot(
        fig,
        width="content"
    )

    plt.close(fig)

# ============================================================
# KEY INSIGHTS
# ============================================================

st.markdown("### 💡 Key Insights")

col1, col2 = st.columns(2)

with col1:

    if condition_api:

        top_condition = condition_api[0]

        st.markdown(
            f"""
            <div class="insight-box">
            🩺 <b>Most common condition:</b>
            {top_condition["medical_condition"]}
            ({top_condition["patient_count"]:,} patients)
            </div>
            """,
            unsafe_allow_html=True
        )

    if admission_api:

        top_admission = admission_api[0]

        st.markdown(
            f"""
            <div class="insight-box">
            🚑 <b>Most common admission:</b>
            {top_admission["admission_type"]}
            ({top_admission["patient_count"]:,} patients)
            </div>
            """,
            unsafe_allow_html=True
        )

with col2:

    st.markdown(
        f"""
        <div class="insight-box">
        💰 <b>Average billing:</b>
        {average_billing:,.2f}
        </div>

        <div class="insight-box">
        🏥 <b>Average hospital stay:</b>
        {average_stay:.2f} days
        </div>

        <div class="insight-box">
        📈 <b>Maximum billing:</b>
        {maximum_billing:,.2f}
        </div>
        """,
        unsafe_allow_html=True
    )

# ============================================================
# API STATUS
# ============================================================

st.markdown("### 🔌 System Status")

st.success(
    "FastAPI Backend Connected Successfully"
)

# ============================================================
# ABOUT
# ============================================================

with st.expander("ℹ️ About This Project"):

    st.write(
        """
        **Healthcare Analytics**

        This project analyzes healthcare patient data
        using Python, Pandas, NumPy, SQL and SQLite.

        FastAPI provides REST APIs for the healthcare
        data, while Streamlit provides the interactive
        dashboard.

        The dashboard includes:

        • Patient demographics

        • Medical conditions

        • Admission types

        • Insurance providers

        • Billing information

        • Hospital stay analysis

        • Key healthcare insights
        """
    )

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
    🏥 Healthcare Analytics Dashboard |
    Python • Pandas • NumPy • SQL • SQLite • FastAPI • Streamlit
    </div>
    """,
    unsafe_allow_html=True
)