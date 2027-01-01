
import time

from src.config import is_monitoring_enabled

from src.monitoring.health_check import get_system_health
from src.monitoring.logger import setup_logger
from src.automation.alert_manager import check_health_change
from src.database.database_manager import (
    initialize_database,
    save_system_metrics,
    save_alert
)


def run_monitoring(interval=60):

    """
    Run system health monitoring continuously at a fixed interval.
    """

    # --------------------------------------------------
    # APPLICATION MODE PROTECTION
    # --------------------------------------------------

    if not is_monitoring_enabled():

        print(
            "Monitoring scheduler is disabled in Demo Mode. "
            "Synthetic monitoring data will remain unchanged."
        )

        return

    logger = setup_logger()
    # Initialize SQLite database and tables
    initialize_database()
    previous_status = None

    logger.info("Automated monitoring started.")
    logger.info("Monitoring interval: %s seconds", interval)

    try:
        while True:
            # Get the current system health information
            health = get_system_health()

            current_status = health["overall_status"]

            # Save current system metrics to SQLite
            metric_id = save_system_metrics(health)

            logger.info(
                "System health: CPU=%s%%, Memory=%s%%, Disk=%s%%, Overall=%s",
                health["cpu"]["usage"],
                health["memory"]["usage"],
                health["disk"]["usage"],
                current_status
            )

            # Detect health status changes
            if previous_status is not None:
                health_changed = check_health_change(
                    previous_status,
                    current_status
                )

                # Save an alert if the health status has changed
                if health_changed:
                    message = (
                        f"System health changed from "
                        f"{previous_status} to {current_status}."
                    )

                    save_alert(
                        previous_status,
                        current_status,
                        message,
                        metric_id
                    )

            previous_status = current_status

            # Wait before the next monitoring cycle
            time.sleep(interval)

    except KeyboardInterrupt:
        logger.info("Automated monitoring stopped by user.")


if __name__ == "__main__":
    run_monitoring(interval=60)
