import socket
from unittest.mock import patch, MagicMock

from monitoring.network_monitor import NetworkMonitor


def test_dns_resolution_success():

    monitor = NetworkMonitor()

    with patch(
        "monitoring.network_monitor.socket.gethostbyname",
        return_value="142.250.183.100"
    ):

        result = monitor.check_dns("google.com")

    assert result["status"] == "SUCCESS"
    assert result["ip_address"] == "142.250.183.100"


def test_dns_resolution_failure():

    monitor = NetworkMonitor()

    with patch(
        "monitoring.network_monitor.socket.gethostbyname",
        side_effect=socket.gaierror("DNS lookup failed")
    ):

        result = monitor.check_dns("invalid.example")

    assert result["status"] == "FAILED"
    assert "error" in result


def test_network_connection_success():
    monitor = NetworkMonitor()
    mock_connection = MagicMock()

    with patch(
        "monitoring.network_monitor.socket.create_connection",
        return_value=mock_connection
    ) as mock_create:

        result = monitor.check_connection("google.com", 443)

    assert result["status"] == "CONNECTED"
    assert result["hostname"] == "google.com"
    assert "response_time_ms" in result

    mock_create.assert_called_once_with(
        ("google.com", 443),
        timeout=5
    )

    mock_connection.__enter__.assert_called_once()
    mock_connection.__exit__.assert_called_once()


def test_network_connection_failure():

    monitor = NetworkMonitor()

    with patch(
        "monitoring.network_monitor.socket.create_connection",
        side_effect=socket.timeout("Connection timed out")
    ):

        result = monitor.check_connection("google.com", 443)

    assert result["status"] == "DISCONNECTED"
    assert "error" in result


def test_multiple_endpoint_monitoring():

    monitor = NetworkMonitor()

    with patch.object(
        monitor,
        "check_connection",
        return_value={
            "hostname": "google.com",
            "status": "CONNECTED",
            "response_time_ms": 25
        }
    ):

        endpoints = [
            ("google.com", 443),
            ("github.com", 443),
            ("microsoft.com", 443)
        ]

        results = monitor.monitor_endpoints(endpoints)

    assert len(results) == 3

    for result in results:
        assert result["status"] == "CONNECTED"