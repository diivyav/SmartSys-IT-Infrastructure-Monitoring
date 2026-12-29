from incident_management.classifier import IncidentClassifier
from incident_management.incident_manager import IncidentManager
from database.database_manager import DatabaseManager


import uuid


def create_test_manager(tmp_path):

    database = DatabaseManager()

    # Give every test its own temporary database
    database.database_path = tmp_path / "test_smartsys.db"

    database.create_tables()

    return IncidentManager(database)


def test_warning_classification():

    classifier = IncidentClassifier()

    assert classifier.classify("WARNING") == "MEDIUM"


def test_error_classification():

    classifier = IncidentClassifier()

    assert classifier.classify("ERROR") == "HIGH"


def test_critical_classification():

    classifier = IncidentClassifier()

    assert classifier.classify("CRITICAL") == "CRITICAL"


def test_incident_creation(tmp_path):

    manager = create_test_manager(tmp_path)

    incident = manager.create_incident(
        "Database connection failed",
        "HIGH"
    )

    assert incident["description"] == "Database connection failed"
    assert incident["severity"] == "HIGH"
    assert incident["status"] == "OPEN"
    assert incident["incident_id"]

    saved = manager.get_all_incidents()

    assert len(saved) == 1


def test_resolve_incident(tmp_path):

    manager = create_test_manager(tmp_path)

    incident = manager.create_incident(
        "High CPU usage",
        "MEDIUM"
    )

    result = manager.resolve_incident(
        incident["incident_id"]
    )

    assert result is True

    # Verify the updated record from SQLite
    saved_incidents = manager.get_all_incidents()

    assert saved_incidents[0]["status"] == "RESOLVED"
    assert saved_incidents[0]["resolved_at"] is not None


def test_incident_statistics(tmp_path):

    manager = create_test_manager(tmp_path)

    manager.create_incident("CPU alert", "HIGH")
    manager.create_incident("RAM alert", "MEDIUM")

    stats = manager.get_incident_statistics()

    assert stats["total_incidents"] == 2
    assert stats["open_incidents"] == 2
    assert stats["resolved_incidents"] == 0