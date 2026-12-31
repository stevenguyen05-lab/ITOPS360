
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# DATABASE REPORTING IMPORTS
# --------------------------------------------------

from src.database.reporting import (
    get_system_performance_report,
    get_daily_monitoring_report,
    get_alert_frequency_report,
    get_alert_status_report,
    get_daily_average_report
)

# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data(ttl=5)
def load_sql_reports():

    performance = get_system_performance_report()
    daily_monitoring = get_daily_monitoring_report()
    alert_frequency = get_alert_frequency_report()
    alert_status = get_alert_status_report()
    daily_average = get_daily_average_report()

    return (
        performance,
        daily_monitoring,
        alert_frequency,
        alert_status,
        daily_average
    )


# --------------------------------------------------
# LOAD REPORT DATA
# --------------------------------------------------

(
    performance,
    daily_monitoring,
    alert_frequency,
    alert_status,
    daily_average
) = load_sql_reports()


# --------------------------------------------------
# THEME CONFIGURATION
# --------------------------------------------------

theme = st.session_state.get("theme", "Dark")

if theme == "Dark":

    background_color = "#0E1117"
    sidebar_color = "#111827"
    card_color = "#1F2937"
    text_color = "#F9FAFB"
    secondary_text = "#D1D5DB"
    border_color = "#374151"

else:

    background_color = "#F8FAFC"
    sidebar_color = "#E2E8F0"
    card_color = "#FFFFFF"
    text_color = "#1E293B"
    secondary_text = "#475569"
    border_color = "#CBD5E1"


# --------------------------------------------------
# THEME CSS
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {background_color};
        color: {text_color};
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar_color};
    }}

    h1, h2, h3, h4 {{
        color: {text_color} !important;
    }}

    p, span, label {{
        color: {secondary_text};
    }}

    [data-testid="stMetric"] {{
        background-color: {card_color};
        border: 1px solid {border_color};
        padding: 16px;
        border-radius: 12px;
    }}

    [data-testid="stMetricValue"] {{
        color: {text_color};
    }}

    hr {{
        border-color: {border_color};
    }}

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("SQL Reports & Analytics")

st.caption(
    "Historical system performance and alert reports "
    "generated from the ITOps360 SQLite database."
)

st.divider()


# --------------------------------------------------
# SYSTEM PERFORMANCE SUMMARY
# --------------------------------------------------

st.subheader("System Performance Summary")

if performance and performance["total_records"] > 0:

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Monitoring Records",
            value=performance["total_records"]
        )

    with col2:
        st.metric(
            label="Average CPU Usage",
            value=(
                f"{performance['avg_cpu']:.2f}%"
                if performance["avg_cpu"] is not None
                else "N/A"
            )
        )

    with col3:
        st.metric(
            label="Average Memory Usage",
            value=(
                f"{performance['avg_memory']:.2f}%"
                if performance["avg_memory"] is not None
                else "N/A"
            )
        )

    with col4:
        st.metric(
            label="Average Disk Usage",
            value=(
                f"{performance['avg_disk']:.2f}%"
                if performance["avg_disk"] is not None
                else "N/A"
            )
        )

    st.divider()

    st.markdown("#### Maximum Resource Usage")

    max_col1, max_col2, max_col3 = st.columns(3)

    with max_col1:
        st.metric(
            label="Maximum CPU Usage",
            value=(
                f"{performance['max_cpu']:.2f}%"
                if performance["max_cpu"] is not None
                else "N/A"
            )
        )

    with max_col2:
        st.metric(
            label="Maximum Memory Usage",
            value=(
                f"{performance['max_memory']:.2f}%"
                if performance["max_memory"] is not None
                else "N/A"
            )
        )

    with max_col3:
        st.metric(
            label="Maximum Disk Usage",
            value=(
                f"{performance['max_disk']:.2f}%"
                if performance["max_disk"] is not None
                else "N/A"
            )
        )

else:

    st.info(
        "No system performance records are currently available."
    )

st.divider()


# --------------------------------------------------
# DAILY MONITORING REPORT
# --------------------------------------------------

st.subheader("Daily Monitoring Report")

if daily_monitoring:

    daily_monitoring_df = pd.DataFrame(daily_monitoring)

    daily_monitoring_df = daily_monitoring_df.rename(
        columns={
            "monitoring_date": "Monitoring Date",
            "total_records": "Total Records"
        }
    )

    st.markdown("#### Daily Monitoring Records")

    st.dataframe(
        daily_monitoring_df,
        width="stretch",
        hide_index=True
    )

    st.markdown("#### Monitoring Activity Trend")

    monitoring_chart_df = daily_monitoring_df.copy()

    monitoring_chart_df = monitoring_chart_df.sort_values(
        "Monitoring Date"
    )

    monitoring_chart_df = monitoring_chart_df.set_index(
        "Monitoring Date"
    )

    st.bar_chart(
        monitoring_chart_df,
        y="Total Records",
        height=350
    )

else:

    st.info(
        "No daily monitoring records are currently available."
    )

st.divider()


# --------------------------------------------------
# DAILY AVERAGE ANALYSIS
# --------------------------------------------------

st.subheader("Daily Average Analysis")

if daily_average:

    daily_average_df = pd.DataFrame(daily_average)

    daily_average_df = daily_average_df.rename(
        columns={
            "monitoring_date": "Monitoring Date",
            "total_records": "Total Records",
            "avg_cpu": "Average CPU Usage (%)",
            "avg_memory": "Average Memory Usage (%)",
            "avg_disk": "Average Disk Usage (%)"
        }
    )

    st.markdown("#### Daily Resource Usage Averages")

    st.dataframe(
        daily_average_df,
        width="stretch",
        hide_index=True
    )

    st.markdown("#### Daily Performance Trends")

    daily_average_chart_df = daily_average_df.copy()

    daily_average_chart_df = daily_average_chart_df.sort_values(
        "Monitoring Date"
    )

    daily_average_chart_df = daily_average_chart_df.set_index(
        "Monitoring Date"
    )

    daily_average_chart_df = daily_average_chart_df[
        [
            "Average CPU Usage (%)",
            "Average Memory Usage (%)",
            "Average Disk Usage (%)"
        ]
    ]

    st.line_chart(
        daily_average_chart_df,
        height=400
    )

else:

    st.info(
        "No daily average performance records are currently available."
    )

st.divider()


# --------------------------------------------------
# ALERT FREQUENCY REPORT
# --------------------------------------------------

st.subheader("Alert Frequency Report")

if alert_frequency:

    alert_frequency_df = pd.DataFrame(alert_frequency)

    alert_frequency_df = alert_frequency_df.rename(
        columns={
            "alert_date": "Alert Date",
            "total_alerts": "Total Alerts"
        }
    )

    st.markdown("#### Daily Alert Frequency")

    st.dataframe(
        alert_frequency_df,
        width="stretch",
        hide_index=True
    )

    st.markdown("#### Alert Activity Trend")

    alert_frequency_chart_df = alert_frequency_df.copy()

    alert_frequency_chart_df = alert_frequency_chart_df.sort_values(
        "Alert Date"
    )

    alert_frequency_chart_df = alert_frequency_chart_df.set_index(
        "Alert Date"
    )

    st.bar_chart(
        alert_frequency_chart_df,
        y="Total Alerts",
        height=350,
        color="#F59E0B"
    )

else:

    st.info(
        "No alert frequency records are currently available."
    )

st.divider()


# --------------------------------------------------
# ALERT STATUS DISTRIBUTION
# --------------------------------------------------

st.subheader("Alert Status Distribution")

if alert_status:

    alert_status_df = pd.DataFrame(alert_status)

    alert_status_df = alert_status_df.rename(
        columns={
            "current_status": "Alert Status",
            "total_alerts": "Total Alerts",
            "percentage": "Percentage (%)"
        }
    )

    st.markdown("#### Alert Status Summary")

    st.dataframe(
        alert_status_df,
        width="stretch",
        hide_index=True
    )

    st.markdown("#### Alert Status Distribution Chart")

    alert_status_chart_df = alert_status_df.copy()

    alert_status_chart_df = alert_status_chart_df.set_index(
        "Alert Status"
    )

    st.bar_chart(
        alert_status_chart_df,
        y="Total Alerts",
        height=350
    )

    st.markdown("#### Alert Status Percentages")

    percentage_col1, percentage_col2 = st.columns(2)

    for _, record in alert_status_df.iterrows():

        status = str(record["Alert Status"]).strip().lower()

        percentage = record["Percentage (%)"]

        if status == "warning":

            with percentage_col1:

                st.metric(
                    label="Warning Alerts",
                    value=f"{percentage:.2f}%"
                )

        elif status == "critical":

            with percentage_col2:

                st.metric(
                    label="Critical Alerts",
                    value=f"{percentage:.2f}%"
                )

else:

    st.info(
        "No alert status records are currently available."
    )

st.divider()
