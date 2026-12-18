import psutil


def get_cpu_usage():

    """
    Get the overall CPU usage percentage.
    """

    cpu_usage = psutil.cpu_percent(interval=1)

    return cpu_usage
def get_cpu_per_core():

    """
    Get CPU usage percentage for each logical core.
    """

    core_usage = psutil.cpu_percent(interval=1, percpu=True)

    return core_usage
def get_cpu_frequency():

    """
    Get CPU frequency information in MHz.
    """

    cpu_frequency = psutil.cpu_freq()

    if cpu_frequency is None:

        return None

    return {
        "current": cpu_frequency.current,
        "min": cpu_frequency.min,
        "max": cpu_frequency.max
    }
def get_cpu_status(cpu_usage, warning_threshold=80, critical_threshold=90):

    """
    Check CPU usage and return its health status.
    """

    if cpu_usage >= critical_threshold:

        return "Critical"

    elif cpu_usage >= warning_threshold:

        return "Warning"

    else:

        return "Healthy"
