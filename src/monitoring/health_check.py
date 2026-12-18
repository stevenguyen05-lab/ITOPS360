from src.monitoring.cpu_monitor import get_cpu_usage, get_cpu_status
from src.monitoring.memory_monitor import get_memory_usage, get_memory_status
from src.monitoring.disk_monitor import get_disk_usage, get_disk_status
def get_overall_status(cpu_status, memory_status, disk_status):

    """
    Determine the overall system health status.
    """

    statuses = [cpu_status, memory_status, disk_status]

    if "Critical" in statuses:

        return "Critical"

    elif "Warning" in statuses:

        return "Warning"

    else:

        return "Healthy"
def get_system_health():

    """
    Get CPU, memory, and disk health information.
    """

    cpu_usage = get_cpu_usage()
    memory_usage = get_memory_usage()
    disk_usage = get_disk_usage()

    cpu_status = get_cpu_status(cpu_usage)
    memory_status = get_memory_status(memory_usage)
    disk_status = get_disk_status(disk_usage)

    overall_status = get_overall_status(
        cpu_status,
        memory_status,
        disk_status
    )

    return {
        "cpu": {
            "usage": cpu_usage,
            "status": cpu_status
        },
        "memory": {
            "usage": memory_usage,
            "status": memory_status
        },
        "disk": {
            "usage": disk_usage,
            "status": disk_status
        },
        "overall_status": overall_status
    }