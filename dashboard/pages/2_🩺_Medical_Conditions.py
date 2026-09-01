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

st.title("🩺 Medical Conditions")

st.write(
    "Analyze the distribution of medical conditions "
    "and understand patient trends across different conditions."
)


# ============================================================
# CONDITION DATA
# ============================================================

if "Medical Condition" not in df.columns:

    st.error("Medical Condition column not found.")

    st.stop()


condition_data = (
    df["Medical Condition"]
    .value_counts()
)


# ============================================================
# KPI SECTION
# ============================================================

st.markdown("## 📊 Condition Overview")


total_conditions = len(condition_data)

most_common_condition = condition_data.idxmax()

most_common_count = condition_data.max()


kpi1, kpi2, kpi3 = st.columns(3)


with kpi1:

    st.metric(
        "🩺 Medical Conditions",
        total_conditions
    )


with kpi2:

    st.metric(
        "📌 Most Common",
        most_common_condition
    )


with kpi3:

    st.metric(
        "👥 Patients",
        f"{most_common_count:,}"
    )


# ============================================================
# CONDITION DISTRIBUTION
# ============================================================

st.markdown("## 📊 Condition Distribution")


chart_df = condition_data.reset_index()

chart_df.columns = [
    "Medical Condition",
    "Number of Patients"
]


fig = px.bar(
    chart_df.sort_values(
        "Number of Patients"
    ),
    x="Number of Patients",
    y="Medical Condition",
    orientation="h",
    title="Patients by Medical Condition",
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
        title="Medical Condition",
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
# CONDITION TABLE
# ============================================================

st.markdown("## 📋 Condition Summary")


summary_df = condition_data.reset_index()


summary_df.columns = [
    "Medical Condition",
    "Number of Patients"
]


summary_df["Percentage"] = (
    summary_df["Number of Patients"]
    / len(df)
    * 100
).round(2)


st.dataframe(
    summary_df,
    width="stretch",
    hide_index=True
)


# ============================================================
# CONDITION FILTER
# ============================================================

st.markdown("## 🔎 Explore a Condition")


selected_condition = st.selectbox(
    "Select Medical Condition",
    ["All"] + sorted(
        condition_data.index.tolist()
    )
)


if selected_condition != "All":

    selected_data = df[
        df["Medical Condition"]
        == selected_condition
    ]


    st.markdown(
        f"### 🩺 {selected_condition}"
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Patients",
            f"{len(selected_data):,}"
        )


    with col2:

        if "Age" in selected_data.columns:

            avg_age = selected_data["Age"].mean()

            st.metric(
                "Average Age",
                f"{avg_age:.1f}"
            )


    with col3:

        if "Billing Amount" in selected_data.columns:

            avg_bill = selected_data[
                "Billing Amount"
            ].mean()

            st.metric(
                "Average Billing",
                f"{avg_bill:,.2f}"
            )


# ============================================================
# INSIGHT
# ============================================================

st.markdown("## 💡 Key Insight")


st.info(
    f"🩺 **{most_common_condition}** is the most common "
    f"medical condition in the dataset, with "
    f"**{most_common_count:,} patients**."
)


# ============================================================
# DOWNLOAD
# ============================================================

st.markdown("## 📥 Export")


st.download_button(
    label="📥 Download Condition Summary",
    data=summary_df.to_csv(index=False),
    file_name="medical_condition_summary.csv",
    mime="text/csv",
    width="stretch"
)