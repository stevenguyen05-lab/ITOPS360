import psutil
def get_memory_info():

    """
    Get total, available, and used memory information.
    """

    memory = psutil.virtual_memory()

    return {
        "total": memory.total,
        "available": memory.available,
        "used": memory.used,
        "percent": memory.percent}
def get_total_memory():

    """
    Get the total physical memory in bytes.
    """

    memory_info = get_memory_info()

    return memory_info["total"]
def get_available_memory():

    """
    Get the available physical memory in bytes.
    """

    memory_info = get_memory_info()

    return memory_info["available"]
def get_memory_usage():

    """
    Get the memory usage percentage.
    """

    memory_info = get_memory_info()

    return memory_info["percent"]
def get_memory_status(memory_usage, warning_threshold=80, critical_threshold=90):

    """
    Check memory usage and return its health status.
    """

    if memory_usage >= critical_threshold:

        return "Critical"

    elif memory_usage >= warning_threshold:

        return "Warning"

    else:

        return "Healthy"
