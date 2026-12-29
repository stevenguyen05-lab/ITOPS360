import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from src.database import database_manager
from src.database import reporting


class TestReporting(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.temp_path = Path(self.temp_dir.name)

        self.db_path = self.temp_path / "test_itops360.db"

        self.patcher_dir = patch.object(
            database_manager,
            "DATABASE_DIR",
            self.temp_path
        )

        self.patcher_file = patch.object(
            database_manager,
            "DATABASE_FILE",
            self.db_path
        )

        self.patcher_dir.start()
        self.patcher_file.start()

        database_manager.initialize_database()

    def tearDown(self):

        self.patcher_dir.stop()
        self.patcher_file.stop()

        self.temp_dir.cleanup()

    def test_get_system_performance_report(self):

        # Insert the first sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 20.0},
            "memory": {"usage": 60.0},
            "disk": {"usage": 10.0},
            "overall_status": "Healthy"
        })

        # Insert the second sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 40.0},
            "memory": {"usage": 80.0},
            "disk": {"usage": 30.0},
            "overall_status": "Warning"
        })

        # Generate the performance report
        report = reporting.get_system_performance_report()

        # Verify the report results
        self.assertEqual(report["total_records"], 2)

        self.assertEqual(report["avg_cpu"], 30.0)
        self.assertEqual(report["avg_memory"], 70.0)
        self.assertEqual(report["avg_disk"], 20.0)

        self.assertEqual(report["max_cpu"], 40.0)
        self.assertEqual(report["max_memory"], 80.0)
        self.assertEqual(report["max_disk"], 30.0)

    def test_get_system_performance_report_empty_database(self):

        # Generate the report without inserting any records
        report = reporting.get_system_performance_report()

        # Verify the report results for an empty database
        self.assertEqual(report["total_records"], 0)

        self.assertIsNone(report["avg_cpu"])
        self.assertIsNone(report["avg_memory"])
        self.assertIsNone(report["avg_disk"])

        self.assertIsNone(report["max_cpu"])
        self.assertIsNone(report["max_memory"])
        self.assertIsNone(report["max_disk"])

    def test_get_daily_monitoring_report(self):

        # Insert the first sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 20.0},
            "memory": {"usage": 60.0},
            "disk": {"usage": 10.0},
            "overall_status": "Healthy"
        })

        # Insert the second sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 40.0},
            "memory": {"usage": 80.0},
            "disk": {"usage": 30.0},
            "overall_status": "Warning"
        })

        # Generate the daily monitoring report
        report = reporting.get_daily_monitoring_report()

        # Verify the report results
        self.assertEqual(len(report), 1)

        self.assertEqual(report[0]["total_records"], 2)

        self.assertIsNotNone(report[0]["monitoring_date"])

    def test_get_daily_monitoring_report_empty_database(self):

        # Generate the report without inserting any records
        report = reporting.get_daily_monitoring_report()

        # Verify the report results
        self.assertEqual(report, [])


    def test_get_alert_frequency_report(self):

        # Insert the first sample alert
        database_manager.save_alert(
            "Healthy",
            "Warning",
            "Memory usage reached Warning status."
        )

        # Insert the second sample alert
        database_manager.save_alert(
            "Warning",
            "Critical",
            "CPU usage reached Critical status."
        )

        # Generate the alert frequency report
        report = reporting.get_alert_frequency_report()

        # Verify the report results
        self.assertEqual(len(report), 1)

        self.assertEqual(report[0]["total_alerts"], 2)

        self.assertIsNotNone(report[0]["alert_date"])

    def test_get_alert_frequency_report_empty_database(self):

        # Generate the report without inserting any alerts
        report = reporting.get_alert_frequency_report()

        # Verify the report results
        self.assertEqual(report, [])

    def test_get_alert_status_report(self):

        # Insert the first sample alert
        database_manager.save_alert(
            "Healthy",
            "Warning",
            "Memory usage reached Warning status."
        )

        # Insert the second sample alert
        database_manager.save_alert(
            "Warning",
            "Critical",
            "CPU usage reached Critical status."
        )

        # Generate the alert status report
        report = reporting.get_alert_status_report()

        # Verify the report results
        self.assertEqual(len(report), 2)

        # Find the Warning report
        warning_report = next(
            item for item in report
            if item["current_status"] == "Warning"
        )

        # Find the Critical report
        critical_report = next(
            item for item in report
            if item["current_status"] == "Critical"
        )

        self.assertEqual(warning_report["total_alerts"], 1)
        self.assertEqual(warning_report["percentage"], 50.0)

        self.assertEqual(critical_report["total_alerts"], 1)
        self.assertEqual(critical_report["percentage"], 50.0)

    def test_get_alert_status_report_empty_database(self):

        # Generate the report without inserting any alerts
        report = reporting.get_alert_status_report()

        # Verify the report results
        self.assertEqual(report, [])
    def test_get_daily_average_report(self):

        # Insert the first sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 20.0},
            "memory": {"usage": 60.0},
            "disk": {"usage": 10.0},
            "overall_status": "Healthy"
        })

        # Insert the second sample record
        database_manager.save_system_metrics({
            "cpu": {"usage": 40.0},
            "memory": {"usage": 80.0},
            "disk": {"usage": 30.0},
            "overall_status": "Warning"
        })

        # Generate the daily average report
        report = reporting.get_daily_average_report()

        # Verify the report results
        self.assertEqual(len(report), 1)
        self.assertEqual(report[0]["total_records"], 2)
        self.assertEqual(report[0]["avg_cpu"], 30.0)
        self.assertEqual(report[0]["avg_memory"], 70.0)
        self.assertEqual(report[0]["avg_disk"], 20.0)
        self.assertIsNotNone(report[0]["monitoring_date"])

    def test_get_daily_average_report_empty_database(self):

        # Generate the report without inserting any records
        report = reporting.get_daily_average_report()

        # Verify the report results
        self.assertEqual(report, [])