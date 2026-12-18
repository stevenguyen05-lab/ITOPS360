from src.monitoring.health_check import get_system_health, get_overall_status


def test_overall_status():

    """
    Test overall system health status.
    """

    assert get_overall_status("Healthy", "Healthy", "Healthy") == "Healthy"

    assert get_overall_status("Warning", "Healthy", "Healthy") == "Warning"

    assert get_overall_status("Healthy", "Warning", "Healthy") == "Warning"

    assert get_overall_status("Healthy", "Healthy", "Critical") == "Critical"

    assert get_overall_status("Warning", "Critical", "Healthy") == "Critical"

    print("Overall health status tests passed!")


def test_system_health():

    """
    Test the system health information.
    """

    health = get_system_health()

    assert isinstance(health, dict)

    assert "cpu" in health
    assert "memory" in health
    assert "disk" in health
    assert "overall_status" in health

    for component in ["cpu", "memory", "disk"]:

        assert isinstance(health[component], dict)

        assert "usage" in health[component]
        assert "status" in health[component]

        assert isinstance(health[component]["usage"], (int, float))

        assert 0 <= health[component]["usage"] <= 100

        assert health[component]["status"] in [
            "Healthy",
            "Warning",
            "Critical"
        ]

    assert health["overall_status"] in [
        "Healthy",
        "Warning",
        "Critical"
    ]

    print("System health information test passed!")


def main():

    """
    Run all health check tests.
    """

    print("Starting health check tests...")

    test_overall_status()

    test_system_health()

    print("All health check tests passed!")


if __name__ == "__main__":

    main()