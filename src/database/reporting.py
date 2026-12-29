
from src.database.database_manager import get_database_connection


def get_system_performance_report():
    """
    Generate a summary of system performance metrics.
    """

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*) AS total_records,
                ROUND(AVG(cpu_usage), 2) AS avg_cpu,
                ROUND(AVG(memory_usage), 2) AS avg_memory,
                ROUND(AVG(disk_usage), 2) AS avg_disk,
                MAX(cpu_usage) AS max_cpu,
                MAX(memory_usage) AS max_memory,
                MAX(disk_usage) AS max_disk
            FROM system_metrics
        """)

        record = cursor.fetchone()

        return dict(record)

    finally:
        connection.close()
def get_daily_monitoring_report():

    """
    Generate a daily summary of system monitoring records.
    """

    connection = get_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""

            SELECT

                date(timestamp) AS monitoring_date,

                COUNT(*) AS total_records

            FROM system_metrics

            GROUP BY date(timestamp)

            ORDER BY monitoring_date DESC

        """)

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:

        connection.close()

def get_alert_frequency_report():

    """
    Generate a daily summary of alert records.
    """

    connection = get_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""

            SELECT

                date(timestamp) AS alert_date,

                COUNT(*) AS total_alerts

            FROM alerts

            GROUP BY date(timestamp)

            ORDER BY alert_date DESC

        """)

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:

        connection.close()

def get_alert_status_report():

    """
    Generate a summary of alerts grouped by status.
    """

    connection = get_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""

            SELECT

                current_status,

                COUNT(*) AS total_alerts,

                ROUND(

                    COUNT(*) * 100.0 /

                    (SELECT COUNT(*) FROM alerts),

                    2

                ) AS percentage

            FROM alerts

            GROUP BY current_status

            ORDER BY total_alerts DESC

        """)

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:

        connection.close()

def get_daily_average_report():

    """
    Generate a daily average report of system performance.
    """

    connection = get_database_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""

            SELECT

                date(timestamp) AS monitoring_date,

                COUNT(*) AS total_records,

                ROUND(AVG(cpu_usage), 2) AS avg_cpu,

                ROUND(AVG(memory_usage), 2) AS avg_memory,

                ROUND(AVG(disk_usage), 2) AS avg_disk

            FROM system_metrics

            GROUP BY date(timestamp)

            ORDER BY monitoring_date DESC

        """)

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:

        connection.close()
