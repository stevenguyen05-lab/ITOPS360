
import unittest
import tempfile
import sqlite3

from pathlib import Path
from unittest.mock import patch

import src.database.database_manager as database_manager


class TestDatabaseManager(unittest.TestCase):

    def setUp(self):
        # Create a temporary directory for testing
        self.temp_dir = tempfile.TemporaryDirectory()

        self.temp_path = Path(self.temp_dir.name)
        self.db_path = self.temp_path / "test_itops360.db"

        # Redirect database paths to the temporary directory
        self.directory_patcher = patch.object(
            database_manager, "DATABASE_DIR", self.temp_path
        )

        self.file_patcher = patch.object(
            database_manager, "DATABASE_FILE", self.db_path
        )

        self.directory_patcher.start()
        self.file_patcher.start()

        # Initialize the temporary database
        database_manager.initialize_database()

    def tearDown(self):
        # Restore original database paths
        self.directory_patcher.stop()
        self.file_patcher.stop()

        # Remove the temporary directory
        self.temp_dir.cleanup()

    def test_database_connection(self):
        connection = database_manager.get_database_connection()

        self.assertIsNotNone(connection)

        connection.close()

    def test_foreign_keys_are_enabled(self):
        connection = database_manager.get_database_connection()

        try:
            foreign_keys = connection.execute(
                "PRAGMA foreign_keys"
            ).fetchone()[0]

            self.assertEqual(foreign_keys, 1)

        finally:
            connection.close()

    def test_initialize_database(self):
        connection = database_manager.get_database_connection()

        tables = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

        table_names = [table["name"] for table in tables]

        self.assertIn("system_metrics", table_names)
        self.assertIn("alerts", table_names)
        columns = connection.execute(
            "PRAGMA table_info(alerts)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        self.assertIn("metric_id", column_names)

        connection.close()

    def test_initialize_database_is_idempotent(self):
        database_manager.initialize_database()
        database_manager.initialize_database()

        connection = database_manager.get_database_connection()

        columns = connection.execute(
            "PRAGMA table_info(alerts)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        self.assertEqual(column_names.count("metric_id"), 1)

        connection.close()

    def test_save_and_get_metrics(self):
        health_data = {
            "cpu": {"usage": 45.5},
            "memory": {"usage": 70.2},
            "disk": {"usage": 60.1},
            "overall_status": "Healthy"
        }

        record_id = database_manager.save_system_metrics(health_data)

        records = database_manager.get_recent_metrics()

        self.assertEqual(record_id, 1)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["cpu_usage"], 45.5)
        self.assertEqual(records[0]["overall_status"], "Healthy")

    def test_save_and_get_alert(self):
        alert_id = database_manager.save_alert(
            "Healthy",
            "Warning",
            "Test warning alert."
        )

        alerts = database_manager.get_alert_history()

        self.assertEqual(alert_id, 1)
        self.assertEqual(len(alerts), 1)
        self.assertEqual(alerts[0]["previous_status"], "Healthy")
        self.assertEqual(alerts[0]["current_status"], "Warning")
        self.assertEqual(alerts[0]["message"], "Test warning alert.")
        self.assertIsNone(alerts[0]["metric_id"])

    def test_save_alert_with_metric_id(self):
        health_data = {
            "cpu": {"usage": 90.0},
            "memory": {"usage": 70.0},
            "disk": {"usage": 60.0},
            "overall_status": "Critical"
        }

        metric_id = database_manager.save_system_metrics(health_data)

        alert_id = database_manager.save_alert(
            "Healthy",
            "Critical",
            "Test critical alert.",
            metric_id
        )

        alerts = database_manager.get_alert_history()

        self.assertEqual(alert_id, 1)
        self.assertEqual(alerts[0]["metric_id"], metric_id)

    def test_save_alert_with_invalid_metric_id(self):
        connection = database_manager.get_database_connection()

        try:
            with self.assertRaises(sqlite3.IntegrityError):
                connection.execute("""
                    INSERT INTO alerts (
                        timestamp,
                        previous_status,
                        current_status,
                        message,
                        metric_id
                    )
                    VALUES (
                        '2026-12-24T17:30:00',
                        'Healthy',
                        'Critical',
                        'Foreign key test',
                        -1
                    )
                """)

        finally:
            connection.rollback()
            connection.close()

    def test_get_recent_metrics_limit(self):
        for usage in [30.0, 40.0, 50.0]:
            health_data = {
                "cpu": {"usage": usage},
                "memory": {"usage": 60.0},
                "disk": {"usage": 20.0},
                "overall_status": "Healthy"
            }

            database_manager.save_system_metrics(health_data)

        records = database_manager.get_recent_metrics(limit=2)

        self.assertEqual(len(records), 2)
        self.assertEqual(records[0]["cpu_usage"], 50.0)


if __name__ == "__main__":
    unittest.main()
