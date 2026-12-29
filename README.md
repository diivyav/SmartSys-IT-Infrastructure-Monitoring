# SmartSys – Intelligent IT Infrastructure Monitoring & Incident Management System

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Testing](https://img.shields.io/badge/Testing-Pytest-green)

## Overview

SmartSys is a Python-based IT infrastructure monitoring and incident management system designed to monitor system health, check network connectivity, analyze application logs, and manage technical incidents.

The application provides a centralized Streamlit dashboard to visualize system performance, review historical metrics, monitor network endpoints, track incidents, and export reports.

The project demonstrates practical concepts in Python development, operating system monitoring, networking, database management, software testing, and troubleshooting.

## Key Features

### 1. System Monitoring
- Monitor CPU utilization.
- Track RAM usage and available memory.
- Monitor disk utilization and available storage.
- Retrieve operating system and processor information.
- Identify resource-intensive processes.
- Detect system health warnings using configurable thresholds.

### 2. Network Monitoring
- Perform DNS resolution checks.
- Test TCP connectivity to network endpoints.
- Measure TCP connection establishment time.
- Identify unavailable endpoints.
- Display network monitoring results.

### 3. Application Log Analysis
- Parse structured application log entries.
- Identify DEBUG, INFO, WARNING, ERROR, and CRITICAL messages.
- Extract potential incidents from application logs.
- Generate log analysis reports.

### 4. Incident Management
- Automatically classify incidents by severity.
- Assign incident priorities.
- Generate unique incident IDs.
- Track OPEN and RESOLVED incidents.
- Prevent duplicate open incidents with matching descriptions.
- Maintain incident history using SQLite.

### 5. Interactive Dashboard
- Live system resource monitoring.
- Historical performance visualizations.
- Network connectivity checks.
- Incident statistics and filtering.
- Incident resolution functionality.
- CSV report downloads.

### 6. Reporting
- System performance reports.
- Incident reports.
- Application log analysis reports.
- CSV export functionality.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| System Monitoring | psutil |
| Data Analysis | Pandas |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Database | SQLite |
| Networking | Socket, DNS |
| Testing | Pytest |
| Version Control | Git and GitHub |

## Project Architecture

```text
SmartSys_IT_Monitoring/
│
├── monitoring/
│   ├── system_monitor.py
│   └── network_monitor.py
│
├── incident_management/
│   ├── classifier.py
│   └── incident_manager.py
│
├── log_management/
│   └── log_analyzer.py
│
├── database/
│   └── database_manager.py
│
├── reports/
│   ├── report_generator.py
│   └── generated/
│
├── dashboard/
│   └── app.py
│
├── tests/
│   ├── test_system.py
│   ├── test_network.py
│   ├── test_logs.py
│   └── test_incidents.py
│
├── logs/
│   └── application.log
│
├── data/
├── screenshots/
├── main.py
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.13
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/diivyav/SmartSys-IT-Infrastructure-Monitoring.git
```

### 2. Navigate to the project directory

```bash
cd SmartSys-IT-Infrastructure-Monitoring
```

### 3. Create a virtual environment

```bash
py -3.13 -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install psutil pandas streamlit plotly pytest
```

### 6. Launch the dashboard

```bash
python -m streamlit run dashboard/app.py
```

### 7. Run the monitoring application

```bash
python main.py
```

## Running Tests

Execute the test suite using:

```bash
python -m pytest tests -v
```

The tests cover:
- System monitoring.
- Network connectivity.
- Application log analysis.
- Incident classification and management.
- Database persistence and incident resolution.

## Incident Severity Classification

| Log Level | Incident Severity |
|---|---|
| DEBUG | LOW |
| INFO | LOW |
| WARNING | MEDIUM |
| ERROR | HIGH |
| CRITICAL | CRITICAL |

## Database

SmartSys uses SQLite for persistent storage.

The database maintains:
- System performance metrics.
- Incident descriptions.
- Incident severity.
- Incident status.
- Incident creation timestamps.
- Incident resolution timestamps.

## Project Limitations and Scope

- Application log analysis currently uses a sample application log file.
- Network response time represents TCP connection establishment time, not full internet speed.
- System monitoring is intended for local infrastructure monitoring and demonstration purposes.
- The project is not a replacement for enterprise-grade infrastructure monitoring platforms.

## Future Enhancements

- Windows Event Log integration.
- Email notifications for critical incidents.
- Additional network diagnostics.
- Authentication and role-based access.
- Advanced incident analytics.
- Deployment on a cloud platform.

## Learning Outcomes

This project demonstrates practical knowledge of:

- Python programming and modular development.
- Operating system resource monitoring.
- Networking fundamentals and TCP connectivity.
- Log analysis and incident classification.
- SQLite database operations.
- Dashboard development and data visualization.
- Software testing and debugging.
- Git-based version control.

## Author

**Divya Sri V**

BCA – Data Analytics

GitHub: https://github.com/diivyav

LinkedIn: https://linkedin.com/in/divya-sri-62679a342/
