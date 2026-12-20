
import time

from src.monitoring.health_check import get_system_health
from src.monitoring.logger import setup_logger
from src.automation.alert_manager import check_health_change


def run_monitoring(interval=60):

    """
    Run system health monitoring continuously at a fixed interval.
    """

    logger = setup_logger()

    previous_status = None

    logger.info("Automated monitoring started.")
    logger.info("Monitoring interval: %s seconds", interval)

    try:

        while True:

            # Get the current system health information
            health = get_system_health()

            current_status = health["overall_status"]

            logger.info(
                "System health: CPU=%s%%, Memory=%s%%, Disk=%s%%, Overall=%s",
                health["cpu"]["usage"],
                health["memory"]["usage"],
                health["disk"]["usage"],
                current_status
            )

            # Detect health status changes
            if previous_status is not None:

                check_health_change(
                    previous_status,
                    current_status
                )

            previous_status = current_status

            # Wait before the next monitoring cycle
            time.sleep(interval)

    except KeyboardInterrupt:

        logger.info("Automated monitoring stopped by user.")


if __name__ == "__main__":

    run_monitoring(interval=60)
