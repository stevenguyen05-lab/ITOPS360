import psutil


def get_disk_info():

    """
    Get total, used, and free disk space information.
    """

    disk = psutil.disk_usage("/")

    return {
        "total": disk.total,
        "used": disk.used,
        "free": disk.free,
        "percent": disk.percent
    }
def get_disk_usage():

    """
    Get the disk usage percentage.
    """

    disk_info = get_disk_info()

    return disk_info["percent"]
def get_disk_status(disk_usage, warning_threshold=80, critical_threshold=90):

    """
    Check disk usage and return its health status.
    """

    if disk_usage >= critical_threshold:

        return "Critical"

    elif disk_usage >= warning_threshold:

        return "Warning"

    else:

        return "Healthy"
