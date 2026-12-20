
from src.monitoring.logger import setup_logger


def check_health_change(previous_status, current_status):

    """
    Detect changes in system health status and log alerts.
    """

    logger = setup_logger()

    # Check whether the health status has changed
    if previous_status == current_status:
        return False

    # Log the new health status
    if current_status == "Critical":

        logger.critical(
            "System health changed from %s to %s",
            previous_status,
            current_status
        )

    elif current_status == "Warning":

        logger.warning(
            "System health changed from %s to %s",
            previous_status,
            current_status
        )

    else:

        logger.info(
            "System health changed from %s to %s",
            previous_status,
            current_status
        )

    return True
