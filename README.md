# ITOps360 – IT Operations Monitoring System

A Python-based IT Operations Monitoring System built with Python and psutil to monitor CPU, memory, disk, and network metrics, automate system health checks and alerts, store historical data in SQLite, generate SQL reports, and visualize performance using Matplotlib.

ITOps360 is a hands-on portfolio project focused on developing practical skills in Python programming, system monitoring, automation, database management, SQL reporting, data visualization, and IT operations.

## Project Overview

ITOps360 provides a modular approach to monitoring essential system resources, including CPU, memory, disk, and network activity.

The system evaluates resource utilization, assigns health statuses, records operational events, and periodically collects monitoring metrics. Historical system metrics and alert records are stored in an SQLite database for reporting and analysis.

The project also includes SQL-based reporting functions and Matplotlib visualizations to analyze historical monitoring data.


## System Monitoring Visualizations

The following charts are generated from monitoring data stored in the SQLite database.

### CPU Usage

![CPU Usage](reports/charts/cpu_usage.png)

### Memory Usage

![Memory Usage](reports/charts/memory_usage.png)

### Disk Usage

![Disk Usage](reports/charts/disk_usage.png)

### Daily Alert Frequency

![Daily Alert Frequency](reports/charts/alert_frequency.png)

### Alert Status Distribution

![Alert Status Distribution](reports/charts/alert_status_distribution.png)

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
- Associate alert records with system metric records using a foreign key.
- Enforce SQLite foreign key constraints.
- Retrieve recent monitoring metrics and alert records.
- Use parameterized SQL queries for database operations.

### 10. SQL Reporting and Data Analysis
- Generate overall system performance reports.
- Calculate average and maximum CPU, memory, and disk utilization.
- Generate daily monitoring summaries.
- Analyze daily average resource utilization.
- Report alert frequency by date.
- Analyze alert distribution by health status.

Reporting functions are implemented in `src/database/reporting.py`.

### 11. Data Visualization

- Generate CPU utilization charts.
- Generate memory utilization charts.
- Generate disk utilization charts.
- Generate daily alert frequency charts.
- Generate alert status distribution charts.
- Save generated charts as PNG files in `reports/charts/`.

Visualization functions are implemented in `src/visualization/system_charts.py`.

## Technologies Used

- **Python** – Core programming language.
- **psutil** – System and process monitoring.
- **SQLite** – Local database for monitoring metrics and alerts.
- **SQL** – Database queries, reporting, and data analysis.
- **sqlite3** – Python interface for SQLite.
- **Matplotlib** – Data visualization and chart generation.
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
│   ├── database/
│   │   ├── __init__.py
│   │   ├── database_manager.py
│   │   └── reporting.py
│   │
│   └── visualization/
│       ├── __init__.py
│       └── system_charts.py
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
│   ├── test_database_manager.py
│   ├── test_reporting.py
│   └── test_visualization.py
│
├── data/                 # Local SQLite database (not committed)
├── logs/                 # Application logs (not committed)
├── reports/
│   └── charts/
│       ├── alert_frequency.png
│       ├── alert_status_distribution.png
│       ├── cpu_usage.png
│       ├── disk_usage.png
│       └── memory_usage.png
│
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
python -m pip install psutil matplotlib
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
python -m unittest discover -s tests -v
```

The project currently includes 32 automated tests covering alert management, database operations, reporting, scheduling, and visualization.


## Database and Data Storage

ITOps360 uses SQLite to store monitoring information locally.

**Database location:**

```text
data/itops360.db
```

The database contains two primary tables.

**system_metrics**
- `id` – Primary key.
- `timestamp` – Monitoring record timestamp.
- `cpu_usage` – CPU utilization percentage.
- `memory_usage` – Memory utilization percentage.
- `disk_usage` – Disk utilization percentage.
- `overall_status` – Overall system health status.

**alerts**
- `id` – Primary key.
- `timestamp` – Alert timestamp.
- `previous_status` – Previous system health status.
- `current_status` – New system health status.
- `message` – Alert description.
- `metric_id` – Foreign key referencing `system_metrics.id`.

The `metric_id` relationship connects an alert to the monitoring metric record associated with that health status change.

The database supports historical monitoring queries, alert history analysis, and SQL-based reporting.

The SQLite database and application logs are excluded from Git tracking to avoid committing local runtime data.

## SQL Reporting

The reporting module is located at:

```text
src/database/reporting.py
```

It provides five reporting functions:

| Function | Description |
|---|---|
| `get_system_performance_report()` | Calculates overall system performance statistics. |
| `get_daily_monitoring_report()` | Summarizes monitoring records by date. |
| `get_alert_frequency_report()` | Counts alerts by date. |
| `get_alert_status_report()` | Analyzes alert counts by health status. |
| `get_daily_average_report()` | Calculates daily average resource utilization. |

These functions use SQL aggregation and database queries to analyze historical monitoring records.

## Data Visualization

The visualization module is located at:

```text
src/visualization/system_charts.py
```

It generates five charts using Matplotlib:

| Chart | Output |
|---|---|
| CPU Usage | `reports/charts/cpu_usage.png` |
| Memory Usage | `reports/charts/memory_usage.png` |
| Disk Usage | `reports/charts/disk_usage.png` |
| Daily Alert Frequency | `reports/charts/alert_frequency.png` |
| Alert Status Distribution | `reports/charts/alert_status_distribution.png` |

Generated charts are stored locally in the `reports/charts/` directory and are included in the GitHub repository.

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Initial System Monitoring | Completed |
| Phase 2 | Logging and Error Handling | Completed |
| Phase 3 | Advanced System Monitoring and Health Checks | Completed |
| Phase 4 | Automated Monitoring and Alerts | Completed |
| Phase 5 | Database Integration, SQL Reporting, and Visualization | Completed |
| Phase 6 | Documentation and Portfolio Preparation | In Progress |

## Project Goals

Through ITOps360, I aim to gain practical experience with:

- Python scripting and modular programming.
- Operating system resource monitoring.
- IT operations and system health management.
- Automation and scheduled monitoring.
- Application logging and error handling.
- SQLite database management and SQL queries.
- SQL reporting and data analysis.
- Data visualization using Matplotlib.
- Automated testing and troubleshooting.
- Version control using Git and GitHub.
- Building and documenting a practical IT portfolio project.

## Project Status

Phases 1–5 have been implemented and tested.

The project currently includes system resource monitoring, automated health checks, logging, alert management, SQLite database integration, SQL reporting, and Matplotlib visualizations.

The complete automated test suite currently contains 32 passing tests.

Phase 6 is focused on improving project documentation and preparing ITOps360 for professional portfolio presentation.
