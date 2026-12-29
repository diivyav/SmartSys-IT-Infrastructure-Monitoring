import logging
from pathlib import Path
from datetime import datetime
from collections import Counter


class LogAnalyzer:

    SUPPORTED_LEVELS = {
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL"
    }

    def __init__(self):
        self.timestamp_format = "%Y-%m-%d %H:%M:%S"

    # 1. Parse individual log entries
    def parse_log_line(self, line):

        parts = line.strip().split(" ", 3)

        if len(parts) != 4:
            return None

        timestamp_text = parts[0] + " " + parts[1]
        level = parts[2].upper()
        message = parts[3]

        if level not in self.SUPPORTED_LEVELS:
            return None

        try:
            timestamp = datetime.strptime(
                timestamp_text,
                self.timestamp_format
            )

        except ValueError:
            return None

        return {
            "timestamp": timestamp.isoformat(),
            "level": level,
            "message": message
        }

    # 2. Analyse an application log file
    def analyze_file(self, file_path):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Log file not found: {path}"
            )

        if not path.is_file():
            raise ValueError("Provided path is not a file.")

        entries = []
        invalid_entries = []

        with path.open("r", encoding="utf-8") as file:

            for line_number, line in enumerate(file, start=1):

                if not line.strip():
                    continue

                entry = self.parse_log_line(line)

                if entry is None:

                    invalid_entries.append({
                        "line_number": line_number,
                        "content": line.strip()
                    })

                else:
                    entries.append(entry)

        return entries, invalid_entries

    # 3. Generate log summary
    def generate_summary(self, entries):

        counts = Counter(
            entry["level"] for entry in entries
        )

        summary = {
            "total_entries": len(entries),
            "debug": counts["DEBUG"],
            "info": counts["INFO"],
            "warning": counts["WARNING"],
            "error": counts["ERROR"],
            "critical": counts["CRITICAL"],
            "total_issues": (
                counts["WARNING"]
                + counts["ERROR"]
                + counts["CRITICAL"]
            )
        }

        return summary

    # 4. Extract important incidents
    def extract_incidents(self, entries):

        incidents = []

        for entry in entries:

            if entry["level"] in (
                "WARNING",
                "ERROR",
                "CRITICAL"
            ):

                incidents.append({
                    "timestamp": entry["timestamp"],
                    "severity": entry["level"],
                    "description": entry["message"]
                })

        return incidents

    # 5. Analyse complete file
    def analyze(self, file_path):

        entries, invalid_entries = self.analyze_file(
            file_path
        )

        summary = self.generate_summary(entries)

        incidents = self.extract_incidents(entries)

        return {
            "summary": summary,
            "incidents": incidents,
            "invalid_entries": invalid_entries
        }