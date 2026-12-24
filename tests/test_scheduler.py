
import unittest
from unittest.mock import patch, Mock

from src.automation.scheduler import run_monitoring



class TestScheduler(unittest.TestCase):

    @patch("src.automation.scheduler.save_alert")
    @patch("src.automation.scheduler.save_system_metrics")
    @patch("src.automation.scheduler.check_health_change")
    @patch("src.automation.scheduler.time.sleep")
    @patch("src.automation.scheduler.get_system_health")
    @patch("src.automation.scheduler.setup_logger")
    @patch("src.automation.scheduler.initialize_database")
    def test_monitoring_detects_health_change(
        self,
        mock_initialize_database,
        mock_logger,
        mock_health,
        mock_sleep,
        mock_check_health,
        mock_save_metrics,
        mock_save_alert
    ):

        logger = Mock()
        mock_logger.return_value = logger

        mock_health.side_effect = [
            {
                "cpu": {"usage": 30.0},
                "memory": {"usage": 75.0},
                "disk": {"usage": 20.0},
                "overall_status": "Healthy"
            },
            {
                "cpu": {"usage": 40.0},
                "memory": {"usage": 85.0},
                "disk": {"usage": 20.0},
                "overall_status": "Warning"
            }
        ]

        mock_check_health.return_value = True
        mock_save_metrics.return_value = 7
        mock_sleep.side_effect = [None, KeyboardInterrupt]

        run_monitoring(interval=5)
        mock_initialize_database.assert_called_once()

        self.assertEqual(mock_health.call_count, 2)

        self.assertEqual(mock_save_metrics.call_count, 2)

        mock_check_health.assert_called_once_with(
            "Healthy",
            "Warning"
        )

        mock_save_alert.assert_called_once_with(
            "Healthy",
            "Warning",
            "System health changed from Healthy to Warning.",
            7
        )

        logger.info.assert_any_call(
            "Automated monitoring started."
        )

        logger.info.assert_any_call(
            "Automated monitoring stopped by user."
        )


    @patch("src.automation.scheduler.save_alert")
    @patch("src.automation.scheduler.save_system_metrics")
    @patch("src.automation.scheduler.check_health_change")
    @patch("src.automation.scheduler.time.sleep")
    @patch("src.automation.scheduler.get_system_health")
    @patch("src.automation.scheduler.setup_logger")
    @patch("src.automation.scheduler.initialize_database")
    def test_first_cycle_does_not_check_health_change(
        self,
        mock_initialize_database,
        mock_logger,
        mock_health,
        mock_sleep,
        mock_check_health,
        mock_save_metrics,
        mock_save_alert,
    ):

        logger = Mock()
        mock_logger.return_value = logger

        mock_health.return_value = {
            "cpu": {"usage": 30.0},
            "memory": {"usage": 75.0},
            "disk": {"usage": 20.0},
            "overall_status": "Healthy"
        }

        mock_sleep.side_effect = KeyboardInterrupt

        run_monitoring(interval=5)
        mock_initialize_database.assert_called_once()

        self.assertEqual(mock_health.call_count, 1)

        mock_save_metrics.assert_called_once()

        mock_check_health.assert_not_called()

        mock_save_alert.assert_not_called()

        logger.info.assert_any_call(
            "Automated monitoring stopped by user."
        )


    @patch("src.automation.scheduler.save_alert")
    @patch("src.automation.scheduler.save_system_metrics")
    @patch("src.automation.scheduler.check_health_change")
    @patch("src.automation.scheduler.time.sleep")
    @patch("src.automation.scheduler.get_system_health")
    @patch("src.automation.scheduler.setup_logger")
    @patch("src.automation.scheduler.initialize_database")
    def test_no_alert_when_health_status_does_not_change(
        self,
        mock_initialize_database,
        mock_logger,
        mock_health,
        mock_sleep,
        mock_check_health,
        mock_save_metrics,
        mock_save_alert
    ):

        logger = Mock()
        mock_logger.return_value = logger

        healthy_status = {
            "cpu": {"usage": 30.0},
            "memory": {"usage": 75.0},
            "disk": {"usage": 20.0},
            "overall_status": "Healthy"
        }

        mock_health.side_effect = [
            healthy_status,
            healthy_status
        ]

        mock_check_health.return_value = False

        mock_sleep.side_effect = [None, KeyboardInterrupt]

        run_monitoring(interval=5)
        mock_initialize_database.assert_called_once()

        self.assertEqual(mock_save_metrics.call_count, 2)

        mock_check_health.assert_called_once_with(
            "Healthy",
            "Healthy"
        )

        mock_save_alert.assert_not_called()


if __name__ == "__main__":
    unittest.main()
