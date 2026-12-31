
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
# DATABASE AND REPORTING IMPORTS
# --------------------------------------------------

from src.database.database_manager import (
    get_database_connection,
    get_alert_history
)

from src.database.reporting import (
    get_alert_frequency_report,
    get_alert_status_report
)


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data(ttl=5)
def load_alert_data():

    alert_history = get_alert_history(limit=100)

    alert_frequency = get_alert_frequency_report()

    alert_status = get_alert_status_report()

    return (
        alert_history,
        alert_frequency,
        alert_status
    )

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
    border_color = "#374151"

else:

    background_color = "#F8FAFC"
    sidebar_color = "#E2E8F0"
    card_color = "#FFFFFF"

    text_color = "#1E293B"
    secondary_text_color = "#475569"
    border_color = "#CBD5E1"


warning_color = "#F59E0B"
critical_color = "#EF4444"
success_color = "#10B981"


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: {background_color};
        color: {text_color};
    }}

    h1, h2, h3, h4 {{
        color: {text_color};
    }}

    p, span, label {{
        color: {secondary_text_color};
    }}

    [data-testid="stSidebar"] {{
        background-color: {sidebar_color};
    }}

    [data-testid="stMetric"] {{
        background-color: {card_color};
        border: 1px solid {border_color};
        padding: 18px;
        border-radius: 12px;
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

st.title("🚨 Alerts & Events")

st.caption(
    "Monitor system health alerts, "
    "historical events, and related performance metrics."
)

st.divider()


# --------------------------------------------------
# LOAD ALERT DATA
# --------------------------------------------------

alert_history, alert_frequency, alert_status = load_alert_data()


# --------------------------------------------------
# ALERT STATUS COUNTS
# --------------------------------------------------

status_counts = {
    str(record["current_status"]).strip().lower():
    int(record["total_alerts"] or 0)
    for record in alert_status
}

total_alerts = sum(status_counts.values())

warning_alerts = status_counts.get("warning", 0)

critical_alerts = status_counts.get("critical", 0)


# --------------------------------------------------
# ALERT OVERVIEW
# --------------------------------------------------

st.subheader("Alert Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Total Alerts",
        value=total_alerts
    )

with col2:
    st.metric(
        label="Warning Alerts",
        value=warning_alerts
    )

with col3:
    st.metric(
        label="Critical Alerts",
        value=critical_alerts
    )

st.divider()


# --------------------------------------------------
# ALERT HISTORY
# --------------------------------------------------

st.subheader("Alert History")

if alert_history:

    alert_df = pd.DataFrame(alert_history)

    # Status Filter
    available_statuses = ["All"] + sorted(
        alert_df["current_status"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_status = st.selectbox(
        "Filter by Alert Status",
        options=available_statuses
    )

    # Apply Status Filter
    if selected_status != "All":

        filtered_alert_df = alert_df[
            alert_df["current_status"] == selected_status
        ]

    else:

        filtered_alert_df = alert_df.copy()

    # Select Display Columns
    display_columns = [
        "id",
        "timestamp",
        "previous_status",
        "current_status",
        "message"
    ]

    display_df = filtered_alert_df[display_columns].copy()

    display_df = display_df.rename(
        columns={
            "id": "Alert ID",
            "timestamp": "Timestamp",
            "previous_status": "Previous Status",
            "current_status": "Current Status",
            "message": "Message"
        }
    )

    # Display Alert History
    st.dataframe(
        display_df,
        width="stretch",
        hide_index=True
    )

    st.caption(
        f"Displaying {len(display_df)} of "
        f"{len(alert_df)} recent alerts."
    )

else:

    st.info("No alert records are currently available.")

st.divider()


# --------------------------------------------------
# ALERT FREQUENCY ANALYSIS
# --------------------------------------------------

st.subheader("Alert Frequency Analysis")

if alert_frequency:

    frequency_df = pd.DataFrame(alert_frequency)

    # Sort dates in ascending order
    frequency_df = frequency_df.sort_values(
        by="alert_date",
        ascending=True
    )

    # Prepare chart data
    frequency_chart_df = frequency_df.set_index(
        "alert_date"
    )[["total_alerts"]]

    # Display alert frequency chart
    st.bar_chart(
        frequency_chart_df,
        height=350,
        color=warning_color
    )

    st.caption(
        "Daily distribution of historical system alerts."
    )

else:

    st.info("No alert frequency data is currently available.")

st.divider()


# --------------------------------------------------
# RELATED SYSTEM METRICS
# --------------------------------------------------

st.subheader("Related System Metrics")

@st.cache_data(ttl=5)
def load_related_alert_metrics():

    connection = get_database_connection()

    try:

        query = """
            SELECT
                alerts.id AS alert_id,
                alerts.timestamp AS alert_timestamp,
                alerts.previous_status,
                alerts.current_status,
                alerts.message,
                alerts.metric_id,
                system_metrics.cpu_usage,
                system_metrics.memory_usage,
                system_metrics.disk_usage,
                system_metrics.overall_status

            FROM alerts

            LEFT JOIN system_metrics
                ON alerts.metric_id = system_metrics.id

            ORDER BY alerts.id DESC

            LIMIT 100
        """

        records = connection.execute(query).fetchall()

        return [dict(record) for record in records]

    finally:

        connection.close()


related_metrics = load_related_alert_metrics()

if related_metrics:

    related_df = pd.DataFrame(related_metrics)

    display_related_df = related_df[
        [
            "alert_id",
            "alert_timestamp",
            "current_status",
            "cpu_usage",
            "memory_usage",
            "disk_usage",
            "overall_status"
        ]
    ].copy()

    display_related_df = display_related_df.rename(
        columns={
            "alert_id": "Alert ID",
            "alert_timestamp": "Alert Timestamp",
            "current_status": "Alert Status",
            "cpu_usage": "CPU Usage (%)",
            "memory_usage": "Memory Usage (%)",
            "disk_usage": "Disk Usage (%)",
            "overall_status": "System Status"
        }
    )

    st.dataframe(
        display_related_df,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "System metrics linked to historical alerts. "
        "N/A indicates that no related metric is available."
    )

else:

    st.info("No related system metrics are currently available.")

st.divider()