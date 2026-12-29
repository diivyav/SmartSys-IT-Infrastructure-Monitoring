class IncidentClassifier:

    SEVERITY_LEVELS = {
        "DEBUG": "LOW",
        "INFO": "LOW",
        "WARNING": "MEDIUM",
        "ERROR": "HIGH",
        "CRITICAL": "CRITICAL"
    }

    def classify(self, log_level):

        level = log_level.upper()

        return self.SEVERITY_LEVELS.get(
            level,
            "UNKNOWN"
        )

    def determine_priority(self, severity):

        priorities = {
            "CRITICAL": 1,
            "HIGH": 2,
            "MEDIUM": 3,
            "LOW": 4,
            "UNKNOWN": 5
        }

        return priorities.get(severity, 5)