from pathlib import Path

import matplotlib.pyplot as plt

from src.database.database_manager import get_database_connection

from src.database.reporting import get_alert_frequency_report

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the chart output directory
CHARTS_DIR = PROJECT_ROOT / "reports" / "charts"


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

    chart_data = [
        ("cpu_usage", "CPU Usage", "Usage (%)"),
        ("memory_usage", "Memory Usage", "Usage (%)"),
        ("disk_usage", "Disk Usage", "Usage (%)")
    ]

    generated_files = []

    for column, title, ylabel in chart_data:

        values = [record[column] for record in records]

        figure, axis = plt.subplots(figsize=(10, 5))

        axis.plot(
            timestamps,
            values,
            marker="o",
            linewidth=2
        )

        axis.set_title(title)
        axis.set_xlabel("Timestamp")
        axis.set_ylabel(ylabel)

        axis.grid(True)
        figure.autofmt_xdate()
        figure.tight_layout()

        output_file = CHARTS_DIR / f"{column}.png"

        figure.savefig(output_file)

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

    # Extract alert dates and counts
    alert_dates = [record["alert_date"] for record in records]
    total_alerts = [record["total_alerts"] for record in records]

    # Create the bar chart
    figure, axis = plt.subplots(figsize=(10, 5))

    axis.bar(alert_dates, total_alerts)

    axis.set_title("Alert Frequency")
    axis.set_xlabel("Alert Date")
    axis.set_ylabel("Total Alerts")

    axis.grid(axis="y")
    figure.tight_layout()

    CHARTS_DIR.mkdir(parents=True, exist_ok=True)
    # Save the chart
    output_file = CHARTS_DIR / "alert_frequency.png"

    figure.savefig(output_file)

    plt.close(figure)

    return output_file