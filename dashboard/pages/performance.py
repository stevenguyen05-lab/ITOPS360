import sys

from pathlib import Path

import pandas as pd

import streamlit as st


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:

    sys.path.insert(0, str(PROJECT_ROOT))

# --------------------------------------------------
# SHARED DASHBOARD THEME
# --------------------------------------------------

from dashboard.theme import get_performance_chart_colors

# --------------------------------------------------
# IMPORT DATABASE FUNCTIONS
# --------------------------------------------------

from src.database.database_manager import get_recent_metrics

from src.database.reporting import (
    get_system_performance_report,
    get_daily_average_report
)

# --------------------------------------------------
# SHARED DASHBOARD STYLING
# --------------------------------------------------


# --------------------------------------------------
# PERFORMANCE CHART COLORS
# --------------------------------------------------

cpu_color, memory_color, disk_color = get_performance_chart_colors()


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("Performance Monitoring")

st.markdown(
    "Detailed analysis of CPU, memory, and disk performance."
)

st.divider()


# --------------------------------------------------
# LOAD DATABASE DATA
# --------------------------------------------------

@st.cache_data(ttl=5)
def load_metrics():

    return get_recent_metrics(limit=100)


@st.cache_data(ttl=5)
def load_performance_report():

    return get_system_performance_report()


@st.cache_data(ttl=5)
def load_daily_averages():

    return get_daily_average_report()


metrics = load_metrics()

performance_report = load_performance_report()

daily_averages = load_daily_averages()


# --------------------------------------------------
# PERFORMANCE KPIs
# --------------------------------------------------

st.subheader("Performance KPIs")

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

kpi_col1.metric(
    label="Total Monitoring Records",
    value=performance_report["total_records"]
)

kpi_col2.metric(
    label="Average CPU Usage",
    value=(
        f"{performance_report['avg_cpu']:.2f}%"
        if performance_report["avg_cpu"] is not None
        else "N/A"
    )
)

kpi_col3.metric(
    label="Average Memory Usage",
    value=(
        f"{performance_report['avg_memory']:.2f}%"
        if performance_report["avg_memory"] is not None
        else "N/A"
    )
)

kpi_col4.metric(
    label="Average Disk Usage",
    value=(
        f"{performance_report['avg_disk']:.2f}%"
        if performance_report["avg_disk"] is not None
        else "N/A"
    )
)

st.divider()


# --------------------------------------------------
# MAXIMUM RESOURCE USAGE
# --------------------------------------------------

st.subheader("Maximum Resource Usage")

max_col1, max_col2, max_col3 = st.columns(3)

max_col1.metric(
    label="Maximum CPU Usage",
    value=(
        f"{performance_report['max_cpu']:.1f}%"
        if performance_report["max_cpu"] is not None
        else "N/A"
    )
)

max_col2.metric(
    label="Maximum Memory Usage",
    value=(
        f"{performance_report['max_memory']:.1f}%"
        if performance_report["max_memory"] is not None
        else "N/A"
    )
)

max_col3.metric(
    label="Maximum Disk Usage",
    value=(
        f"{performance_report['max_disk']:.1f}%"
        if performance_report["max_disk"] is not None
        else "N/A"
    )
)

st.divider()


# --------------------------------------------------
# PERFORMANCE TRENDS
# --------------------------------------------------

st.subheader("Performance Trends")

if metrics:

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
        color=[cpu_color, memory_color, disk_color],
        height=400
    )

else:

    st.info("No performance history available.")


st.divider()


# --------------------------------------------------
# DAILY PERFORMANCE ANALYSIS
# --------------------------------------------------

st.subheader("Daily Performance Analysis")

if daily_averages:

    daily_df = pd.DataFrame(daily_averages)

    daily_df = daily_df.sort_values("monitoring_date")

    daily_chart_data = daily_df.set_index("monitoring_date")[
        ["avg_cpu", "avg_memory", "avg_disk"]
    ]

    st.line_chart(
        daily_chart_data,
        color=[cpu_color, memory_color, disk_color],
        height=350
    )

    st.dataframe(
        daily_df,
        hide_index=True,
        width="stretch"
    )

else:

    st.info("No daily performance records available.")


st.divider()


# --------------------------------------------------
# RECENT PERFORMANCE RECORDS
# --------------------------------------------------

st.subheader("Recent Performance Records")

if metrics:

    records_df = pd.DataFrame(metrics)

    display_columns = [
        "timestamp",
        "cpu_usage",
        "memory_usage",
        "disk_usage",
        "overall_status"
    ]

    st.dataframe(
        records_df[display_columns],
        hide_index=True,
        width="stretch"
    )

else:

    st.info("No monitoring records available.")