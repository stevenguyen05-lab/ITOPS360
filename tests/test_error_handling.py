from src.monitoring.logger import setup_logger


def main():
    logger = setup_logger()

    try:
        logger.info("Starting error handling test.")

        # Intentionally trigger an exception
        result = 10 / 0

    except Exception:
        logger.exception("An error occurred during the test.")

    logger.info("Error handling test completed.")


if __name__ == "__main__":
    main()
