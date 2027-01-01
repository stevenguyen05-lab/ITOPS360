import os
import unittest

from pathlib import Path
from unittest.mock import patch

from src.config import (
    MODE_ENV_VAR,
    LOCAL_MODE,
    DEMO_MODE,
    LOCAL_DATABASE_FILE,
    DEMO_DATABASE_FILE,
    get_application_mode,
    get_database_path,
    is_local_mode,
    is_demo_mode,
    is_monitoring_enabled
)

from src.automation import scheduler


class TestConfiguration(unittest.TestCase):

    # --------------------------------------------------
    # DEFAULT LOCAL MODE
    # --------------------------------------------------

    def test_default_local_mode(self):

        with patch.dict(os.environ):

            os.environ.pop(MODE_ENV_VAR, None)

            self.assertEqual(
                get_application_mode(),
                LOCAL_MODE
            )

            self.assertTrue(is_local_mode())

            self.assertFalse(is_demo_mode())

            self.assertTrue(is_monitoring_enabled())

            self.assertEqual(
                get_database_path(),
                LOCAL_DATABASE_FILE
            )

    # --------------------------------------------------
    # EXPLICIT LOCAL MODE
    # --------------------------------------------------

    def test_explicit_local_mode(self):

        with patch.dict(
            os.environ,
            {MODE_ENV_VAR: "local"}
        ):

            self.assertEqual(
                get_application_mode(),
                LOCAL_MODE
            )

            self.assertTrue(is_local_mode())

            self.assertFalse(is_demo_mode())

            self.assertTrue(is_monitoring_enabled())

            database_path = get_database_path()

            self.assertIsInstance(
                database_path,
                Path
            )

            self.assertEqual(
                database_path,
                LOCAL_DATABASE_FILE
            )

            self.assertEqual(
                database_path.name,
                "itops360.db"
            )

    # --------------------------------------------------
    # DEMO MODE
    # --------------------------------------------------

    def test_demo_mode(self):

        with patch.dict(
            os.environ,
            {MODE_ENV_VAR: "demo"}
        ):

            self.assertEqual(
                get_application_mode(),
                DEMO_MODE
            )

            self.assertTrue(is_demo_mode())

            self.assertFalse(is_local_mode())

            self.assertFalse(is_monitoring_enabled())

            database_path = get_database_path()

            self.assertIsInstance(
                database_path,
                Path
            )

            self.assertEqual(
                database_path,
                DEMO_DATABASE_FILE
            )

            self.assertEqual(
                database_path.name,
                "itops360_demo.db"
            )

            self.assertNotEqual(
                database_path.resolve(),
                LOCAL_DATABASE_FILE.resolve()
            )

    # --------------------------------------------------
    # INVALID APPLICATION MODE
    # --------------------------------------------------

    def test_invalid_mode(self):

        for invalid_mode in (
            "invalid",
            "production",
            ""
        ):

            with self.subTest(mode=invalid_mode):

                with patch.dict(
                    os.environ,
                    {MODE_ENV_VAR: invalid_mode}
                ):

                    with self.assertRaises(ValueError):

                        get_application_mode()

                    with self.assertRaises(ValueError):

                        get_database_path()

                    with self.assertRaises(ValueError):

                        is_monitoring_enabled()

    # --------------------------------------------------
    # DEMO SCHEDULER PROTECTION
    # --------------------------------------------------

    def test_demo_scheduler_protection(self):

        with (
            patch.dict(
                os.environ,
                {MODE_ENV_VAR: "demo"}
            ),
            patch.object(
                scheduler,
                "setup_logger"
            ) as mock_logger,
            patch.object(
                scheduler,
                "initialize_database"
            ) as mock_database,
            patch.object(
                scheduler,
                "get_system_health"
            ) as mock_health,
            patch.object(
                scheduler,
                "save_system_metrics"
            ) as mock_metrics,
            patch.object(
                scheduler,
                "save_alert"
            ) as mock_alerts,
            patch.object(
                scheduler.time,
                "sleep",
                side_effect=AssertionError(
                    "Monitoring loop must not run."
                )
            ) as mock_sleep,
            patch("builtins.print") as mock_print
        ):

            scheduler.run_monitoring()

            mock_logger.assert_not_called()

            mock_database.assert_not_called()

            mock_health.assert_not_called()

            mock_metrics.assert_not_called()

            mock_alerts.assert_not_called()

            mock_sleep.assert_not_called()

            mock_print.assert_called_once()


# --------------------------------------------------
# TEST ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":

    unittest.main()
