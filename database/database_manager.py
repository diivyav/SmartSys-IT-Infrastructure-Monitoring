import sqlite3
from pathlib import Path
from datetime import datetime
from contextlib import closing


class DatabaseManager:

    def __init__(self, database_name="smartsys.db"):
        project_root = Path(__file__).resolve().parent.parent

        self.database_path = project_root / "data" / database_name
        self.database_path.parent.mkdir(parents=True, exist_ok=True)

        self.create_tables()

    def get_connection(self):
        connection = sqlite3.connect(
            self.database_path,
            timeout=10
        )
        connection.row_factory = sqlite3.Row
        return connection

    def create_tables(self):

        with closing(self.get_connection()) as connection:
            with connection:

                connection.execute("""
                    CREATE TABLE IF NOT EXISTS system_metrics (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp TEXT NOT NULL,
                        cpu_usage REAL NOT NULL,
                        ram_usage REAL NOT NULL,
                        disk_usage REAL NOT NULL,
                        operating_system TEXT
                    )
                """)

                connection.execute("""
                    CREATE TABLE IF NOT EXISTS incidents (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        incident_id TEXT UNIQUE NOT NULL,
                        description TEXT NOT NULL,
                        severity TEXT NOT NULL,
                        status TEXT DEFAULT 'OPEN',
                        created_at TEXT NOT NULL,
                        resolved_at TEXT
                    )
                """)

                connection.execute("""
                    CREATE INDEX IF NOT EXISTS idx_metrics_timestamp
                    ON system_metrics(timestamp)
                """)

                connection.execute("""
                    CREATE INDEX IF NOT EXISTS idx_incident_status
                    ON incidents(status)
                """)

    # SYSTEM METRICS

    def save_system_metrics(self, metrics):

        required = [
            "timestamp",
            "cpu_usage",
            "ram_usage",
            "disk_usage",
            "operating_system"
        ]

        for field in required:
            if field not in metrics:
                raise ValueError(f"Missing metric: {field}")

        with closing(self.get_connection()) as connection:
            with connection:

                cursor = connection.execute("""
                    INSERT INTO system_metrics (
                        timestamp, cpu_usage, ram_usage,
                        disk_usage, operating_system
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    metrics["timestamp"],
                    metrics["cpu_usage"],
                    metrics["ram_usage"],
                    metrics["disk_usage"],
                    metrics["operating_system"]
                ))

                return cursor.lastrowid

    def get_system_metrics(self, limit=100):

        if limit <= 0:
            raise ValueError("Limit must be greater than zero.")

        with closing(self.get_connection()) as connection:

            rows = connection.execute("""
                SELECT *
                FROM system_metrics
                ORDER BY id DESC
                LIMIT ?
            """, (limit,)).fetchall()

            return [dict(row) for row in rows]

    # INCIDENT MANAGEMENT

    def save_incident(self, incident):

        required = [
            "incident_id",
            "description",
            "severity",
            "status",
            "created_at",
            "resolved_at"
        ]

        for field in required:
            if field not in incident:
                raise ValueError(f"Missing incident field: {field}")

        normalized_description = (
            incident["description"].strip().casefold()
        )

        if not normalized_description:
            raise ValueError("Incident description cannot be empty.")

        with closing(self.get_connection()) as connection:

            connection.execute("BEGIN IMMEDIATE")

            existing = connection.execute("""
                SELECT *
                FROM incidents
                WHERE LOWER(TRIM(description)) = LOWER(?)
                AND status = 'OPEN'
                ORDER BY created_at DESC
                LIMIT 1
            """, (normalized_description,)).fetchone()

            if existing:
                connection.commit()
                return dict(existing), False

            connection.execute("""
                INSERT INTO incidents (
                    incident_id,
                    description,
                    severity,
                    status,
                    created_at,
                    resolved_at
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                incident["incident_id"],
                incident["description"].strip(),
                incident["severity"],
                incident["status"],
                incident["created_at"],
                incident["resolved_at"]
            ))

            connection.commit()

            return incident, True

    def get_all_incidents(self):

        with closing(self.get_connection()) as connection:

            rows = connection.execute("""
                SELECT *
                FROM incidents
                ORDER BY created_at DESC
            """).fetchall()

            return [dict(row) for row in rows]

    def get_open_incidents(self):

        with closing(self.get_connection()) as connection:

            rows = connection.execute("""
                SELECT *
                FROM incidents
                WHERE status = 'OPEN'
                ORDER BY created_at DESC
            """).fetchall()

            return [dict(row) for row in rows]

    def resolve_incident(self, incident_id):

        resolved_at = datetime.now().isoformat(timespec="seconds")

        with closing(self.get_connection()) as connection:
            with connection:

                cursor = connection.execute("""
                    UPDATE incidents
                    SET status = 'RESOLVED',
                        resolved_at = ?
                    WHERE incident_id = ?
                    AND status = 'OPEN'
                """, (resolved_at, incident_id))

                return cursor.rowcount > 0

    def get_incident_statistics(self):

        with closing(self.get_connection()) as connection:

            result = connection.execute("""
                SELECT
                    COUNT(*) AS total_incidents,
                    SUM(CASE WHEN status = 'OPEN' THEN 1 ELSE 0 END)
                        AS open_incidents,
                    SUM(CASE WHEN status = 'RESOLVED' THEN 1 ELSE 0 END)
                        AS resolved_incidents
                FROM incidents
            """).fetchone()

            return {
                "total_incidents": result["total_incidents"],
                "open_incidents": result["open_incidents"] or 0,
                "resolved_incidents": result["resolved_incidents"] or 0
            }