
import unittest
from unittest.mock import patch

from src.automation.alert_manager import check_health_change


class TestAlertManager(unittest.TestCase):

    @patch("src.automation.alert_manager.setup_logger")
    def test_no_health_change(self, mock_setup_logger):

        result = check_health_change("Healthy", "Healthy")

        self.assertFalse(result)
        mock_setup_logger.return_value.warning.assert_not_called()
        mock_setup_logger.return_value.critical.assert_not_called()
        mock_setup_logger.return_value.info.assert_not_called()

    @patch("src.automation.alert_manager.setup_logger")
    def test_warning_alert(self, mock_setup_logger):

        result = check_health_change("Healthy", "Warning")

        self.assertTrue(result)
        mock_setup_logger.return_value.warning.assert_called_once()

    @patch("src.automation.alert_manager.setup_logger")
    def test_critical_alert(self, mock_setup_logger):

        result = check_health_change("Warning", "Critical")

        self.assertTrue(result)
        mock_setup_logger.return_value.critical.assert_called_once()

    @patch("src.automation.alert_manager.setup_logger")
    def test_recovery_alert(self, mock_setup_logger):

        result = check_health_change("Critical", "Healthy")

        self.assertTrue(result)
        mock_setup_logger.return_value.info.assert_called_once()


if __name__ == "__main__":
    unittest.main()
