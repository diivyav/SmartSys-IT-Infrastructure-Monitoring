import socket
import time
from datetime import datetime


class NetworkMonitor:

    def __init__(self, timeout=5):
        self.timeout = timeout

    # 1. Check DNS resolution
    def check_dns(self, hostname):

        try:
            ip_address = socket.gethostbyname(hostname)

            return {
                "hostname": hostname,
                "ip_address": ip_address,
                "status": "SUCCESS",
                "timestamp": datetime.now().isoformat(timespec="seconds")
            }

        except socket.gaierror as error:

            return {
                "hostname": hostname,
                "status": "FAILED",
                "error": str(error)
            }

    # 2. Check network connectivity
    def check_connection(self, hostname, port=443):

        start_time = time.perf_counter()

        try:
            with socket.create_connection(
                (hostname, port),
                timeout=self.timeout
            ):

                response_time = (
                    time.perf_counter() - start_time
                ) * 1000

                return {
                    "hostname": hostname,
                    "port": port,
                    "status": "CONNECTED",
                    "response_time_ms": round(response_time, 2),
                    "timestamp": datetime.now().isoformat(
                        timespec="seconds"
                    )
                }

        except (socket.timeout, socket.gaierror, OSError) as error:

            return {
                "hostname": hostname,
                "port": port,
                "status": "DISCONNECTED",
                "error": str(error),
                "timestamp": datetime.now().isoformat(
                    timespec="seconds"
                )
            }

    # 3. Monitor multiple network endpoints
    def monitor_endpoints(self, endpoints):

        results = []

        for hostname, port in endpoints:

            result = self.check_connection(hostname, port)

            results.append(result)

        return results