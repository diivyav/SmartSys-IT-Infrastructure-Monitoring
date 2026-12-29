from datetime import datetime
from uuid import uuid4

from database.database_manager import DatabaseManager


class IncidentManager:

    def __init__(self, database=None):
        self.database = database or DatabaseManager()

    def create_incident(self, description, severity):

        if not description or not description.strip():
            raise ValueError("Incident description cannot be empty.")

        severity = severity.upper()

        valid_severities = {
            "LOW",
            "MEDIUM",
            "HIGH",
            "CRITICAL"
        }

        if severity not in valid_severities:
            raise ValueError("Invalid incident severity.")

        incident = {
            "incident_id": str(uuid4())[:8].upper(),
            "description": description.strip(),
            "severity": severity,
            "status": "OPEN",
            "created_at": datetime.now().isoformat(
                timespec="seconds"
            ),
            "resolved_at": None
        }

        saved_incident, created = self.database.save_incident(
            incident
        )

        return saved_incident

    def get_all_incidents(self):
        return self.database.get_all_incidents()

    def get_open_incidents(self):
        return self.database.get_open_incidents()

    def resolve_incident(self, incident_id):
        return self.database.resolve_incident(incident_id)

    def get_incident_statistics(self):
        return self.database.get_incident_statistics()