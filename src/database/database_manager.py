
import sqlite3

from datetime import datetime

from pathlib import Path

from src.config import (
    is_demo_mode,
    get_database_path
)

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Define the database directory and file
DATABASE_DIR = PROJECT_ROOT / "data"
DATABASE_FILE = DATABASE_DIR / "itops360.db"


def get_database_connection():

    """
    Create and return a connection to the SQLite database
    selected by the active application mode.
    """

    if is_demo_mode():

        database_path = get_database_path()

        database_directory = database_path.parent

    else:

        database_path = DATABASE_FILE

        database_directory = DATABASE_DIR

    database_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(
        database_path,
        timeout=30
    )

    connection.execute("PRAGMA foreign_keys = ON")

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    """
    Create database tables if they do not already exist.
    """

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        # Create system_metrics table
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
                message TEXT NOT NULL
            )
        """)
        # Add metric_id to alerts table if it does not exist
        cursor.execute("PRAGMA table_info(alerts)")
        columns = [column["name"] for column in cursor.fetchall()]

        if "metric_id" not in columns:
            cursor.execute("""
                ALTER TABLE alerts
                ADD COLUMN metric_id INTEGER REFERENCES system_metrics(id)
            """)
        connection.commit()

    finally:
        connection.close()

def save_system_metrics(health_data):
    """
    Save system health metrics to the SQLite database.
    """

    timestamp = datetime.now().isoformat(timespec="seconds")

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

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
            timestamp,
            health_data["cpu"]["usage"],
            health_data["memory"]["usage"],
            health_data["disk"]["usage"],
            health_data["overall_status"]
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_recent_metrics(limit=10):
    """
    Retrieve the most recent system monitoring records.
    """

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM system_metrics
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:
        connection.close()


def save_alert(previous_status, current_status, message, metric_id=None):
    """
    Save a health status change alert to the SQLite database.
    """

    timestamp = datetime.now().isoformat(timespec="seconds")

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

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
            timestamp,
            previous_status,
            current_status,
            message,
            metric_id
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_alert_history(limit=10):
    """
    Retrieve the most recent alert records.
    """

    connection = get_database_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM alerts
            ORDER BY id DESC
            LIMIT ?
        """, (limit,))

        records = cursor.fetchall()

        return [dict(record) for record in records]

    finally:
        connection.close()
