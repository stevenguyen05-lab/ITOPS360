
import platform
import socket
import psutil


def main():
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


if __name__ == "__main__":
    main()

