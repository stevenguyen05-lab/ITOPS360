import platform
import socket
import psutil

from src.monitoring.logger import setup_logger


def main():
    # Initialize logger
    logger = setup_logger()

    logger.info("System monitoring started.")

    try:
        # Get operating system information
        operating_system = platform.system()
        os_version = platform.release()

        # Get computer hostname
        hostname = socket.gethostname()

        # Get CPU usage
        cpu_usage = psutil.cpu_percent(interval=1)

        # Get memory information
        memory = psutil.virtual_memory()

        # Get disk information
        disk = psutil.disk_usage("/")

        # Record system information
        logger.info(f"Hostname: {hostname}")
        logger.info(f"Operating System: {operating_system}")
        logger.info(f"OS Version: {os_version}")

        # Record performance metrics
        logger.info(f"CPU Usage: {cpu_usage}%")
        logger.info(f"Memory Usage: {memory.percent}%")
        logger.info(f"Disk Usage: {disk.percent}%")

        # Display system information
        print("=" * 45)
        print("       ITOps360 - SYSTEM MONITOR")
        print("=" * 45)

        print(f"Hostname: {hostname}")
        print(f"Operating System: {operating_system}")
        print(f"OS Version: {os_version}")

        print("-" * 45)
        print("SYSTEM PERFORMANCE")
        print("-" * 45)

        print(f"CPU Usage: {cpu_usage}%")
        print(f"Memory Usage: {memory.percent}%")
        print(f"Total RAM: {memory.total / (1024 ** 3):.2f} GB")
        print(f"Available RAM: {memory.available / (1024 ** 3):.2f} GB")

        print(f"Disk Usage: {disk.percent}%")
        print(f"Total Disk: {disk.total / (1024 ** 3):.2f} GB")
        print(f"Used Disk: {disk.used / (1024 ** 3):.2f} GB")
        print(f"Free Disk: {disk.free / (1024 ** 3):.2f} GB")

        print("=" * 45)

        logger.info("System monitoring completed successfully.")

    except Exception:
        logger.exception("An error occurred during system monitoring.")


if __name__ == "__main__":
    main()
