
from src.monitoring.network_monitor import get_network_info


def main():

    print("Starting network monitoring tests...")

    network_info = get_network_info()

    assert isinstance(network_info, dict)

    assert "bytes_sent" in network_info
    assert "bytes_recv" in network_info
    assert "packets_sent" in network_info
    assert "packets_recv" in network_info

    print("Network information test passed:", network_info)

    bytes_sent = network_info["bytes_sent"]

    assert isinstance(bytes_sent, (int, float))
    assert bytes_sent >= 0

    print("Bytes sent test passed:", bytes_sent, "bytes")

    bytes_recv = network_info["bytes_recv"]

    assert isinstance(bytes_recv, (int, float))
    assert bytes_recv >= 0

    print("Bytes received test passed:", bytes_recv, "bytes")

    packets_sent = network_info["packets_sent"]

    assert isinstance(packets_sent, (int, float))
    assert packets_sent >= 0

    print("Packets sent test passed:", packets_sent)

    packets_recv = network_info["packets_recv"]

    assert isinstance(packets_recv, (int, float))
    assert packets_recv >= 0

    print("Packets received test passed:", packets_recv)


if __name__ == "__main__":

    main()
