from src.monitoring.logger import setup_logger


def main():
    logger = setup_logger()

    logger.info("ITOps360 logging test started.")
    logger.warning("This is a test warning.")
    logger.error("This is a test error.")

    print("Logging test completed.")


if __name__ == "__main__":
    main()
