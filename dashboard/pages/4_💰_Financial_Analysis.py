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
# CHECK BILLING COLUMN
# ============================================================

if "Billing Amount" not in df.columns:

    st.error(
        "Billing Amount column not found in dataset."
    )

    st.stop()


# ============================================================
# TITLE
# ============================================================

st.title("💰 Financial Analysis")

st.write(
    "Analyze healthcare billing, average costs and "
    "financial patterns across patients and admission types."
)


# ============================================================
# FINANCIAL CALCULATIONS
# ============================================================

total_billing = df["Billing Amount"].sum()

average_billing = df["Billing Amount"].mean()

median_billing = df["Billing Amount"].median()

maximum_billing = df["Billing Amount"].max()

minimum_billing = df["Billing Amount"].min()


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📊 Financial Overview")


kpi1, kpi2, kpi3, kpi4 = st.columns(4)


with kpi1:

    st.metric(
        "💰 Total Billing",
        f"{total_billing:,.0f}"
    )


with kpi2:

    st.metric(
        "💵 Average Billing",
        f"{average_billing:,.2f}"
    )


with kpi3:

    st.metric(
        "📊 Median Billing",
        f"{median_billing:,.2f}"
    )


with kpi4:

    st.metric(
        "🔝 Maximum Billing",
        f"{maximum_billing:,.2f}"
    )


# ============================================================
# BILLING DISTRIBUTION
# ============================================================

st.markdown("## 📈 Billing Distribution")


fig = px.histogram(
    df,
    x="Billing Amount",
    nbins=30,
    title="Billing Amount Distribution"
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
        title="Billing Amount",
        color="white",
        gridcolor="#294867"
    ),
    yaxis=dict(
        title="Number of Patients",
        color="white",
        gridcolor="#294867"
    ),
    margin=dict(
        l=20,
        r=30,
        t=60,
        b=30
    )
)


st.plotly_chart(
    fig,
    width="stretch"
)


# ============================================================
# AVERAGE BILLING BY ADMISSION TYPE
# ============================================================

if "Admission Type" in df.columns:

    st.markdown(
        "## 🚑 Average Billing by Admission Type"
    )


    billing_by_admission = (
        df.groupby("Admission Type")[
            "Billing Amount"
        ]
        .mean()
        .reset_index()
    )


    billing_by_admission.columns = [
        "Admission Type",
        "Average Billing"
    ]


    billing_by_admission = (
        billing_by_admission
        .sort_values("Average Billing")
    )


    fig = px.bar(
        billing_by_admission,
        x="Average Billing",
        y="Admission Type",
        orientation="h",
        title="Average Billing by Admission Type",
        text="Average Billing"
    )


    fig.update_traces(
        texttemplate="%{text:,.2f}",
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
            title="Average Billing",
            color="white",
            gridcolor="#294867"
        ),
        yaxis=dict(
            title="Admission Type",
            color="white"
        ),
        margin=dict(
            l=20,
            r=60,
            t=60,
            b=30
        )
    )


    st.plotly_chart(
        fig,
        width="stretch"
    )


# ============================================================
# BILLING BY INSURANCE PROVIDER
# ============================================================

if "Insurance Provider" in df.columns:

    st.markdown(
        "## 🏦 Average Billing by Insurance Provider"
    )


    insurance_billing = (
        df.groupby("Insurance Provider")[
            "Billing Amount"
        ]
        .mean()
        .reset_index()
    )


    insurance_billing.columns = [
        "Insurance Provider",
        "Average Billing"
    ]


    insurance_billing = (
        insurance_billing
        .sort_values(
            "Average Billing",
            ascending=False
        )
    )


    fig = px.bar(
        insurance_billing,
        x="Insurance Provider",
        y="Average Billing",
        title="Average Billing by Insurance Provider",
        text="Average Billing"
    )


    fig.update_traces(
        texttemplate="%{text:,.2f}",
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
            title="Insurance Provider",
            color="white",
            gridcolor="#294867"
        ),
        yaxis=dict(
            title="Average Billing",
            color="white",
            gridcolor="#294867"
        ),
        margin=dict(
            l=20,
            r=30,
            t=60,
            b=80
        )
    )


    st.plotly_chart(
        fig,
        width="stretch"
    )


# ============================================================
# BILLING SUMMARY TABLE
# ============================================================

st.markdown("## 📋 Financial Summary")


summary_data = {

    "Metric": [
        "Total Billing",
        "Average Billing",
        "Median Billing",
        "Minimum Billing",
        "Maximum Billing"
    ],

    "Value": [
        round(total_billing, 2),
        round(average_billing, 2),
        round(median_billing, 2),
        round(minimum_billing, 2),
        round(maximum_billing, 2)
    ]
}


financial_summary = pd.DataFrame(
    summary_data
)


st.dataframe(
    financial_summary,
    width="stretch",
    hide_index=True
)


# ============================================================
# NEGATIVE BILLING RECORDS
# ============================================================

negative_billing = df[
    df["Billing Amount"] < 0
]


if len(negative_billing) > 0:

    st.markdown(
        "## ⚠️ Billing Data Check"
    )


    st.warning(
        f"There are **{len(negative_billing):,}** records "
        "with negative billing amounts in the dataset."
    )


# ============================================================
# KEY INSIGHTS
# ============================================================

st.markdown("## 💡 Key Insights")


st.info(
    f"💰 The average billing amount is "
    f"**{average_billing:,.2f}**."
)


st.info(
    f"📊 The median billing amount is "
    f"**{median_billing:,.2f}**."
)


# ============================================================
# ADMISSION BILLING INSIGHT
# ============================================================

if "Admission Type" in df.columns:

    average_admission_billing = (
        df.groupby("Admission Type")[
            "Billing Amount"
        ]
        .mean()
    )


    highest_admission_billing = (
        average_admission_billing.idxmax()
    )


    highest_admission_value = (
        average_admission_billing.max()
    )


    st.info(
        f"🚑 **{highest_admission_billing}** admissions "
        f"have the highest average billing at "
        f"**{highest_admission_value:,.2f}**."
    )


# ============================================================
# INSURANCE INSIGHT
# ============================================================

if "Insurance Provider" in df.columns:

    average_insurance_billing = (
        df.groupby("Insurance Provider")[
            "Billing Amount"
        ]
        .mean()
    )


    highest_insurance = (
        average_insurance_billing.idxmax()
    )


    highest_insurance_value = (
        average_insurance_billing.max()
    )


    st.info(
        f"🏦 **{highest_insurance}** has the highest "
        f"average billing at "
        f"**{highest_insurance_value:,.2f}**."
    )


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export")


st.download_button(
    label="📥 Download Financial Summary",
    data=financial_summary.to_csv(
        index=False
    ),
    file_name="financial_summary.csv",
    mime="text/csv",
    width="stretch"
)


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")


st.caption(
    "Healthcare Analytics | Financial Analysis"
)