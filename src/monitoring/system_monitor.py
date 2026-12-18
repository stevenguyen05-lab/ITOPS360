import platform

import socket

import psutil

from src.monitoring.logger import setup_logger
from src.monitoring.health_check import get_system_health
from src.monitoring.network_monitor import get_network_info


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

        # Get system health information

        health = get_system_health()

        cpu_usage = health["cpu"]["usage"]
        cpu_status = health["cpu"]["status"]

        memory_usage = health["memory"]["usage"]
        memory_status = health["memory"]["status"]

        disk_usage = health["disk"]["usage"]
        disk_status = health["disk"]["status"]

        overall_status = health["overall_status"]

        # Get detailed memory information

        memory = psutil.virtual_memory()

        # Get detailed disk information

        disk = psutil.disk_usage("/")

        # Get network information

        network = get_network_info()

        # Record system information

        logger.info(f"Hostname: {hostname}")

        logger.info(f"Operating System: {operating_system}")

        logger.info(f"OS Version: {os_version}")

        # Record performance metrics

        logger.info(f"CPU Usage: {cpu_usage}% - {cpu_status}")

        logger.info(f"Memory Usage: {memory_usage}% - {memory_status}")

        logger.info(f"Disk Usage: {disk_usage}% - {disk_status}")

        logger.info(f"Overall System Health: {overall_status}")

        # Record network statistics

        logger.info(f"Bytes Sent: {network['bytes_sent']}")

        logger.info(f"Bytes Received: {network['bytes_recv']}")

        # Display system information

        print("=" * 50)

        print("          ITOps360 - SYSTEM MONITOR")

        print("=" * 50)

        print(f"Hostname: {hostname}")

        print(f"Operating System: {operating_system}")

        print(f"OS Version: {os_version}")

        print("-" * 50)

        print("SYSTEM PERFORMANCE")

        print("-" * 50)

        print(f"CPU Usage: {cpu_usage}% - {cpu_status}")

        print(f"Memory Usage: {memory_usage}% - {memory_status}")

        print(f"Total RAM: {memory.total / (1024 ** 3):.2f} GB")

        print(f"Available RAM: {memory.available / (1024 ** 3):.2f} GB")

        print(f"Disk Usage: {disk_usage}% - {disk_status}")

        print(f"Total Disk: {disk.total / (1024 ** 3):.2f} GB")

        print(f"Used Disk: {disk.used / (1024 ** 3):.2f} GB")

        print(f"Free Disk: {disk.free / (1024 ** 3):.2f} GB")

        print("-" * 50)

        print("OVERALL SYSTEM HEALTH")

        print("-" * 50)

        print(f"System Status: {overall_status}")

        print("-" * 50)

        print("NETWORK STATISTICS")

        print("-" * 50)

        print(f"Bytes Sent: {network['bytes_sent']}")

        print(f"Bytes Received: {network['bytes_recv']}")

        print(f"Packets Sent: {network['packets_sent']}")

        print(f"Packets Received: {network['packets_recv']}")

        print("=" * 50)

        logger.info("System monitoring completed successfully.")

    except Exception:

        logger.exception("An error occurred during system monitoring.")


if __name__ == "__main__":
    main()
