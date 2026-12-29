import pandas as pd
from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def __init__(self):

        self.project_root = Path(__file__).resolve().parent.parent

        self.report_folder = self.project_root / "reports" / "generated"

        self.report_folder.mkdir(
            parents=True,
            exist_ok=True
        )

    # 1. Generate system monitoring report
    def generate_system_report(self, metrics):

        filename = (
            f"system_report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        report_path = self.report_folder / filename

        dataframe = pd.DataFrame([metrics])

        dataframe.to_csv(
            report_path,
            index=False
        )

        return report_path

    # 2. Generate incident report
    def generate_incident_report(self, incidents):

        filename = (
            f"incident_report_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        report_path = self.report_folder / filename

        dataframe = pd.DataFrame(incidents)

        dataframe.to_csv(
            report_path,
            index=False
        )

        return report_path

    # 3. Generate log analysis report
    def generate_log_report(self, analysis):

        filename = (
            f"log_analysis_"
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )

        report_path = self.report_folder / filename

        summary = analysis["summary"]

        dataframe = pd.DataFrame(
            [summary]
        )

        dataframe.to_csv(
            report_path,
            index=False
        )

        return report_path