import pytest
from monitoring.system_monitor import SystemMonitor


@pytest.fixture
def monitor():
    return SystemMonitor()


def test_system_metrics_structure(monitor):

    metrics = monitor.get_system_metrics()

    assert "error" not in metrics
    assert "cpu_usage" in metrics
    assert "ram_usage" in metrics
    assert "disk_usage" in metrics


def test_cpu_usage_valid_range(monitor):

    metrics = monitor.get_system_metrics()

    assert 0 <= metrics["cpu_usage"] <= 100


def test_ram_usage_valid_range(monitor):

    metrics = monitor.get_system_metrics()

    assert 0 <= metrics["ram_usage"] <= 100


def test_disk_usage_valid_range(monitor):

    metrics = monitor.get_system_metrics()

    assert 0 <= metrics["disk_usage"] <= 100


def test_healthy_system():

    monitor = SystemMonitor()

    metrics = {
        "cpu_usage": 30,
        "ram_usage": 40,
        "disk_usage": 50
    }

    result = monitor.check_system_health(metrics)

    assert result["status"] == "HEALTHY"
    assert result["alerts"] == []


def test_high_cpu_warning():

    monitor = SystemMonitor()

    metrics = {
        "cpu_usage": 95,
        "ram_usage": 40,
        "disk_usage": 50
    }

    result = monitor.check_system_health(metrics)

    assert result["status"] == "WARNING"
    assert "High CPU usage detected" in result["alerts"]


def test_critical_disk_alert():

    monitor = SystemMonitor()

    metrics = {
        "cpu_usage": 30,
        "ram_usage": 40,
        "disk_usage": 95
    }

    result = monitor.check_system_health(metrics)

    assert result["status"] == "CRITICAL"