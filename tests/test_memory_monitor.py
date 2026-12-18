from src.monitoring.memory_monitor import (
    get_memory_info,
    get_total_memory,
    get_available_memory,
    get_memory_usage,
    get_memory_status
)
def main():

    print("Starting memory monitoring tests...")

    memory_info = get_memory_info()

    assert isinstance(memory_info, dict)

    assert "total" in memory_info
    assert "available" in memory_info
    assert "used" in memory_info
    assert "percent" in memory_info

    print("Memory information test passed:", memory_info)

    total_memory = get_total_memory()

    assert isinstance(total_memory, (int, float))

    assert total_memory > 0

    print("Total memory test passed:", total_memory, "bytes")

    available_memory = get_available_memory()

    assert isinstance(available_memory, (int, float))

    assert available_memory >= 0

    print("Available memory test passed:", available_memory, "bytes")

    memory_usage = get_memory_usage()

    assert isinstance(memory_usage, (int, float))

    assert 0 <= memory_usage <= 100

    print("Memory usage test passed:", memory_usage, "%")

    assert get_memory_status(45) == "Healthy"

    assert get_memory_status(79) == "Healthy"

    assert get_memory_status(80) == "Warning"

    assert get_memory_status(85) == "Warning"

    assert get_memory_status(90) == "Critical"

    assert get_memory_status(95) == "Critical"

    print("Memory status test passed.")

if __name__ == "__main__":

    main()
