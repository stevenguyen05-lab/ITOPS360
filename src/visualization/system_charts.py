from pathlib import Path
import math

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from src.database.database_manager import get_database_connection

from src.database.reporting import (
    get_alert_frequency_report,
    get_alert_status_report
)


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the chart output directory
CHARTS_DIR = PROJECT_ROOT / "reports" / "charts"

# Define chart styling settings
CHART_SIZE = (12, 6)
CHART_DPI = 150

CPU_WARNING_THRESHOLD = 80
CPU_CRITICAL_THRESHOLD = 90

MAX_TIMESTAMP_LABELS = 8


def generate_system_usage_charts():
    """
    Generate CPU, memory, and disk usage line charts.
    """

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                timestamp,
                cpu_usage,
                memory_usage,
                disk_usage
            FROM system_metrics
            ORDER BY timestamp ASC
        """)

        records = cursor.fetchall()

    finally:
        connection.close()

    # Stop if there is no monitoring data
    if not records:
        return []

    # Create the output directory
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Extract data from database records
    timestamps = [record["timestamp"] for record in records]

    # Use numeric positions to control timestamp labels
    x_positions = list(range(len(timestamps)))

    chart_data = [
        ("cpu_usage", "CPU Usage", "Usage (%)"),
        ("memory_usage", "Memory Usage", "Usage (%)"),
        ("disk_usage", "Disk Usage", "Usage (%)")
    ]

    # Select a limited number of timestamp labels
    label_step = max(
        1,
        math.ceil(len(timestamps) / MAX_TIMESTAMP_LABELS)
    )

    tick_positions = x_positions[::label_step]

    if tick_positions[-1] != x_positions[-1]:
        tick_positions.append(x_positions[-1])

    generated_files = []

    for column, title, ylabel in chart_data:

        values = [record[column] for record in records]

        figure, axis = plt.subplots(figsize=CHART_SIZE)

        axis.plot(
            x_positions,
            values,
            marker="o",
            markersize=5,
            linewidth=2,
            label=title
        )

        # Add CPU warning and critical thresholds
        if column == "cpu_usage":

            axis.axhline(
                y=CPU_WARNING_THRESHOLD,
                linestyle="--",
                linewidth=1.5,
                label="Warning (80%)"
            )

            axis.axhline(
                y=CPU_CRITICAL_THRESHOLD,
                linestyle="--",
                linewidth=1.5,
                label="Critical (90%)"
            )

            axis.legend(loc="best")

        axis.set_title(title, fontsize=16, fontweight="bold")
        axis.set_xlabel("Timestamp")
        axis.set_ylabel(ylabel)

        axis.set_xticks(tick_positions)

        axis.set_xticklabels(
            [timestamps[index] for index in tick_positions],
            rotation=30,
            ha="right"
        )

        axis.yaxis.set_major_formatter(
            PercentFormatter(xmax=100)
        )

        axis.set_ylim(0, 100)
        axis.grid(
            True,
            axis="y",
            linestyle="--",
            alpha=0.4
        )

        figure.tight_layout()

        output_file = CHARTS_DIR / f"{column}.png"

        figure.savefig(
            output_file,
            dpi=CHART_DPI,
            bbox_inches="tight"
        )

        plt.close(figure)

        generated_files.append(output_file)

    return generated_files


def generate_alert_frequency_chart():
    """
    Generate a bar chart showing daily alert frequency.
    """

    records = get_alert_frequency_report()

    if not records:
        return None

    # Sort alert records by date
    records = sorted(
        records,
        key=lambda record: record["alert_date"]
    )

    # Extract alert dates and counts
    alert_dates = [record["alert_date"] for record in records]

    total_alerts = [
        record["total_alerts"] for record in records
    ]

    # Create the output directory
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Create the bar chart
    figure, axis = plt.subplots(figsize=CHART_SIZE)

    bars = axis.bar(
        alert_dates,
        total_alerts,
        width=0.6
    )

    axis.bar_label(
        bars,
        padding=4,
        fontsize=10
    )

    axis.set_title(
        "Daily Alert Frequency",
        fontsize=16,
        fontweight="bold"
    )

    axis.set_xlabel("Alert Date")
    axis.set_ylabel("Total Alerts")

    axis.grid(
        True,
        axis="y",
        linestyle="--",
        alpha=0.4
    )

    axis.set_axisbelow(True)

    figure.autofmt_xdate()
    figure.tight_layout()

    # Save the chart
    output_file = CHARTS_DIR / "alert_frequency.png"

    figure.savefig(
        output_file,
        dpi=CHART_DPI,
        bbox_inches="tight"
    )

    plt.close(figure)

    return output_file



def generate_alert_status_distribution_chart():
    """
    Generate a horizontal bar chart showing alert counts
    and percentages by alert status.
    """

    records = get_alert_status_report()

    if not records:
        return None

    # Extract actual alert statuses and report values
    statuses = [
        record["current_status"] for record in records
    ]

    total_alerts = [
        record["total_alerts"] for record in records
    ]

    percentages = [
        record["percentage"] for record in records
    ]

    # Create the output directory
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    # Create the horizontal bar chart
    figure, axis = plt.subplots(figsize=CHART_SIZE)

    bars = axis.barh(
        statuses,
        total_alerts,
        height=0.5
    )

    # Display count and percentage beside each bar
    for bar, count, percentage in zip(
        bars,
        total_alerts,
        percentages
    ):

        axis.annotate(
            f"{count} alerts ({percentage:.1f}%)",
            xy=(
                bar.get_width(),
                bar.get_y() + bar.get_height() / 2
            ),
            xytext=(8, 0),
            textcoords="offset points",
            va="center",
            fontsize=10
        )

    axis.set_title(
        "Alert Status Distribution",
        fontsize=16,
        fontweight="bold"
    )

    axis.set_xlabel("Total Alerts")
    axis.set_ylabel("Alert Status")

    # Leave space for labels beside the bars
    axis.set_xlim(
        0,
        max(total_alerts) * 1.5
    )

    axis.grid(
        True,
        axis="x",
        linestyle="--",
        alpha=0.4
    )

    axis.set_axisbelow(True)

    figure.tight_layout()

    # Save the chart
    output_file = (
        CHARTS_DIR / "alert_status_distribution.png"
    )

    figure.savefig(
        output_file,
        dpi=CHART_DPI,
        bbox_inches="tight"
    )

    plt.close(figure)

    return output_file
