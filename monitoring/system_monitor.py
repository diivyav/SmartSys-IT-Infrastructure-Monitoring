import psutil
import platform
from datetime import datetime


class SystemMonitor:

    def __init__(self, database=None):
        self.database = database

        self.disk_path = (
            "C:\\" if platform.system() == "Windows" else "/"
        )

    def get_system_metrics(self):

        try:
            cpu_usage = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage(self.disk_path)

            metrics = {
                "timestamp": datetime.now().isoformat(
                    timespec="seconds"
                ),
                "operating_system": platform.system(),
                "processor": platform.processor(),
                "cpu_usage": round(cpu_usage, 2),
                "ram_usage": round(memory.percent, 2),
                "total_ram_gb": round(
                    memory.total / (1024 ** 3), 2
                ),
                "available_ram_gb": round(
                    memory.available / (1024 ** 3), 2
                ),
                "disk_usage": round(disk.percent, 2),
                "total_disk_gb": round(
                    disk.total / (1024 ** 3), 2
                ),
                "free_disk_gb": round(
                    disk.free / (1024 ** 3), 2
                )
            }

            # Save metrics when a database is connected
            if self.database is not None:
                self.database.save_system_metrics(metrics)

            return metrics

        except (OSError, psutil.Error) as error:
            return {"error": str(error)}

    def check_system_health(self, metrics):

        if "error" in metrics:
            return {
                "status": "UNKNOWN",
                "alerts": [metrics["error"]]
            }

        alerts = []

        if metrics["cpu_usage"] > 80:
            alerts.append("High CPU usage detected")

        if metrics["ram_usage"] > 85:
            alerts.append("High RAM usage detected")

        if metrics["disk_usage"] > 90:
            alerts.append("Low disk space detected")

        if any("Low disk space" in alert for alert in alerts):
            status = "CRITICAL"

        elif alerts:
            status = "WARNING"

        else:
            status = "HEALTHY"

        return {
            "status": status,
            "alerts": alerts
        }

    def get_top_processes(self, limit=5):

        processes = []

        for process in psutil.process_iter(
            ["pid", "name", "cpu_percent", "memory_percent"]
        ):

            try:
                info = process.info

                processes.append({
                    "pid": info["pid"],
                    "name": info["name"],
                    "cpu_usage": round(
                        info["cpu_percent"] or 0, 2
                    ),
                    "memory_usage": round(
                        info["memory_percent"] or 0, 2
                    )
                })

            except (
                psutil.NoSuchProcess,
                psutil.AccessDenied,
                psutil.ZombieProcess
            ):
                continue

        processes.sort(
            key=lambda process: process["memory_usage"],
            reverse=True
        )

        return processes[:limit]