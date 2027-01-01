import sqlite3
import tempfile
import unittest

from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import patch

from src.database.demo_data import (
    TOTAL_RECORDS,
    LOCAL_DATABASE_FILE,
    generate_demo_metrics,
    generate_demo_alerts,
    initialize_demo_database
)


class TestDemoData(unittest.TestCase):

    def setUp(self):

        self.temp_directory = tempfile.TemporaryDirectory()

        self.database_path = (
            Path(self.temp_directory.name) / "test_demo.db"
        )

        self.end_date = datetime(2026, 12, 31)

    def tearDown(self):

        self.temp_directory.cleanup()

    # --------------------------------------------------
    # SYNTHETIC METRICS TESTS
    # --------------------------------------------------

    def test_generate_demo_metrics_count_and_distribution(self):

        metrics = generate_demo_metrics(self.end_date)

        self.assertEqual(len(metrics), TOTAL_RECORDS)

        distribution = Counter(
            metric["overall_status"]
            for metric in metrics
        )

        self.assertEqual(distribution["Healthy"], 576)
        self.assertEqual(distribution["Warning"], 108)
        self.assertEqual(distribution["Critical"], 36)

    def test_generate_demo_metrics_timestamps_and_values(self):

        metrics = generate_demo_metrics(self.end_date)

        expected_start = self.end_date - timedelta(days=30)

        for index, metric in enumerate(metrics):

            expected_timestamp = (
                expected_start + timedelta(hours=index)
            )

            self.assertEqual(
                metric["timestamp"],
                expected_timestamp.isoformat(timespec="seconds")
            )

            for resource in (
                "cpu_usage",
                "memory_usage",
                "disk_usage"
            ):

                self.assertGreaterEqual(metric[resource], 0)

                self.assertLessEqual(metric[resource], 100)

    # --------------------------------------------------
    # SYNTHETIC ALERT TESTS
    # --------------------------------------------------

    def test_generate_demo_alerts_transitions(self):

        metrics = generate_demo_metrics(self.end_date)

        alerts = generate_demo_alerts(metrics)

        expected_indices = [
            index
            for index in range(1, len(metrics))
            if metrics[index]["overall_status"]
            != metrics[index - 1]["overall_status"]
        ]

        self.assertEqual(
            [alert["metric_index"] for alert in alerts],
            expected_indices
        )

        for alert in alerts:

            index = alert["metric_index"]

            self.assertEqual(
                alert["previous_status"],
                metrics[index - 1]["overall_status"]
            )

            self.assertNotEqual(
                alert["previous_status"],
                alert["current_status"]
            )

    def test_generate_demo_alerts_metric_linkage(self):

        metrics = generate_demo_metrics(self.end_date)

        alerts = generate_demo_alerts(metrics)

        for alert in alerts:

            metric = metrics[alert["metric_index"]]

            self.assertEqual(
                alert["timestamp"],
                metric["timestamp"]
            )

            self.assertEqual(
                alert["current_status"],
                metric["overall_status"]
            )

    # --------------------------------------------------
    # DATABASE INITIALIZATION TESTS
    # --------------------------------------------------

    def test_initialize_demo_database(self):

        result = initialize_demo_database(
            self.database_path
        )

        self.assertTrue(result["initialized"])

        self.assertTrue(self.database_path.exists())

        self.assertEqual(result["total_metrics"], 720)

        self.assertEqual(
            result["total_alerts"],
            len(generate_demo_alerts(generate_demo_metrics()))
        )

    def test_demo_database_schema(self):

        initialize_demo_database(self.database_path)

        connection = sqlite3.connect(self.database_path)

        try:

            tables = connection.execute("""
                SELECT name
                FROM sqlite_master
                WHERE type = 'table'
            """).fetchall()

            table_names = {
                table[0] for table in tables
            }

            self.assertIn("system_metrics", table_names)

            self.assertIn("alerts", table_names)

            foreign_keys = connection.execute(
                "PRAGMA foreign_key_list(alerts)"
            ).fetchall()

            self.assertTrue(
                any(
                    key[2] == "system_metrics"
                    and key[3] == "metric_id"
                    and key[4] == "id"
                    for key in foreign_keys
                )
            )

        finally:

            connection.close()

    def test_demo_database_integrity(self):

        initialize_demo_database(self.database_path)

        connection = sqlite3.connect(self.database_path)

        try:

            violations = connection.execute(
                "PRAGMA foreign_key_check"
            ).fetchall()

            integrity = connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()[0]

            total_alerts = connection.execute("""
                SELECT COUNT(*) FROM alerts
            """).fetchone()[0]

            linked_alerts = connection.execute("""
                SELECT COUNT(*)
                FROM alerts
                INNER JOIN system_metrics
                    ON alerts.metric_id = system_metrics.id
                WHERE alerts.timestamp = system_metrics.timestamp
                    AND alerts.current_status = system_metrics.overall_status
            """).fetchone()[0]

            self.assertEqual(violations, [])

            self.assertEqual(integrity, "ok")

            self.assertEqual(linked_alerts, total_alerts)

        finally:

            connection.close()

    # --------------------------------------------------
    # DUPLICATE PREVENTION TEST
    # --------------------------------------------------

    def test_duplicate_prevention(self):

        first = initialize_demo_database(
            self.database_path
        )

        second = initialize_demo_database(
            self.database_path
        )

        self.assertTrue(first["initialized"])

        self.assertFalse(second["initialized"])

        connection = sqlite3.connect(self.database_path)

        try:

            metric_count = connection.execute("""
                SELECT COUNT(*) FROM system_metrics
            """).fetchone()[0]

            alert_count = connection.execute("""
                SELECT COUNT(*) FROM alerts
            """).fetchone()[0]

            self.assertEqual(metric_count, 720)

            self.assertEqual(
                alert_count,
                first["total_alerts"]
            )

        finally:

            connection.close()

    # --------------------------------------------------
    # DATABASE ISOLATION TEST
    # --------------------------------------------------

    def test_local_database_protection(self):

        with patch(
            "src.database.demo_data.sqlite3.connect"
        ) as mock_connect:

            with self.assertRaises(ValueError):

                initialize_demo_database(
                    LOCAL_DATABASE_FILE
                )

            mock_connect.assert_not_called()

    # --------------------------------------------------
    # CONCURRENT INITIALIZATION TEST
    # --------------------------------------------------

    def test_concurrent_initialization(self):

        with ThreadPoolExecutor(max_workers=2) as executor:

            futures = [
                executor.submit(
                    initialize_demo_database,
                    self.database_path
                )
                for _ in range(2)
            ]

            results = [
                future.result()
                for future in futures
            ]

        initialized_count = sum(
            result["initialized"]
            for result in results
        )

        self.assertEqual(initialized_count, 1)

        for result in results:

            self.assertEqual(
                result["total_metrics"],
                720
            )

        connection = sqlite3.connect(self.database_path)

        try:

            metric_count = connection.execute("""
                SELECT COUNT(*) FROM system_metrics
            """).fetchone()[0]

            alert_count = connection.execute("""
                SELECT COUNT(*) FROM alerts
            """).fetchone()[0]

            self.assertEqual(metric_count, 720)

            self.assertEqual(
                alert_count,
                results[0]["total_alerts"]
            )

        finally:

            connection.close()

    # --------------------------------------------------
    # TRANSACTION ROLLBACK TEST
    # --------------------------------------------------

    def test_transaction_rollback(self):

        initialize_demo_database(self.database_path)

        connection = sqlite3.connect(self.database_path)

        try:

            connection.execute("DELETE FROM alerts")

            connection.execute("DELETE FROM system_metrics")

            connection.commit()

        finally:

            connection.close()

        invalid_alerts = [
            {
                "timestamp": None,
                "previous_status": "Healthy",
                "current_status": "Warning",
                "message": "Invalid test alert",
                "metric_index": 0
            }
        ]

        with patch(
            "src.database.demo_data.generate_demo_alerts",
            return_value=invalid_alerts
        ):

            with self.assertRaises(sqlite3.IntegrityError):

                initialize_demo_database(
                    self.database_path
                )

        connection = sqlite3.connect(self.database_path)

        try:

            metric_count = connection.execute("""
                SELECT COUNT(*) FROM system_metrics
            """).fetchone()[0]

            alert_count = connection.execute("""
                SELECT COUNT(*) FROM alerts
            """).fetchone()[0]

            self.assertEqual(metric_count, 0)

            self.assertEqual(alert_count, 0)

        finally:

            connection.close()


if __name__ == "__main__":

    unittest.main()
