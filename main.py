from pathlib import Path
from datetime import datetime

from monitoring.system_monitor import SystemMonitor
from monitoring.network_monitor import NetworkMonitor

from log_management.log_analyzer import LogAnalyzer

from incident_management.classifier import IncidentClassifier
from incident_management.incident_manager import IncidentManager

from database.database_manager import DatabaseManager
from reports.report_generator import ReportGenerator


# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parent
LOG_FILE = PROJECT_ROOT / "logs" / "application.log"


class SmartSysApplication:

    def __init__(self):

        print("\n" + "=" * 65)
        print("       SMARTSYS - IT INFRASTRUCTURE MONITORING SYSTEM")
        print("=" * 65)

        # Initialize components
        self.database = DatabaseManager()

        self.system_monitor = SystemMonitor(
            database=self.database
        )

        self.network_monitor = NetworkMonitor()

        self.log_analyzer = LogAnalyzer()

        self.classifier = IncidentClassifier()

        self.incident_manager = IncidentManager(
            database=self.database
        )

        self.report_generator = ReportGenerator()

    def monitor_system(self):

        print("\n[1] SYSTEM HEALTH MONITORING")
        print("-" * 45)

        metrics = self.system_monitor.get_system_metrics()

        if "error" in metrics:
            print("System monitoring failed:", metrics["error"])
            return

        health = self.system_monitor.check_system_health(metrics)

        print(f"Operating System : {metrics['operating_system']}")
        print(f"Processor        : {metrics['processor']}")
        print(f"CPU Usage        : {metrics['cpu_usage']}%")
        print(f"RAM Usage        : {metrics['ram_usage']}%")
        print(f"Total RAM        : {metrics['total_ram_gb']} GB")
        print(f"Available RAM    : {metrics['available_ram_gb']} GB")
        print(f"Disk Usage       : {metrics['disk_usage']}%")
        print(f"Free Disk        : {metrics['free_disk_gb']} GB")

        print(f"\nSystem Status    : {health['status']}")

        if health["alerts"]:

            for alert in health["alerts"]:
                print("ALERT:", alert)

                severity = (
                    "CRITICAL"
                    if health["status"] == "CRITICAL"
                    else "MEDIUM"
                )

                self.incident_manager.create_incident(
                    alert,
                    severity
                )

        else:
            print("No system health issues detected.")

        print("\nTop Memory-Using Processes:")

        processes = self.system_monitor.get_top_processes(5)

        for process in processes:

            print(
                f"PID: {process['pid']} | "
                f"Name: {process['name']} | "
                f"Memory: {process['memory_usage']}%"
            )

        report = self.report_generator.generate_system_report(
            metrics
        )

        print("\nSystem report generated:", report.name)

    def monitor_network(self):

        print("\n[2] NETWORK CONNECTIVITY MONITORING")
        print("-" * 45)

        endpoints = [
            ("google.com", 443),
            ("github.com", 443),
            ("microsoft.com", 443)
        ]

        results = self.network_monitor.monitor_endpoints(
            endpoints
        )

        for result in results:

            hostname = result["hostname"]
            status = result["status"]

            print(f"\nEndpoint : {hostname}")
            print(f"Status   : {status}")

            if status == "CONNECTED":

                print(
                    "Connection Time:",
                    result["response_time_ms"],
                    "ms"
                )

            else:

                print("Error:", result.get("error", "Unknown error"))

                self.incident_manager.create_incident(
                    f"Network connection failed: {hostname}",
                    "HIGH"
                )

        return results

    def analyse_application_logs(self):

        print("\n[3] APPLICATION LOG ANALYSIS")
        print("-" * 45)

        if not LOG_FILE.exists():

            print("Application log file not found.")
            return

        analysis = self.log_analyzer.analyze(LOG_FILE)

        summary = analysis["summary"]

        print("Total Log Entries :", summary["total_entries"])
        print("INFO              :", summary["info"])
        print("WARNING           :", summary["warning"])
        print("ERROR             :", summary["error"])
        print("CRITICAL          :", summary["critical"])
        print("Total Issues      :", summary["total_issues"])

        print("\nDetected Issues:")

        if not analysis["incidents"]:

            print("No application issues detected.")

        else:

            for log_incident in analysis["incidents"]:

                severity = self.classifier.classify(
                    log_incident["severity"]
                )

                print(
                    f"\nSeverity: {severity}"
                    f"\nDescription: {log_incident['description']}"
                )

                self.incident_manager.create_incident(
                    log_incident["description"],
                    severity
                )

        report = self.report_generator.generate_log_report(
            analysis
        )

        print("\nLog analysis report generated:", report.name)

        if analysis["invalid_entries"]:

            print(
                "Invalid log entries:",
                len(analysis["invalid_entries"])
            )

    def generate_incident_report(self):

        print("\n[4] INCIDENT MANAGEMENT")
        print("-" * 45)

        incidents = self.incident_manager.get_all_incidents()

        statistics = (
            self.incident_manager.get_incident_statistics()
        )

        print("Total Incidents    :", statistics["total_incidents"])
        print("Open Incidents     :", statistics["open_incidents"])
        print("Resolved Incidents :", statistics["resolved_incidents"])

        if incidents:

            print("\nIncident Details:")

            for incident in incidents:

                print(
                    f"\nID          : {incident['incident_id']}"
                    f"\nDescription : {incident['description']}"
                    f"\nSeverity    : {incident['severity']}"
                    f"\nStatus      : {incident['status']}"
                    f"\nCreated     : {incident['created_at']}"
                )

        else:

            print("\nNo incidents recorded.")

        report = self.report_generator.generate_incident_report(
            incidents
        )

        print("\nIncident report generated:", report.name)

    def run(self):

        start_time = datetime.now()

        try:

            self.monitor_system()

            self.monitor_network()

            self.analyse_application_logs()

            self.generate_incident_report()

        except Exception as error:

            print("\nAPPLICATION ERROR:", error)

        finally:

            print("\n" + "=" * 65)
            print("              SMARTSYS EXECUTION COMPLETED")
            print("=" * 65)

            print(
                "Execution Time:",
                datetime.now() - start_time
            )

            print(
                "Database Location:",
                self.database.database_path
            )

            print("=" * 65)


if __name__ == "__main__":

    application = SmartSysApplication()

    application.run()