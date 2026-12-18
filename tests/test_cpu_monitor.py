from src.monitoring.cpu_monitor import (
    get_cpu_usage,
    get_cpu_per_core,
    get_cpu_frequency,
    get_cpu_status
)

def main():

    print("Starting CPU monitoring tests...")
    cpu_usage = get_cpu_usage()

    assert 0 <= cpu_usage <= 100

    print("CPU usage test passed:", cpu_usage, "%")
    core_usage = get_cpu_per_core()

    assert isinstance(core_usage, list)

    assert len(core_usage) > 0

    assert all(0 <= core <= 100 for core in core_usage)

    print("CPU per-core test passed:", core_usage)

    cpu_frequency = get_cpu_frequency()

    assert cpu_frequency is None or isinstance(cpu_frequency, dict)

    if cpu_frequency is not None:

        assert "current" in cpu_frequency
        assert "min" in cpu_frequency
        assert "max" in cpu_frequency

    print("CPU frequency test passed:", cpu_frequency)

    assert get_cpu_status(45) == "Healthy"

    assert get_cpu_status(85) == "Warning"

    assert get_cpu_status(95) == "Critical"

    print("CPU status test passed.")
if __name__ == "__main__":
    main()
