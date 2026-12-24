# ITOps360 – IT Operations Monitoring System

A Python-based IT Operations Monitoring System designed to collect system performance metrics, evaluate system health, log operational events, detect health status changes, and store monitoring data in a local SQLite database.

ITOps360 is a hands-on portfolio project developed to build practical experience in Python programming, system monitoring, automation, database management, SQL, testing, and IT operations.

## Project Overview

ITOps360 provides a modular approach to monitoring essential system resources, including CPU, memory, disk, and network activity.

The system evaluates resource utilization, assigns health statuses, records operational events, and periodically collects monitoring metrics. It also stores historical system metrics and alert records in an SQLite database for future reporting and analysis.

## Features

### 1. System Information Monitoring
- Collect operating system and system information.
- Retrieve hostname and platform details.
- Monitor essential system resources.

### 2. CPU Monitoring
- Monitor overall CPU utilization.
- Retrieve per-core CPU usage.
- Collect CPU frequency information.
- Evaluate CPU health using predefined thresholds.

### 3. Memory Monitoring
- Retrieve total and available memory.
- Monitor memory utilization.
- Evaluate memory health status.

### 4. Disk Monitoring
- Retrieve total, used, and available disk space.
- Monitor disk utilization.
- Evaluate disk health status.

### 5. Network Monitoring
- Collect network bytes sent and received.
- Track network packets sent and received.
- Retrieve network I/O statistics using `psutil`.
- Track cumulative network I/O statistics rather than real-time network throughput.

### 6. System Health Assessment
- Combine CPU, memory, and disk monitoring results.
- Assign an overall system health status.
- Identify potential resource utilization issues.

Health status thresholds:

| Status | Resource Utilization |
|---|---|
| Healthy | Below 80% |
| Warning | 80%–89.9% |
| Critical | 90% or higher |

### 7. Logging and Error Handling
- Record system monitoring events.
- Support INFO, WARNING, and ERROR logging levels.
- Write logs to `logs/itops360.log`.
- Handle and record application errors.

### 8. Automated Monitoring and Alerts
- Run system health checks periodically.
- Support configurable monitoring intervals.
- Detect changes in overall system health.
- Generate log alerts when health status changes.
- Record health status changes in the database.
- Handle keyboard interruption and stop monitoring gracefully.

### 9. SQLite Database Integration
- Create and initialize a local SQLite database.
- Store CPU, memory, and disk metrics.
- Record overall system health status.
- Store alert history and health status changes.
- Retrieve recent monitoring metrics and alert records.
- Use parameterized SQL queries for database operations.

## Technologies Used

- **Python** – Core programming language.
- **psutil** – System and process monitoring.
- **SQLite** – Local database for monitoring metrics and alerts.
- **SQL** – Database queries and data analysis.
- **sqlite3** – Python interface for SQLite.
- **logging** – Application logging and error tracking.
- **unittest** – Automated testing.
- **unittest.mock** – Mock dependencies during testing.
- **Git and GitHub** – Version control and project management.
- **VS Code** – Development environment.
- **macOS** – Current development environment.

## Project Structure

```text
ITOPS360/
├── src/
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── system_monitor.py
│   │   ├── cpu_monitor.py
│   │   ├── memory_monitor.py
│   │   ├── disk_monitor.py
│   │   ├── network_monitor.py
│   │   ├── health_check.py
│   │   └── logger.py
│   │
│   ├── automation/
│   │   ├── __init__.py
│   │   ├── scheduler.py
│   │   └── alert_manager.py
│   │
│   └── database/
│       ├── __init__.py
│       └── database_manager.py
│
├── tests/
│   ├── test_logger.py
│   ├── test_error_handling.py
│   ├── test_cpu_monitor.py
│   ├── test_memory_monitor.py
│   ├── test_disk_monitor.py
│   ├── test_network_monitor.py
│   ├── test_alert_manager.py
│   ├── test_scheduler.py
│   └── test_database_manager.py
│
├── data/                 # Local SQLite database (not committed)
├── logs/                 # Application logs (not committed)
├── docs/
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/stevenguyen05-lab/ITOPS360.git
cd ITOPS360
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 3. Activate the Virtual Environment

macOS / Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install psutil
```

### 5. Run System Monitoring

```bash
python -m src.monitoring.system_monitor
```

### 6. Run Automated Monitoring

```bash
python -m src.automation.scheduler
```

The scheduler runs system health checks every 60 seconds by default. Press `Ctrl+C` to stop monitoring gracefully.

The SQLite database is initialized automatically when the scheduler starts.

### 7. Run Automated Tests

Run the complete test suite:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Database and Data Storage

ITOps360 uses SQLite to store monitoring information locally.

**Database location:**

```text
data/itops360.db
```

The database contains two primary tables:

**system_metrics**
- `id`
- `timestamp`
- `cpu_usage`
- `memory_usage`
- `disk_usage`
- `overall_status`

**alerts**
- `id`
- `timestamp`
- `previous_status`
- `current_status`
- `message`

The database supports historical monitoring queries and provides a foundation for future reporting and visualization.

The SQLite database and application logs are excluded from Git tracking to avoid committing local runtime data.

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Initial System Monitoring | Completed |
| Phase 2 | Logging and Error Handling | Completed |
| Phase 3 | Advanced System Monitoring and Health Checks | Completed |
| Phase 4 | Automated Monitoring and Alerts | Completed |
| Phase 5 | Database Integration, SQL Reporting, and Visualization | In Progress |
| Phase 6 | Documentation and Portfolio Preparation | Planned |

## Project Goals

Through ITOps360, I aim to gain practical experience with:

- Python scripting and modular programming.
- Operating system resource monitoring.
- IT operations and system health management.
- Automation and scheduled monitoring.
- Application logging and error handling.
- SQLite database management and SQL queries.
- Automated testing and troubleshooting.
- Version control using Git and GitHub.
- Building and documenting a practical IT portfolio project.

## Project Status

Phases 1–4 have been implemented and tested. SQLite database integration has also been implemented, including automated storage of system metrics and alert history.

The project is currently progressing through Phase 5, focusing on SQL reporting, data analysis, and visualization.

Future development will focus on improving reporting capabilities and preparing the project for portfolio presentation.
