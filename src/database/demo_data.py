import random
import sqlite3

from datetime import datetime, timedelta
from pathlib import Path

from src.monitoring.cpu_monitor import get_cpu_status
from src.monitoring.memory_monitor import get_memory_status
from src.monitoring.disk_monitor import get_disk_status
from src.monitoring.health_check import get_overall_status


# --------------------------------------------------
# DEMO DATA CONFIGURATION
# --------------------------------------------------

DEMO_DAYS = 30
RECORDS_PER_DAY = 24
TOTAL_RECORDS = DEMO_DAYS * RECORDS_PER_DAY

RANDOM_SEED = 42

HEALTHY_RECORDS = 576
WARNING_RECORDS = 108
CRITICAL_RECORDS = 36


# --------------------------------------------------
# SYSTEM HEALTH ASSESSMENT
# --------------------------------------------------

def determine_system_status(cpu_usage, memory_usage, disk_usage):

    cpu_status = get_cpu_status(cpu_usage)

    memory_status = get_memory_status(memory_usage)

    disk_status = get_disk_status(disk_usage)

    return get_overall_status(
        cpu_status,
        memory_status,
        disk_status
    )


# --------------------------------------------------
# SYNTHETIC METRICS GENERATOR
# --------------------------------------------------

def generate_demo_metrics(end_date=None):

    """
    Generate 30 days of synthetic system monitoring data.
    """

    rng = random.Random(RANDOM_SEED)

    if end_date is None:
        end_date = datetime.now()

    end_date = end_date.replace(
        hour=0,
        minute=0,
        second=0,
        microsecond=0
    )

    start_date = end_date - timedelta(days=DEMO_DAYS)

    statuses = (
        ["Healthy"] * HEALTHY_RECORDS
        + ["Warning"] * WARNING_RECORDS
        + ["Critical"] * CRITICAL_RECORDS
    )

    rng.shuffle(statuses)

    records = []

    for index, target_status in enumerate(statuses):

        timestamp = start_date + timedelta(hours=index)

        cpu_usage = round(rng.uniform(15, 75), 2)

        memory_usage = round(rng.uniform(35, 78), 2)

        disk_usage = round(rng.uniform(25, 75), 2)

        if target_status == "Warning":

            affected_resource = rng.choice(
                ["cpu", "memory", "disk"]
            )

            warning_usage = round(
                rng.uniform(80, 89.9),
                2
            )

            if affected_resource == "cpu":
                cpu_usage = warning_usage

            elif affected_resource == "memory":
                memory_usage = warning_usage

            else:
                disk_usage = warning_usage

        elif target_status == "Critical":

            affected_resource = rng.choice(
                ["cpu", "memory", "disk"]
            )

            critical_usage = round(
                rng.uniform(90, 99.9),
                2
            )

            if affected_resource == "cpu":
                cpu_usage = critical_usage

            elif affected_resource == "memory":
                memory_usage = critical_usage

            else:
                disk_usage = critical_usage

        overall_status = determine_system_status(
            cpu_usage,
            memory_usage,
            disk_usage
        )

        records.append({
            "timestamp": timestamp.isoformat(
                timespec="seconds"
            ),
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "disk_usage": disk_usage,
            "overall_status": overall_status
        })

    return records

# --------------------------------------------------
# SYNTHETIC ALERT GENERATOR
# --------------------------------------------------

def generate_demo_alerts(metrics):

    """
    Generate synthetic alerts from system health transitions.
    """

    alerts = []

    previous_status = None

    for metric_index, metric in enumerate(metrics):

        current_status = metric["overall_status"]

        if previous_status is None:

            previous_status = current_status

            continue

        if current_status != previous_status:

            if current_status == "Critical":

                message = (
                    "DEMO ALERT: System health reached "
                    "Critical status."
                )

            elif current_status == "Warning":

                message = (
                    "DEMO ALERT: System health changed "
                    "to Warning status."
                )

            else:

                message = (
                    "DEMO RECOVERY: System health "
                    "returned to Healthy status."
                )

            alerts.append({
                "timestamp": metric["timestamp"],
                "previous_status": previous_status,
                "current_status": current_status,
                "message": message,
                "metric_index": metric_index
            })

        previous_status = current_status

    return alerts

# --------------------------------------------------
# DEMO DATABASE CONFIGURATION
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DEMO_DATABASE_FILE = (
    PROJECT_ROOT / "data" / "itops360_demo.db"
)

LOCAL_DATABASE_FILE = (
    PROJECT_ROOT / "data" / "itops360.db"
)


# --------------------------------------------------
# DEMO DATABASE INITIALIZATION
# --------------------------------------------------

def initialize_demo_database(database_path=None):

    """
    Initialize an isolated SQLite database
    with synthetic monitoring data.
    """

    if database_path is None:
        database_path = DEMO_DATABASE_FILE

    database_path = Path(database_path).resolve()

    if database_path == LOCAL_DATABASE_FILE.resolve():

        raise ValueError(
            "Demo initialization cannot use the local database."
        )

    if (
        database_path.exists()
        and LOCAL_DATABASE_FILE.exists()
        and database_path.samefile(LOCAL_DATABASE_FILE)
    ):

        raise ValueError(
            "Demo database must be isolated from the local database."
        )

    database_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        database_path,
        timeout=30
    )

    try:

        connection.execute("PRAGMA foreign_keys = ON")

        connection.execute("BEGIN IMMEDIATE")

        cursor = connection.cursor()

        # Create system metrics table

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS system_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                cpu_usage REAL NOT NULL,
                memory_usage REAL NOT NULL,
                disk_usage REAL NOT NULL,
                overall_status TEXT NOT NULL
            )
        """)

        # Create alerts table

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                previous_status TEXT,
                current_status TEXT NOT NULL,
                message TEXT NOT NULL,
                metric_id INTEGER REFERENCES system_metrics(id)
            )
        """)

        # Check existing database contents

        metric_count = cursor.execute("""
            SELECT COUNT(*) FROM system_metrics
        """).fetchone()[0]

        alert_count = cursor.execute("""
            SELECT COUNT(*) FROM alerts
        """).fetchone()[0]

        if metric_count > 0 or alert_count > 0:

            expected_alert_count = len(
                generate_demo_alerts(
                    generate_demo_metrics()
                )
            )

            linked_alert_count = cursor.execute("""
                SELECT COUNT(*)
                FROM alerts
                INNER JOIN system_metrics
                    ON alerts.metric_id = system_metrics.id
                WHERE alerts.timestamp = system_metrics.timestamp
                    AND alerts.current_status = system_metrics.overall_status
            """).fetchone()[0]

            foreign_key_violations = cursor.execute(
                "PRAGMA foreign_key_check"
            ).fetchall()

            if (
                metric_count == TOTAL_RECORDS
                and alert_count == expected_alert_count
                and linked_alert_count == alert_count
                and not foreign_key_violations
            ):

                connection.commit()

                return {
                    "database_path": str(database_path),
                    "total_metrics": metric_count,
                    "total_alerts": alert_count,
                    "initialized": False
                }

            raise RuntimeError(
                "Demo database contains incomplete or invalid data. "
                "Existing records will not be overwritten."
            )

        # Generate synthetic data

        metrics = generate_demo_metrics()

        alerts = generate_demo_alerts(metrics)

        metric_ids = []

        # Insert monitoring records

        for metric in metrics:

            cursor.execute("""
                INSERT INTO system_metrics (
                    timestamp,
                    cpu_usage,
                    memory_usage,
                    disk_usage,
                    overall_status
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                metric["timestamp"],
                metric["cpu_usage"],
                metric["memory_usage"],
                metric["disk_usage"],
                metric["overall_status"]
            ))

            metric_ids.append(cursor.lastrowid)

        # Insert linked alerts

        for alert in alerts:

            metric_id = metric_ids[
                alert["metric_index"]
            ]

            cursor.execute("""
                INSERT INTO alerts (
                    timestamp,
                    previous_status,
                    current_status,
                    message,
                    metric_id
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                alert["timestamp"],
                alert["previous_status"],
                alert["current_status"],
                alert["message"],
                metric_id
            ))

        connection.commit()

        return {
            "database_path": str(database_path),
            "total_metrics": len(metrics),
            "total_alerts": len(alerts),
            "initialized": True
        }

    except Exception:

        connection.rollback()

        raise

    finally:

        connection.close()
