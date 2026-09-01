import streamlit as st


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
# DARK BLUE THEME
# ============================================================

st.markdown(
    """
    <style>

    /* ================================
       MAIN APPLICATION BACKGROUND
       ================================ */

    .stApp {
        background-color: #061426;
        color: #ffffff;
    }


    /* ================================
       LEFT SIDEBAR
       ================================ */

    section[data-testid="stSidebar"] {
        background-color: #08182b;
        border-right: 1px solid #183a60;
    }

    section[data-testid="stSidebar"] > div {
        background-color: #08182b;
    }


    /* Sidebar text */

    section[data-testid="stSidebar"] * {
        color: #e8f1ff;
    }


    /* ================================
       SIDEBAR NAVIGATION
       ================================ */

    [data-testid="stSidebarNav"] {
        background-color: #08182b;
    }


    /* Navigation items */

    [data-testid="stSidebarNav"] a {
        color: #dceaff !important;
        border-radius: 8px;
        margin: 3px 8px;
    }


    /* Hover */

    [data-testid="stSidebarNav"] a:hover {
        background-color: #12345a !important;
        color: #ffffff !important;
    }


    /* Selected page */

    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background-color: #155eef !important;
        color: #ffffff !important;
        font-weight: 600;
    }


    /* ================================
       HEADINGS
       ================================ */

    h1, h2, h3, h4 {
        color: #ffffff !important;
    }


    /* ================================
       NORMAL TEXT
       ================================ */

    p, label {
        color: #dceaff !important;
    }


    /* ================================
       FILTER / CONTENT BOXES
       ================================ */

    [data-testid="stForm"] {
        background-color: #091b31;
        border: 1px solid #183a60;
        border-radius: 12px;
    }


    /* ================================
       SELECT BOXES
       ================================ */

    div[data-baseweb="select"] > div {
        background-color: #102742;
        border-color: #28547f;
        color: #ffffff;
    }


    div[data-baseweb="select"] * {
        color: #ffffff !important;
    }


    /* ================================
       BUTTONS
       ================================ */

    .stButton > button {
        background-color: #155eef;
        color: #ffffff;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #0f4dcc;
        color: #ffffff;
    }


    /* Form submit button */

    .stFormSubmitButton > button {
        background-color: #155eef;
        color: #ffffff;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }

    .stFormSubmitButton > button:hover {
        background-color: #0f4dcc;
    }


    /* ================================
       KPI CARDS
       ================================ */

    [data-testid="stMetric"] {
        background-color: #0c2038;
        border: 1px solid #214b76;
        padding: 18px;
        border-radius: 12px;
    }


    [data-testid="stMetricLabel"] {
        color: #9fc4e8 !important;
    }


    [data-testid="stMetricValue"] {
        color: #ffffff !important;
    }


    /* ================================
       DATAFRAME
       ================================ */

    [data-testid="stDataFrame"] {
        border: 1px solid #214b76;
        border-radius: 10px;
    }


    /* ================================
       INFO BOX
       ================================ */

    [data-testid="stAlert"] {
        background-color: #0c2745;
        border: 1px solid #24527f;
    }


    /* ================================
       SIDEBAR DIVIDER
       ================================ */

    section[data-testid="stSidebar"] hr {
        border-color: #183a60;
    }


    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# NAVIGATION
# ============================================================

dashboard_page = st.Page(
    "dashboard_page.py",
    title="Dashboard",
    icon="📊",
    default=True
)

patients_page = st.Page(
    "pages/1_👥_Patients.py",
    title="Patients",
    icon="👥"
)

conditions_page = st.Page(
    "pages/2_🩺_Medical_Conditions.py",
    title="Medical Conditions",
    icon="🩺"
)

admissions_page = st.Page(
    "pages/3_🚑_Admissions.py",
    title="Admissions",
    icon="🚑"
)

financial_page = st.Page(
    "pages/4_💰_Financial_Analysis.py",
    title="Financial Analysis",
    icon="💰"
)

insights_page = st.Page(
    "pages/5_📈_Insights.py",
    title="Insights",
    icon="📈"
)


# ============================================================
# SIDEBAR BRANDING
# ============================================================

with st.sidebar:

    st.markdown(
        """
        <div style="
            font-size: 24px;
            font-weight: 700;
            color: white;
            margin-bottom: 4px;
        ">
            🏥 Healthcare
        </div>

        <div style="
            color: #9aacc0;
            font-size: 14px;
            margin-bottom: 20px;
        ">
            Analytics Platform
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# NAVIGATION
# ============================================================

pg = st.navigation(
    {
        "Healthcare Analytics": [
            dashboard_page,
            patients_page,
            conditions_page,
            admissions_page,
            financial_page,
            insights_page
        ]
    }
)


# ============================================================
# RUN SELECTED PAGE
# ============================================================

pg.run()