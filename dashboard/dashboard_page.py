import streamlit as st
import pandas as pd
import requests
import plotly.express as px


# ============================================================
# LOAD DATASET
# ============================================================

DATA_PATH = "data/healthcare_cleaned.csv"

try:
    df = pd.read_csv(DATA_PATH)

except Exception as e:
    st.error("Unable to load healthcare dataset.")
    st.write(e)
    st.stop()


# ============================================================
# FASTAPI CONNECTION
# ============================================================

API_URL = "http://127.0.0.1:8000"

fastapi_connected = False

try:
    response = requests.get(
        API_URL + "/patients/count",
        timeout=3
    )

    if response.status_code == 200:
        fastapi_connected = True

except Exception:
    fastapi_connected = False


# ============================================================
# MAIN HEADER
# ============================================================

st.title("Healthcare Analytics Dashboard")

st.write(
    "Interactive healthcare data insights and patient analytics"
)


# ============================================================
# WELCOME
# ============================================================

st.markdown("## 👋 Welcome to Healthcare Analytics")

st.write(
    "Monitor patients, medical conditions, admissions, "
    "billing and hospital stay information from one "
    "interactive dashboard."
)


# ============================================================
# API STATUS
# ============================================================

if fastapi_connected:

    st.success(
        "🟢 FastAPI connected successfully"
    )

else:

    st.warning(
        "🟡 FastAPI is not currently available. "
        "Dashboard is using the local dataset."
    )


# ============================================================
# PATIENT FILTERS
# ============================================================

st.markdown("## 🔎 Patient Filters")

with st.form("patient_filters"):

    filter_col1, filter_col2 = st.columns(2)

    filter_col3, filter_col4 = st.columns(2)


    # --------------------------------------------------------
    # MEDICAL CONDITION
    # --------------------------------------------------------

    with filter_col1:

        condition_options = ["All"]

        if "Medical Condition" in df.columns:

            condition_options += sorted(
                df["Medical Condition"]
                .dropna()
                .unique()
                .tolist()
            )

        condition_filter = st.selectbox(
            "🩺 Medical Condition",
            condition_options
        )


    # --------------------------------------------------------
    # GENDER
    # --------------------------------------------------------

    with filter_col2:

        gender_options = ["All"]

        if "Gender" in df.columns:

            gender_options += sorted(
                df["Gender"]
                .dropna()
                .unique()
                .tolist()
            )

        gender_filter = st.selectbox(
            "👥 Gender",
            gender_options
        )


    # --------------------------------------------------------
    # ADMISSION TYPE
    # --------------------------------------------------------

    with filter_col3:

        admission_options = ["All"]

        if "Admission Type" in df.columns:

            admission_options += sorted(
                df["Admission Type"]
                .dropna()
                .unique()
                .tolist()
            )

        admission_filter = st.selectbox(
            "🚑 Admission Type",
            admission_options
        )


    # --------------------------------------------------------
    # INSURANCE PROVIDER
    # --------------------------------------------------------

    with filter_col4:

        insurance_options = ["All"]

        if "Insurance Provider" in df.columns:

            insurance_options += sorted(
                df["Insurance Provider"]
                .dropna()
                .unique()
                .tolist()
            )

        insurance_filter = st.selectbox(
            "🏦 Insurance Provider",
            insurance_options
        )


    # --------------------------------------------------------
    # APPLY FILTER
    # --------------------------------------------------------

    apply_filter = st.form_submit_button(
        "🔎 Apply Filters",
        width="stretch"
    )


# ============================================================
# FILTER DATA
# ============================================================

if "filtered_data" not in st.session_state:

    st.session_state.filtered_data = df.copy()


if apply_filter:

    filtered = df.copy()


    if condition_filter != "All":

        filtered = filtered[
            filtered["Medical Condition"]
            == condition_filter
        ]


    if gender_filter != "All":

        filtered = filtered[
            filtered["Gender"]
            == gender_filter
        ]


    if admission_filter != "All":

        filtered = filtered[
            filtered["Admission Type"]
            == admission_filter
        ]


    if insurance_filter != "All":

        filtered = filtered[
            filtered["Insurance Provider"]
            == insurance_filter
        ]


    st.session_state.filtered_data = filtered


filtered_df = st.session_state.filtered_data


# ============================================================
# CALCULATE KPIs
# ============================================================

total_patients = len(filtered_df)


if "Billing Amount" in filtered_df.columns:

    average_billing = (
        filtered_df["Billing Amount"]
        .mean()
    )

    max_billing = (
        filtered_df["Billing Amount"]
        .max()
    )

else:

    average_billing = 0

    max_billing = 0


# ============================================================
# AVERAGE HOSPITAL STAY
# ============================================================

average_stay = 0


if (
    "Date of Admission" in filtered_df.columns
    and
    "Discharge Date" in filtered_df.columns
):

    admission_dates = pd.to_datetime(
        filtered_df["Date of Admission"],
        errors="coerce"
    )

    discharge_dates = pd.to_datetime(
        filtered_df["Discharge Date"],
        errors="coerce"
    )

    stay_days = (
        discharge_dates - admission_dates
    ).dt.days

    average_stay = stay_days.mean()


    if pd.isna(average_stay):

        average_stay = 0


# ============================================================
# KEY PERFORMANCE INDICATORS
# ============================================================

st.markdown("## 📊 Key Performance Indicators")


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.metric(
        label="👥 Total Patients",
        value=f"{total_patients:,}"
    )


with kpi2:

    st.metric(
        label="💰 Average Billing",
        value=f"{average_billing:,.0f}"
    )


with kpi3:

    st.metric(
        label="🏥 Average Stay",
        value=f"{average_stay:.1f} days"
    )


with kpi4:

    st.metric(
        label="💵 Max Billing",
        value=f"{max_billing:,.0f}"
    )


# ============================================================
# FILTER STATUS
# ============================================================

st.info(
    f"🔎 Currently showing {total_patients:,} patients."
)


# ============================================================
# PATIENT DISTRIBUTION
# ============================================================

st.markdown("## 📊 Patient Distribution")


chart1, chart2 = st.columns(2)


# ============================================================
# MEDICAL CONDITION — PIE CHART
# ============================================================

with chart1:

    st.markdown("### 🩺 Medical Condition")


    if "Medical Condition" in filtered_df.columns:

        condition_data = (
            filtered_df["Medical Condition"]
            .value_counts()
        )


        if len(condition_data) > 0:

            fig = px.pie(
                values=condition_data.values,
                names=condition_data.index,
                title="Medical Condition Distribution",
                hole=0
            )


            fig.update_layout(
                paper_bgcolor="#0d1b2d",
                plot_bgcolor="#0d1b2d",
                font=dict(
                    color="white"
                ),
                title_font=dict(
                    color="white"
                ),
                legend=dict(
                    font=dict(
                        color="white"
                    )
                ),
                margin=dict(
                    l=10,
                    r=10,
                    t=50,
                    b=10
                )
            )


            st.plotly_chart(
                fig,
                width="stretch"
            )


        else:

            st.info(
                "No medical condition data available."
            )


# ============================================================
# ADMISSION TYPE
# ============================================================

with chart2:

    st.markdown("### 🚑 Admission Type")


    if "Admission Type" in filtered_df.columns:

        admission_data = (
            filtered_df["Admission Type"]
            .value_counts()
        )


        if len(admission_data) > 0:

            st.bar_chart(
                admission_data,
                horizontal=True
            )


        else:

            st.info(
                "No admission data available."
            )


# ============================================================
# SECOND CHART ROW
# ============================================================

chart3, chart4 = st.columns(2)


# ============================================================
# GENDER
# ============================================================

with chart3:

    st.markdown("### 👥 Gender")


    if "Gender" in filtered_df.columns:

        gender_data = (
            filtered_df["Gender"]
            .value_counts()
        )


        if len(gender_data) > 0:

            st.bar_chart(
                gender_data,
                horizontal=True
            )


        else:

            st.info(
                "No gender data available."
            )


# ============================================================
# INSURANCE PROVIDER
# ============================================================

with chart4:

    st.markdown("### 🏦 Insurance Provider")


    if "Insurance Provider" in filtered_df.columns:

        insurance_data = (
            filtered_df["Insurance Provider"]
            .value_counts()
        )


        if len(insurance_data) > 0:

            st.bar_chart(
                insurance_data,
                horizontal=True
            )


        else:

            st.info(
                "No insurance data available."
            )


# ============================================================
# PATIENT TABLE
# ============================================================

st.markdown("## 👥 Patient Data")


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


if available_columns:

    st.dataframe(
        filtered_df[available_columns],
        width="stretch",
        height=350,
        hide_index=True
    )

else:

    st.warning(
        "Patient data columns are not available."
    )


# ============================================================
# KEY INSIGHTS
# ============================================================

st.markdown("## 💡 Key Insights")


if len(filtered_df) > 0:


    # --------------------------------------------------------
    # MEDICAL CONDITION INSIGHT
    # --------------------------------------------------------

    if "Medical Condition" in filtered_df.columns:

        condition_counts = (
            filtered_df["Medical Condition"]
            .value_counts()
        )


        if len(condition_counts) > 0:

            most_common_condition = (
                condition_counts.idxmax()
            )

            condition_count = (
                condition_counts.max()
            )


            st.info(
                f"🩺 Most common medical condition: "
                f"**{most_common_condition}** "
                f"({condition_count:,} patients)"
            )


    # --------------------------------------------------------
    # ADMISSION INSIGHT
    # --------------------------------------------------------

    if "Admission Type" in filtered_df.columns:

        admission_counts = (
            filtered_df["Admission Type"]
            .value_counts()
        )


        if len(admission_counts) > 0:

            most_common_admission = (
                admission_counts.idxmax()
            )


            st.info(
                f"🚑 Most common admission type: "
                f"**{most_common_admission}**"
            )


    # --------------------------------------------------------
    # GENDER INSIGHT
    # --------------------------------------------------------

    if "Gender" in filtered_df.columns:

        gender_counts = (
            filtered_df["Gender"]
            .value_counts()
        )


        if len(gender_counts) > 0:

            largest_gender = (
                gender_counts.idxmax()
            )


            st.info(
                f"👥 Largest gender group: "
                f"**{largest_gender}**"
            )


    # --------------------------------------------------------
    # BILLING INSIGHT
    # --------------------------------------------------------

    st.info(
        f"💰 Average billing amount: "
        f"**{average_billing:,.2f}**"
    )


else:

    st.warning(
        "No patients match the selected filters."
    )


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export Data")


csv_data = filtered_df.to_csv(
    index=False
)


st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv_data,
    file_name="healthcare_filtered.csv",
    mime="text/csv",
    width="stretch"
)


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")


st.caption(
    "🏥 Healthcare Analytics Dashboard | "
    "SQL • SQLite • Python • Pandas • NumPy • "
    "FastAPI • Streamlit • Plotly"
)