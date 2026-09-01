import streamlit as st
import pandas as pd
import plotly.express as px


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

st.title("🚑 Admissions Analysis")

st.write(
    "Analyze patient admissions, admission types, "
    "billing and hospital stay patterns."
)


# ============================================================
# CHECK COLUMN
# ============================================================

if "Admission Type" not in df.columns:
    st.error("Admission Type column not found in dataset.")
    st.stop()


# ============================================================
# ADMISSION DATA
# ============================================================

admission_data = (
    df["Admission Type"]
    .value_counts()
)


# ============================================================
# CALCULATE HOSPITAL STAY
# ============================================================

if (
    "Date of Admission" in df.columns
    and
    "Discharge Date" in df.columns
):

    admission_dates = pd.to_datetime(
        df["Date of Admission"],
        errors="coerce"
    )

    discharge_dates = pd.to_datetime(
        df["Discharge Date"],
        errors="coerce"
    )

    df["Hospital Stay"] = (
        discharge_dates - admission_dates
    ).dt.days


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📊 Admission Overview")


total_admissions = len(df)

number_of_types = len(admission_data)

most_common_admission = admission_data.idxmax()

most_common_count = admission_data.max()


kpi1, kpi2, kpi3 = st.columns(3)


with kpi1:

    st.metric(
        "🚑 Total Admissions",
        f"{total_admissions:,}"
    )


with kpi2:

    st.metric(
        "📋 Admission Types",
        number_of_types
    )


with kpi3:

    st.metric(
        "📌 Most Common",
        most_common_admission
    )


# ============================================================
# ADMISSION DISTRIBUTION
# ============================================================

st.markdown("## 📊 Admission Type Distribution")


chart_df = admission_data.reset_index()

chart_df.columns = [
    "Admission Type",
    "Number of Patients"
]


fig = px.bar(
    chart_df.sort_values(
        "Number of Patients"
    ),
    x="Number of Patients",
    y="Admission Type",
    orientation="h",
    title="Patients by Admission Type",
    text="Number of Patients"
)


fig.update_traces(
    textposition="outside"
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
    xaxis=dict(
        title="Number of Patients",
        color="white",
        gridcolor="#294867"
    ),
    yaxis=dict(
        title="Admission Type",
        color="white"
    ),
    margin=dict(
        l=20,
        r=40,
        t=60,
        b=20
    )
)


st.plotly_chart(
    fig,
    width="stretch"
)


# ============================================================
# ADMISSION SUMMARY
# ============================================================

st.markdown("## 📋 Admission Summary")


summary = (
    df.groupby("Admission Type")
    .size()
    .reset_index(
        name="Number of Patients"
    )
)


summary["Percentage"] = (
    summary["Number of Patients"]
    / total_admissions
    * 100
).round(2)


# ============================================================
# AVERAGE BILLING
# ============================================================

if "Billing Amount" in df.columns:

    billing_summary = (
        df.groupby("Admission Type")[
            "Billing Amount"
        ]
        .mean()
        .reset_index(
            name="Average Billing"
        )
    )

    summary = summary.merge(
        billing_summary,
        on="Admission Type",
        how="left"
    )


# ============================================================
# HOSPITAL STAY SUMMARY
# ============================================================

if "Hospital Stay" in df.columns:

    stay_summary = (
        df.groupby("Admission Type")[
            "Hospital Stay"
        ]
        .mean()
        .reset_index(
            name="Average Hospital Stay"
        )
    )

    summary = summary.merge(
        stay_summary,
        on="Admission Type",
        how="left"
    )


st.dataframe(
    summary,
    width="stretch",
    hide_index=True
)


# ============================================================
# ADMISSION DETAILS
# ============================================================

st.markdown("## 🔎 Explore Admission Type")


selected_admission = st.selectbox(
    "Select Admission Type",
    ["All"] + sorted(
        admission_data.index.tolist()
    )
)


if selected_admission != "All":

    selected_data = df[
        df["Admission Type"]
        == selected_admission
    ]


    st.markdown(
        f"### 🚑 {selected_admission} Admissions"
    )


    col1, col2, col3 = st.columns(3)


    # --------------------------------------------------------
    # PATIENT COUNT
    # --------------------------------------------------------

    with col1:

        st.metric(
            "👥 Patients",
            f"{len(selected_data):,}"
        )


    # --------------------------------------------------------
    # BILLING
    # --------------------------------------------------------

    with col2:

        if "Billing Amount" in selected_data.columns:

            avg_billing = (
                selected_data["Billing Amount"]
                .mean()
            )

            st.metric(
                "💰 Average Billing",
                f"{avg_billing:,.2f}"
            )


    # --------------------------------------------------------
    # HOSPITAL STAY
    # --------------------------------------------------------

    with col3:

        if "Hospital Stay" in selected_data.columns:

            avg_stay = (
                selected_data["Hospital Stay"]
                .mean()
            )

            st.metric(
                "🏥 Average Stay",
                f"{avg_stay:.1f} days"
            )


# ============================================================
# INSIGHTS
# ============================================================

st.markdown("## 💡 Key Insights")


st.info(
    f"🚑 **{most_common_admission}** is the most common "
    f"admission type with **{most_common_count:,} patients**."
)


# ============================================================
# HIGHEST BILLING TYPE
# ============================================================

if "Billing Amount" in df.columns:

    average_billing_by_type = (
        df.groupby("Admission Type")[
            "Billing Amount"
        ]
        .mean()
    )

    highest_billing_type = (
        average_billing_by_type.idxmax()
    )

    highest_billing_value = (
        average_billing_by_type.max()
    )

    st.info(
        f"💰 **{highest_billing_type}** admissions have "
        f"the highest average billing of "
        f"**{highest_billing_value:,.2f}**."
    )


# ============================================================
# LONGEST STAY TYPE
# ============================================================

if "Hospital Stay" in df.columns:

    average_stay_by_type = (
        df.groupby("Admission Type")[
            "Hospital Stay"
        ]
        .mean()
    )

    longest_stay_type = (
        average_stay_by_type.idxmax()
    )

    longest_stay = (
        average_stay_by_type.max()
    )

    st.info(
        f"🏥 **{longest_stay_type}** admissions have "
        f"the longest average hospital stay of "
        f"**{longest_stay:.1f} days**."
    )


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export")


st.download_button(
    label="📥 Download Admission Summary",
    data=summary.to_csv(
        index=False
    ),
    file_name="admission_summary.csv",
    mime="text/csv",
    width="stretch"
)