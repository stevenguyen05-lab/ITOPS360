from src.monitoring.disk_monitor import (
    get_disk_info,
    get_disk_usage,
    get_disk_status
)
def main():

    print("Starting disk monitoring tests...")
    disk_info = get_disk_info()

    assert isinstance(disk_info, dict)

    assert "total" in disk_info
    assert "used" in disk_info
    assert "free" in disk_info
    assert "percent" in disk_info

    print("Disk information test passed:", disk_info)

    total_disk = disk_info["total"]

    assert isinstance(total_disk, (int, float))

    assert total_disk > 0

    print("Total disk test passed:", total_disk, "bytes")

    used_disk = disk_info["used"]

    assert isinstance(used_disk, (int, float))

    assert used_disk >= 0

    print("Used disk test passed:", used_disk, "bytes")

    free_disk = disk_info["free"]

    assert isinstance(free_disk, (int, float))

    assert free_disk >= 0

    print("Free disk test passed:", free_disk, "bytes")

    disk_usage = get_disk_usage()

    assert isinstance(disk_usage, (int, float))

    assert 0 <= disk_usage <= 100

    print("Disk usage test passed:", disk_usage, "%")

    assert get_disk_status(45) == "Healthy"
    assert get_disk_status(79) == "Healthy"
    assert get_disk_status(80) == "Warning"
    assert get_disk_status(85) == "Warning"
    assert get_disk_status(90) == "Critical"
    assert get_disk_status(95) == "Critical"

    print("Disk status test passed.")
if __name__ == "__main__":

    main()
