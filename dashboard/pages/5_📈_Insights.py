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

st.title("📈 Healthcare Insights")

st.write(
    "Explore important findings and patterns identified "
    "from the healthcare dataset."
)


# ============================================================
# BASIC CALCULATIONS
# ============================================================

total_patients = len(df)


# ============================================================
# MEDICAL CONDITION
# ============================================================

if "Medical Condition" in df.columns:

    condition_counts = (
        df["Medical Condition"]
        .value_counts()
    )

    most_common_condition = condition_counts.idxmax()

    most_common_condition_count = condition_counts.max()

else:

    condition_counts = pd.Series(dtype="int64")

    most_common_condition = "N/A"

    most_common_condition_count = 0


# ============================================================
# ADMISSION TYPE
# ============================================================

if "Admission Type" in df.columns:

    admission_counts = (
        df["Admission Type"]
        .value_counts()
    )

    most_common_admission = admission_counts.idxmax()

    most_common_admission_count = admission_counts.max()

else:

    admission_counts = pd.Series(dtype="int64")

    most_common_admission = "N/A"

    most_common_admission_count = 0


# ============================================================
# GENDER
# ============================================================

if "Gender" in df.columns:

    gender_counts = (
        df["Gender"]
        .value_counts()
    )

    largest_gender_group = gender_counts.idxmax()

    largest_gender_count = gender_counts.max()

else:

    largest_gender_group = "N/A"

    largest_gender_count = 0


# ============================================================
# BILLING
# ============================================================

if "Billing Amount" in df.columns:

    average_billing = (
        df["Billing Amount"]
        .mean()
    )

    highest_billing = (
        df["Billing Amount"]
        .max()
    )

    lowest_billing = (
        df["Billing Amount"]
        .min()
    )

else:

    average_billing = 0

    highest_billing = 0

    lowest_billing = 0


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📊 Overall Insights")


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.metric(
        "👥 Total Patients",
        f"{total_patients:,}"
    )


with kpi2:

    st.metric(
        "🩺 Common Condition",
        most_common_condition
    )


with kpi3:

    st.metric(
        "🚑 Common Admission",
        most_common_admission
    )


with kpi4:

    st.metric(
        "💰 Average Billing",
        f"{average_billing:,.0f}"
    )


# ============================================================
# KEY FINDINGS
# ============================================================

st.markdown("## 🔍 Key Findings")


st.info(
    f"🩺 **Medical Condition:** "
    f"{most_common_condition} is the most common condition, "
    f"affecting **{most_common_condition_count:,} patients**."
)


st.info(
    f"🚑 **Admission Type:** "
    f"{most_common_admission} is the most common admission "
    f"type with **{most_common_admission_count:,} patients**."
)


st.info(
    f"👥 **Gender Distribution:** "
    f"{largest_gender_group} represents the largest gender "
    f"group with **{largest_gender_count:,} patients**."
)


st.info(
    f"💰 **Billing:** "
    f"The average billing amount is "
    f"**{average_billing:,.2f}**."
)


# ============================================================
# MEDICAL CONDITION ANALYSIS
# ============================================================

if len(condition_counts) > 0:

    st.markdown(
        "## 🩺 Medical Condition Analysis"
    )


    condition_table = (
        condition_counts
        .reset_index()
    )


    condition_table.columns = [
        "Medical Condition",
        "Patients"
    ]


    condition_table["Percentage"] = (
        condition_table["Patients"]
        / total_patients
        * 100
    ).round(2)


    st.dataframe(
        condition_table,
        width="stretch",
        hide_index=True
    )


# ============================================================
# ADMISSION ANALYSIS
# ============================================================

if len(admission_counts) > 0:

    st.markdown(
        "## 🚑 Admission Analysis"
    )


    admission_table = (
        admission_counts
        .reset_index()
    )


    admission_table.columns = [
        "Admission Type",
        "Patients"
    ]


    admission_table["Percentage"] = (
        admission_table["Patients"]
        / total_patients
        * 100
    ).round(2)


    st.dataframe(
        admission_table,
        width="stretch",
        hide_index=True
    )


# ============================================================
# BILLING ANALYSIS
# ============================================================

st.markdown("## 💰 Billing Analysis")


billing_col1, billing_col2, billing_col3 = st.columns(3)


with billing_col1:

    st.metric(
        "Average Billing",
        f"{average_billing:,.2f}"
    )


with billing_col2:

    st.metric(
        "Minimum Billing",
        f"{lowest_billing:,.2f}"
    )


with billing_col3:

    st.metric(
        "Maximum Billing",
        f"{highest_billing:,.2f}"
    )


# ============================================================
# AGE ANALYSIS
# ============================================================

if "Age" in df.columns:

    st.markdown("## 🎂 Age Analysis")


    average_age = df["Age"].mean()

    youngest_age = df["Age"].min()

    oldest_age = df["Age"].max()


    age_col1, age_col2, age_col3 = st.columns(3)


    with age_col1:

        st.metric(
            "Average Age",
            f"{average_age:.1f}"
        )


    with age_col2:

        st.metric(
            "Youngest Patient",
            f"{youngest_age}"
        )


    with age_col3:

        st.metric(
            "Oldest Patient",
            f"{oldest_age}"
        )


# ============================================================
# AGE GROUP ANALYSIS
# ============================================================

if "Age" in df.columns:

    st.markdown(
        "## 👥 Age Group Distribution"
    )


    def create_age_group(age):

        if age < 18:

            return "Child"

        elif age < 35:

            return "Young Adult"

        elif age < 60:

            return "Middle Aged"

        else:

            return "Senior"


    age_groups = (
        df["Age"]
        .apply(create_age_group)
        .value_counts()
        .reset_index()
    )


    age_groups.columns = [
        "Age Group",
        "Number of Patients"
    ]


    age_groups = (
        age_groups
        .sort_values("Number of Patients")
    )


    fig = px.bar(
        age_groups,
        x="Number of Patients",
        y="Age Group",
        orientation="h",
        title="Patients by Age Group",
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
            title="Age Group",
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
# INSIGHT SUMMARY
# ============================================================

st.markdown("## 💡 Summary")


st.success(
    "The dashboard combines patient demographics, "
    "medical conditions, admissions and billing data "
    "to provide a complete overview of healthcare activity."
)


st.success(
    "These insights can help identify common conditions, "
    "understand admission patterns and monitor billing trends."
)


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export Insights")


insights_data = pd.DataFrame({

    "Insight": [
        "Total Patients",
        "Most Common Medical Condition",
        "Most Common Admission Type",
        "Largest Gender Group",
        "Average Billing",
        "Maximum Billing",
        "Minimum Billing"
    ],

    "Value": [
        total_patients,
        most_common_condition,
        most_common_admission,
        largest_gender_group,
        round(average_billing, 2),
        round(highest_billing, 2),
        round(lowest_billing, 2)
    ]
})


st.download_button(
    label="📥 Download Insights",
    data=insights_data.to_csv(
        index=False
    ),
    file_name="healthcare_insights.csv",
    mime="text/csv",
    width="stretch"
)


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")


st.caption(
    "Healthcare Analytics | Insights"
)