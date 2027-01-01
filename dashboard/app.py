import logging
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# Add the project root to Python's import path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:

    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# APPLICATION CONFIGURATION IMPORTS
# --------------------------------------------------

from src.config import (
    is_demo_mode,
    get_database_path
)

from src.database.demo_data import (
    initialize_demo_database
)

# Import existing database functions
from src.database.database_manager import (
    get_recent_metrics,
    get_alert_history
)

from src.database.reporting import (
    get_system_performance_report,
    get_daily_monitoring_report,
    get_alert_frequency_report,
    get_alert_status_report,
    get_daily_average_report
)

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ITOps360 | System Dashboard",
    page_icon="🖥️",
    layout="wide"
)

# --------------------------------------------------
# APPLICATION INITIALIZATION
# --------------------------------------------------

logger = logging.getLogger(__name__)

demo_mode = None

try:

    demo_mode = is_demo_mode()

    if demo_mode:

        initialize_demo_database(
            get_database_path()
        )

except Exception as error:

    logger.exception(
        "ITOps360 application initialization failed."
    )

    st.error(
        "ITOps360 application initialization failed."
    )

    if demo_mode is False:

        st.caption(str(error))

    else:

        st.caption(
            "Please contact the application administrator."
        )

    st.stop()

# --------------------------------------------------
# THEME CONFIGURATION
# --------------------------------------------------

selected_theme = st.session_state.get("theme", "Dark")

if selected_theme == "Dark":
    background_color = "#0E1117"
    sidebar_color = "#111827"
    card_color = "#1F2937"
    text_color = "#F9FAFB"
    secondary_text_color = "#D1D5DB"
    subtitle_color = "#9CA3AF"
    border_color = "#374151"
else:
    background_color = "#F8FAFC"
    sidebar_color = "#E2E8F0"
    card_color = "#FFFFFF"
    text_color = "#1E293B"
    secondary_text_color = "#475569"
    subtitle_color = "#64748B"
    border_color = "#CBD5E1"

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(f"""
<style>

    /* Main application background */
    .stApp {{
        background-color: {background_color};
        color: {text_color};
    }}

    /* Main content spacing */
    .block-container {{
        padding-top: 4rem;
        padding-bottom: 2rem;
    }}

    /* Global text colors */
    h1, h2, h3, h4, h5, h6 {{
        color: {text_color} !important;
    }}

    p, span, label, li {{
        color: {secondary_text_color};
    }}

    /* Dashboard subtitle */
    .dashboard-subtitle {{
        color: {subtitle_color} !important;
        font-size: 14px;
    }}

    /* System health colors */
    .status-healthy {{
        color: #22C55E !important;
        font-weight: bold;
    }}

    .status-warning {{
        color: #FBBF24 !important;
        font-weight: bold;
    }}

    .status-critical {{
        color: #F87171 !important;
        font-weight: bold;
    }}

    /* Metric cards */
    [data-testid="stMetric"] {{
        background-color: {card_color};
        padding: 18px;
        border-radius: 10px;
        border: 1px solid {border_color};
    }}

    [data-testid="stMetricLabel"] {{
        color: {secondary_text_color} !important;
    }}

    [data-testid="stMetricValue"] {{
        color: {text_color} !important;
    }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {sidebar_color};
    }}

    /* Dividers */
    hr {{
        border-color: {border_color};
    }}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE DATA
# --------------------------------------------------

@st.cache_data(ttl=5)
def load_metrics():
    return get_recent_metrics(limit=100)


@st.cache_data(ttl=5)
def load_alerts():
    return get_alert_history(limit=10)

@st.cache_data(ttl=5)
def load_performance_report():
    return get_system_performance_report()


@st.cache_data(ttl=5)
def load_daily_monitoring():
    return get_daily_monitoring_report()


@st.cache_data(ttl=5)
def load_alert_frequency():
    return get_alert_frequency_report()


@st.cache_data(ttl=5)
def load_alert_status():
    return get_alert_status_report()


@st.cache_data(ttl=5)
def load_daily_averages():
    return get_daily_average_report()


metrics = load_metrics()

alerts = load_alerts()

performance_report = load_performance_report()

daily_monitoring = load_daily_monitoring()

alert_frequency = load_alert_frequency()

alert_status = load_alert_status()

daily_averages = load_daily_averages()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:
    st.title("🖥️ ITOps360")
    st.caption("IT Operations Monitoring System")

    # --------------------------------------------------
    # APPLICATION MODE INDICATOR
    # --------------------------------------------------

    if demo_mode:

        st.info(
            "🌐 Demo Mode\n\n"
            "Using synthetic monitoring data."
        )

    else:

        st.success(
            "💻 Local Mode\n\n"
            "Using local monitoring data."
        )

    st.divider()

    # --------------------------------------------------
    # THEME SETTINGS
    # --------------------------------------------------

    st.markdown("### Appearance")

    if "theme" not in st.session_state:
        st.session_state.theme = "Dark"

    selected_theme = st.radio(
        "Choose Dashboard Theme",
        options=["Dark", "Light"],
        format_func=lambda theme: (
            "🌙 Dark Mode" if theme == "Dark"
            else "☀️ Light Mode"
        ),
        key="theme"
    )

    st.divider()

    st.markdown("### Navigation")
    st.markdown("📊 System Overview")
    st.markdown("📈 Performance Monitoring")
    st.markdown("🚨 Alerts & Events")
    st.markdown("📋 SQL Reports")

    st.divider()

    if st.button("🔄 Refresh Dashboard", width="stretch"):
        st.cache_data.clear()
        st.rerun()

    st.caption("Dashboard Version 1.0")


# --------------------------------------------------
# DASHBOARD HEADER
# --------------------------------------------------

def render_system_overview():

    st.title("System Overview")

    if demo_mode:

        subtitle = (
            "Interactive IT infrastructure monitoring "
            "demonstration using synthetic data."
        )

    else:

        subtitle = (
            "Real-time IT infrastructure monitoring "
            "and system performance analytics."
        )

    st.markdown(
        f'<p class="dashboard-subtitle">{subtitle}</p>',
        unsafe_allow_html=True
    )

    st.divider()


    # --------------------------------------------------
    # SYSTEM STATUS
    # --------------------------------------------------

    if metrics:

        latest = metrics[0]

        overall_status = latest["overall_status"]

        status_class = {
            "Healthy": "status-healthy",
            "Warning": "status-warning",
            "Critical": "status-critical"
        }.get(overall_status, "")

        st.subheader("Overall System Health")

        st.markdown(
            f'<h3 class="{status_class}">{overall_status}</h3>',
            unsafe_allow_html=True
        )

        st.caption(f"Last recorded: {latest['timestamp']}")

        st.divider()

        # --------------------------------------------------
        # METRIC CARDS
        # --------------------------------------------------

        st.subheader("System Performance")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            label="CPU Usage",
            value=f"{latest['cpu_usage']:.1f}%"
        )

        col2.metric(
            label="Memory Usage",
            value=f"{latest['memory_usage']:.1f}%"
        )

        col3.metric(
            label="Disk Usage",
            value=f"{latest['disk_usage']:.1f}%"
        )

        st.divider()

        # --------------------------------------------------
        # HISTORICAL PERFORMANCE SUMMARY
        # --------------------------------------------------

        st.subheader("Historical Performance Summary")

        report_col1, report_col2, report_col3, report_col4 = st.columns(4)

        report_col1.metric(
            label="Total Monitoring Records",
            value=performance_report["total_records"]
        )

        report_col2.metric(
            label="Average CPU Usage",
            value=f"{performance_report['avg_cpu']:.2f}%"
        )

        report_col3.metric(
            label="Average Memory Usage",
            value=f"{performance_report['avg_memory']:.2f}%"
        )

        report_col4.metric(
            label="Average Disk Usage",
            value=f"{performance_report['avg_disk']:.2f}%"
        )

        max_col1, max_col2, max_col3 = st.columns(3)

        max_col1.metric(
            label="Maximum CPU Usage",
            value=f"{performance_report['max_cpu']:.1f}%"
        )

        max_col2.metric(
            label="Maximum Memory Usage",
            value=f"{performance_report['max_memory']:.1f}%"
        )

        max_col3.metric(
            label="Maximum Disk Usage",
            value=f"{performance_report['max_disk']:.1f}%"
        )

        st.divider()

        # --------------------------------------------------
        # PERFORMANCE CHART
        # --------------------------------------------------

        st.subheader("Performance History")

        metrics_df = pd.DataFrame(metrics)

        metrics_df["timestamp"] = pd.to_datetime(
            metrics_df["timestamp"]
        )

        metrics_df = metrics_df.sort_values("timestamp")

        chart_data = metrics_df.set_index("timestamp")[
            ["cpu_usage", "memory_usage", "disk_usage"]
        ]

        st.line_chart(
            chart_data,
            y=["cpu_usage", "memory_usage", "disk_usage"],
            height=350
        )

        st.divider()

        # --------------------------------------------------
        # DAILY MONITORING SUMMARY
        # --------------------------------------------------

        st.subheader("Daily Monitoring Summary")

        if daily_monitoring:

            daily_df = pd.DataFrame(daily_monitoring)

            daily_df = daily_df.sort_values("monitoring_date")

            daily_chart_data = daily_df.set_index("monitoring_date")[
                ["total_records"]
            ]

            st.bar_chart(
                daily_chart_data,
                y="total_records",
                height=300
            )

            st.dataframe(
                daily_df,
                hide_index=True,
                width="stretch"
            )

        else:

            st.info("No daily monitoring records available.")

    else:

        if demo_mode:

            st.warning(
                "No demonstration data available. "
                "Please contact the application administrator."
            )

        else:

            st.warning(
                "No monitoring data found. "
                "Start the existing monitoring scheduler "
                "to collect metrics."
            )

    # --------------------------------------------------
    # ALERT SUMMARY
    # --------------------------------------------------

    st.divider()

    st.subheader("Alert Summary")

    total_alerts = sum(
        alert.get("total_alerts", 0)
        for alert in alert_status
    )

    alert_col1, alert_col2 = st.columns(2)

    alert_col1.metric(
        label="Total Alerts",
        value=total_alerts
    )

    alert_col2.metric(
        label="Alert Status Types",
        value=len(alert_status)
    )

    if alert_status:

        st.markdown("#### Alert Status Breakdown")

        status_df = pd.DataFrame(alert_status)

        st.bar_chart(
            status_df.set_index("current_status")["total_alerts"],
            height=250
        )

        st.dataframe(
            status_df,
            hide_index=True,
            width="stretch"
        )

    else:

        st.info("No alert status records available.")

    if alert_frequency:

        st.markdown("#### Alert Frequency by Date")

        frequency_df = pd.DataFrame(alert_frequency)

        frequency_df = frequency_df.sort_values("alert_date")

        frequency_chart_data = frequency_df.set_index("alert_date")[
            ["total_alerts"]
        ]

        st.bar_chart(
            frequency_chart_data,
            y="total_alerts",
            height=300
        )

        st.dataframe(
            frequency_df,
            hide_index=True,
            width="stretch"
        )

    else:

        st.info("No alert frequency records available.")


    # --------------------------------------------------
    # RECENT ALERTS
    # --------------------------------------------------




    # --------------------------------------------------
    # FOOTER
    # --------------------------------------------------

    st.divider()

    st.caption(
        "ITOps360 | Python • Streamlit • SQLite • psutil"
    )

# --------------------------------------------------
# CUSTOM NAVIGATION
# --------------------------------------------------

pages = [

    st.Page(
        render_system_overview,
        title="System Overview",
        icon="📊",
        default=True
    ),

    st.Page(
        "pages/performance.py",
        title="Performance Monitoring",
        icon="📈"
    ),

    st.Page(
        "pages/alerts.py",
        title="Alerts & Events",
        icon="🚨"
    ),

    st.Page(
        "pages/reports.py",
        title="SQL Reports & Analytics",
        icon="📋"
    )

]

pg = st.navigation(pages)

pg.run()