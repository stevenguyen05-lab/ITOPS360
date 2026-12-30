
import unittest
import tempfile

from pathlib import Path
from unittest.mock import patch

import matplotlib

matplotlib.use("Agg")

from src.database import database_manager
from src.visualization import system_charts


class TestVisualization(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()

        self.temp_path = Path(self.temp_dir.name)

        self.db_path = self.temp_path / "test_itops360.db"

        self.charts_path = self.temp_path / "charts"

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

        self.patcher_charts = patch.object(
            system_charts,
            "CHARTS_DIR",
            self.charts_path
        )

        self.patcher_dir.start()
        self.patcher_file.start()
        self.patcher_charts.start()

        database_manager.initialize_database()

    def tearDown(self):

        self.patcher_dir.stop()
        self.patcher_file.stop()
        self.patcher_charts.stop()

        self.temp_dir.cleanup()

    def test_generate_system_usage_charts(self):

        database_manager.save_system_metrics({
            "cpu": {"usage": 20.0},
            "memory": {"usage": 60.0},
            "disk": {"usage": 10.0},
            "overall_status": "Healthy"
        })

        database_manager.save_system_metrics({
            "cpu": {"usage": 40.0},
            "memory": {"usage": 80.0},
            "disk": {"usage": 30.0},
            "overall_status": "Warning"
        })

        generated_files = system_charts.generate_system_usage_charts()

        self.assertEqual(len(generated_files), 3)

        expected_files = [
            "cpu_usage.png",
            "memory_usage.png",
            "disk_usage.png"
        ]

        for file_path, expected_name in zip(
            generated_files,
            expected_files
        ):

            self.assertEqual(file_path.name, expected_name)
            self.assertTrue(file_path.exists())

    def test_generate_system_usage_charts_empty_database(self):

        generated_files = system_charts.generate_system_usage_charts()

        self.assertEqual(generated_files, [])

    def test_generate_alert_frequency_chart(self):

        database_manager.save_alert(
            "Healthy",
            "Warning",
            "Memory usage reached Warning status."
        )

        database_manager.save_alert(
            "Warning",
            "Critical",
            "CPU usage reached Critical status."
        )

        generated_file = system_charts.generate_alert_frequency_chart()

        self.assertEqual(
            generated_file.name,
            "alert_frequency.png"
        )

        self.assertTrue(generated_file.exists())

    def test_generate_alert_frequency_chart_empty_database(self):

        generated_file = system_charts.generate_alert_frequency_chart()

        self.assertIsNone(generated_file)


    def test_generate_alert_status_distribution_chart(self):

        database_manager.save_alert(
            "Healthy",
            "Warning",
            "Memory usage reached Warning status."
        )

        database_manager.save_alert(
            "Warning",
            "Critical",
            "CPU usage reached Critical status."
        )

        generated_file = (
            system_charts.generate_alert_status_distribution_chart()
        )

        self.assertIsNotNone(generated_file)

        self.assertEqual(
            generated_file.name,
            "alert_status_distribution.png"
        )

        self.assertTrue(generated_file.exists())

    def test_generate_alert_status_distribution_chart_empty_database(self):

        generated_file = (
            system_charts.generate_alert_status_distribution_chart()
        )

        self.assertIsNone(generated_file)


if __name__ == "__main__":
    unittest.main()
