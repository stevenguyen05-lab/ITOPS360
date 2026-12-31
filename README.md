# ITOps360 – IT Operations Monitoring System
[![ITOps360 Automated Tests](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml/badge.svg?branch=main)](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml)

ITOps360 is a Python-based IT Operations Monitoring System that monitors system resources, automates health checks and alerts, stores historical monitoring data in SQLite, and provides SQL reporting, data visualization, and an interactive Streamlit dashboard.

This hands-on portfolio project demonstrates practical skills in Python programming, IT operations, system monitoring, automation, database management, SQL analytics, dashboard development, automated testing, and continuous integration.

## Project Overview

ITOps360 provides a modular approach to monitoring essential system resources, including CPU, memory, disk, and network activity.

The system evaluates resource utilization, assigns health statuses, records operational events, and periodically collects monitoring metrics. Historical system metrics and alert records are stored in an SQLite database for reporting and analysis.

SQL-based reporting functions and Matplotlib visualizations provide insights into historical system performance and alert activity.

An interactive multipage Streamlit dashboard allows users to explore system health, resource utilization, historical performance trends, alert history, and SQL-based reports through a centralized interface.

The project also includes automated unit tests and a GitHub Actions continuous integration workflow to support code reliability and maintainability.

## Interactive Streamlit Dashboard

ITOps360 includes an interactive multipage dashboard built with Streamlit and Pandas. The dashboard provides a centralized interface for exploring system health, historical resource utilization, alert activity, and SQL-based monitoring reports.

The dashboard retrieves monitoring data from the existing SQLite database without modifying stored monitoring records.

### System Overview

- Display the latest overall system health status.
- Monitor CPU, memory, and disk utilization.
- Display historical average and maximum resource utilization.
- Visualize resource utilization trends.
- Summarize daily monitoring activity.
- Display alert status distribution and alert frequency.

### Performance Monitoring

- Display key performance indicators for CPU, memory, and disk utilization.
- Analyze average and maximum resource usage.
- Visualize historical resource utilization trends.
- Analyze daily average system performance.
- Display recent monitoring records.

### Alerts & Events

- Display historical alert records.
- Filter recent alerts by health status.
- Summarize alert counts and status distribution.
- Visualize daily alert frequency.
- Display related system metrics associated with alert records using SQL joins.

### SQL Reports & Analytics

The dashboard integrates five SQL-based reports:

- System Performance Report
- Daily Monitoring Report
- Daily Average Resource Utilization Report
- Alert Frequency Report
- Alert Status Distribution Report

These reports are presented through interactive charts, summary metrics, and data tables.

### Dashboard Features

- Custom multipage navigation.
- Shared Dark and Light appearance modes.
- Persistent theme selection when navigating between pages.
- Cached database queries to reduce repeated data retrieval.
- Manual data refresh functionality.
- Interactive charts and data tables.
- Read-only access to historical monitoring data.
- Empty-state handling when monitoring records are unavailable.

The dashboard operates independently from the monitoring scheduler. The scheduler collects and stores monitoring data, while the dashboard provides visualization and analysis of the stored records.

### Dashboard Preview

The following screenshots demonstrate the interactive ITOps360 dashboard, including system health monitoring, historical performance analysis, alert management, and SQL-based reporting.

![ITOps360 Dashboard Overview](docs/screenshots/dashboard_overview.png)

*ITOps360 dashboard featuring custom multipage navigation, Dark and Light appearance modes, system health indicators, resource utilization metrics, and historical performance summaries.*

The screenshots use a small dataset collected and created during local development and testing. The alert records include test alerts used to verify alert handling and database relationships.

### Detailed Dashboard Screenshots

<details>
<summary><strong>System Overview (3 screenshots)</strong></summary>

#### Overall System Health and Performance

![Overall System Health and Performance](docs/screenshots/system_overview_01.png)

#### Performance History and Daily Monitoring Summary

![Performance History and Daily Monitoring Summary](docs/screenshots/system_overview_02.png)

#### Alert Summary and Alert Frequency

![Alert Summary and Alert Frequency](docs/screenshots/system_overview_03.png)

</details>

<details>
<summary><strong>Performance Monitoring (2 screenshots)</strong></summary>

#### Performance KPIs, Maximum Resource Usage, and Historical Trends

![Performance Monitoring KPIs and Trends](docs/screenshots/performance_monitoring_01.png)

#### Daily Performance Analysis and Recent Monitoring Records

![Daily Performance Analysis and Recent Records](docs/screenshots/performance_monitoring_02.png)

</details>

<details>
<summary><strong>Alerts &amp; Events (2 screenshots)</strong></summary>

#### Alert Overview, Status Filtering, and Alert History

![Alert Overview and History](docs/screenshots/alerts_events_01.png)

#### Alert Frequency Analysis and Related System Metrics

![Alert Frequency and Related System Metrics](docs/screenshots/alerts_events_02.png)

</details>

<details>
<summary><strong>SQL Reports &amp; Analytics (5 screenshots)</strong></summary>

#### System Performance Report

![System Performance Report](docs/screenshots/sql_reports_01.png)

#### Daily Monitoring Report

![Daily Monitoring Report](docs/screenshots/sql_reports_02.png)

#### Daily Average Resource Utilization Report

![Daily Average Resource Utilization Report](docs/screenshots/sql_reports_03.png)

#### Alert Frequency Report

![Alert Frequency Report](docs/screenshots/sql_reports_04.png)

#### Alert Status Distribution Report

![Alert Status Distribution Report](docs/screenshots/sql_reports_05.png)

</details>

All dashboard screenshots are available in the [`docs/screenshots/`](docs/screenshots/) directory.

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

### 12. Interactive Streamlit Dashboard

- Provide a centralized interface for system monitoring and historical data analysis.
- Support four dedicated monitoring and reporting pages.
- Display system health indicators and resource utilization metrics.
- Visualize historical performance trends and alert activity.
- Integrate SQL-based reports with interactive charts and data tables.
- Support custom multipage navigation and shared Dark and Light appearance modes.
- Cache database queries and support manual data refresh.
- Retrieve stored monitoring data without modifying monitoring records.

The dashboard is implemented in the `dashboard/` directory using Streamlit and Pandas.

### 13. Automated Testing and Continuous Integration

- Implement automated unit tests using Python's unittest framework.
- Use mock dependencies to isolate application components during testing.
- Test alert management, database operations, SQL reporting, scheduling, and visualization.
- Automatically run tests through GitHub Actions.
- Trigger automated testing on pushes and pull requests targeting the main branch.
- Support manual workflow execution.
- Manage project dependencies through `requirements.txt`.

The GitHub Actions workflow is implemented in `.github/workflows/python-tests.yml`.

## Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Core programming language. |
| **psutil** | System resource and process monitoring. |
| **SQLite** | Local database for monitoring metrics and alerts. |
| **SQL** | Database queries, reporting, and data analysis. |
| **sqlite3** | Python interface for SQLite. |
| **Matplotlib** | Static data visualization and chart generation. |
| **Pandas** | Data processing, transformation, and analysis. |
| **Streamlit** | Interactive multipage monitoring dashboard. |
| **logging** | Application logging and error tracking. |
| **unittest** | Automated unit testing. |
| **unittest.mock** | Mocking dependencies during testing. |
| **Git** | Source code version control. |
| **GitHub** | Repository hosting and project management. |
| **GitHub Actions** | Continuous integration and automated testing. |
| **GitHub CLI** | Command-line repository and workflow management. |
| **pip** | Python package installation and dependency management. |
| **VS Code** | Development environment. |
| **DB Browser for SQLite** | Database inspection and SQL query execution. |
| **macOS** | Primary development environment. |
| **Ubuntu** | GitHub Actions continuous integration environment. |

## System Architecture

ITOps360 follows a modular architecture that separates system monitoring, automation, database management, reporting, visualization, and dashboard presentation.

```mermaid
flowchart TD
    A["Operating System"] --> B["System Monitoring Modules"]
    B --> C["System Health Assessment"]
    D["Monitoring Scheduler"] --> B
    C --> E["Alert Manager"]
    C --> F["SQLite Database"]
    E --> F
    E --> G["Application Logging"]
    F --> H["SQL Reporting Layer"]
    F --> I["Matplotlib Visualization"]
    F --> J["Streamlit Dashboard"]
    H --> I
    H --> J
    I --> K["Static PNG Charts"]
    J --> L["System Overview"]
    J --> M["Performance Monitoring"]
    J --> N["Alerts & Events"]
    J --> O["SQL Reports & Analytics"]
```

### Architecture Components

| Component | Responsibility |
|---|---|
| System Monitoring | Collect CPU, memory, disk, and network statistics using psutil. |
| Health Assessment | Evaluate resource utilization and determine overall system health. |
| Monitoring Scheduler | Execute periodic monitoring cycles and coordinate data collection. |
| Alert Manager | Detect health status changes and generate alerts. |
| Logging System | Record monitoring events, alerts, and application errors. |
| SQLite Database | Store historical system metrics and alert records. |
| SQL Reporting | Aggregate and analyze historical monitoring data. |
| Matplotlib Visualization | Generate static performance and alert charts. |
| Streamlit Dashboard | Present monitoring data through interactive charts, metrics, and tables. |
| GitHub Actions | Automatically execute the unit test suite in a continuous integration environment. |

The monitoring scheduler and Streamlit dashboard operate independently. The scheduler collects and stores monitoring records, while the dashboard retrieves existing data for visualization and analysis.

GitHub Actions supports the development workflow by running automated tests independently of the monitoring application.

## Project Structure

```text
ITOPS360/
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── dashboard/
│   ├── app.py
│   └── pages/
│       ├── alerts.py
│       ├── performance.py
│       └── reports.py
│
├── docs/
│   └── screenshots/
│       ├── alerts_events_01.png
│       ├── alerts_events_02.png
│       ├── dashboard_overview.png
│       ├── performance_monitoring_01.png
│       ├── performance_monitoring_02.png
│       ├── sql_reports_01.png
│       ├── sql_reports_02.png
│       ├── sql_reports_03.png
│       ├── sql_reports_04.png
│       ├── sql_reports_05.png
│       ├── system_overview_01.png
│       ├── system_overview_02.png
│       └── system_overview_03.png
│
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
│   ├── test_alert_manager.py
│   ├── test_cpu_monitor.py
│   ├── test_database_manager.py
│   ├── test_disk_monitor.py
│   ├── test_error_handling.py
│   ├── test_health_check.py
│   ├── test_logger.py
│   ├── test_memory_monitor.py
│   ├── test_network_monitor.py
│   ├── test_reporting.py
│   ├── test_scheduler.py
│   └── test_visualization.py
│
├── reports/
│   └── charts/
│       ├── alert_frequency.png
│       ├── alert_status_distribution.png
│       ├── cpu_usage.png
│       ├── disk_usage.png
│       └── memory_usage.png
│
├── data/                  # Local SQLite database
├── logs/                  # Local application logs
├── .gitignore
├── requirements.txt
└── README.md
```

The `data/` and `logs/` directories contain local runtime data and are excluded from Git tracking. The Python virtual environment, database backups, and temporary development files are also excluded from the repository.

## Installation and Setup

### Prerequisites

- Python 3.14 (developed and tested with Python 3.14.7).
- Git.
- A terminal or command-line environment.
- A web browser for accessing the Streamlit dashboard.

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
python -m pip install -r requirements.txt
```

The project uses the following pinned third-party dependencies:

| Dependency | Version |
|---|---|
| psutil | 7.2.2 |
| Matplotlib | 3.11.2 |
| Pandas | 3.1.2 |
| Streamlit | 1.69.0 |

Python standard library modules, including sqlite3, logging, and unittest, do not require separate installation.

### 5. Run System Monitoring

```bash
python -m src.monitoring.system_monitor
```

This command runs the system monitoring module to retrieve system information and resource statistics.

### 6. Run Automated Monitoring

```bash
python -m src.automation.scheduler
```

The scheduler runs system health checks every 60 seconds by default.

During each monitoring cycle, the scheduler collects system metrics, evaluates overall system health, stores monitoring records in SQLite, and generates alerts when health status changes.

The SQLite database is initialized automatically when the scheduler starts.

Press `Ctrl+C` to stop monitoring gracefully.

### 7. Launch the Interactive Dashboard

Ensure the monitoring scheduler has initialized the database and collected monitoring records before launching the dashboard.

Open a separate terminal, navigate to the project directory, and activate the existing virtual environment if the scheduler is still running.

```bash
streamlit run dashboard/app.py
```

Open the following URL in a web browser:

[http://localhost:8501](http://localhost:8501)

The dashboard provides four dedicated pages:

| Page | Purpose |
|---|---|
| System Overview | System health and resource monitoring summary. |
| Performance Monitoring | Historical resource utilization and performance analysis. |
| Alerts & Events | Alert history, status filtering, and related system metrics. |
| SQL Reports & Analytics | SQL-based monitoring reports and interactive visualizations. |

Users can switch between Dark and Light appearance modes and manually refresh dashboard data.

The monitoring scheduler and Streamlit dashboard operate independently. The scheduler can continue collecting monitoring data while the dashboard displays stored records.

Press `Ctrl+C` in the dashboard terminal to stop the Streamlit server.

### 8. Run Automated Tests

Run the complete automated test suite:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 32 automated tests covering alert management, database operations, SQL reporting, scheduling, and visualization.

The automated test suite has been successfully executed locally on macOS and through GitHub Actions on Ubuntu.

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

## Automated Testing and Continuous Integration

ITOps360 includes an automated unit testing suite built with Python's `unittest` framework to support application reliability, data integrity, and maintainability.

### Automated Testing

The automated testing suite validates core application components, including alert management, database operations, SQL reporting, automated monitoring, and data visualization.

The project uses `unittest.mock` to isolate dependencies and test application behavior under controlled conditions.

Key testing objectives include:

- Validate alert generation and system health status transitions.
- Verify SQLite database initialization and monitoring data storage.
- Validate database relationships and foreign key constraints.
- Verify SQL reporting calculations and aggregated results.
- Test automated monitoring scheduler behavior.
- Validate data visualization and chart generation.
- Reduce the risk of regressions when modifying existing functionality.

The project currently includes 32 automated unit tests that have successfully passed in both the local development environment and the GitHub Actions continuous integration environment.

The Streamlit dashboard has also been manually tested to verify page navigation, appearance modes, data presentation, and reporting functionality.

### Test Suite Breakdown

| Test Suite | Number of Tests | Testing Focus |
|---|---:|---|
| Alert Manager | 4 | Alert generation and health status transitions |
| Database Manager | 9 | Database initialization, data storage, and foreign key relationships |
| SQL Reporting | 10 | SQL queries, calculations, and aggregated reporting results |
| Monitoring Scheduler | 3 | Automated monitoring and scheduler behavior |
| Data Visualization | 6 | Chart generation and visualization functionality |
| **Total** | **32** | **Core application functionality** |

All 32 automated unit tests have successfully passed in both the local development environment and the GitHub Actions CI environment.

### Continuous Integration with GitHub Actions

ITOps360 uses GitHub Actions to automatically execute its unit testing suite and validate application functionality when changes are introduced to the repository.

The continuous integration workflow is defined in [`.github/workflows/python-tests.yml`](.github/workflows/python-tests.yml).

#### CI Environment

| Component | Configuration |
|---|---|
| CI Platform | GitHub Actions |
| Operating System | Ubuntu |
| Python Version | Python 3.14 |
| Dependency Management | requirements.txt |
| Testing Framework | Python unittest |
| Target Branch | main |
| Automated Unit Tests | 32 |

#### Workflow Triggers

The automated testing workflow supports the following triggers:

- Push events to the `main` branch.
- Pull requests targeting the `main` branch.
- Manual workflow execution through `workflow_dispatch`.

#### CI Workflow Process

1. Check out the project repository.
2. Configure the Python environment.
3. Install project dependencies from `requirements.txt`.
4. Execute the automated unit testing suite.
5. Report the workflow execution and test results.

The automated testing suite is executed using:

```bash
python -m unittest discover -s tests -v
```

The GitHub Actions status badge at the top of this README reflects the workflow status for the `main` branch.

Continuous integration helps identify regressions, validate core application functionality, and support consistent testing across development environments.

[View GitHub Actions Workflow and Test History](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml)

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Initial System Monitoring | Completed |
| Phase 2 | Logging and Error Handling | Completed |
| Phase 3 | Advanced System Monitoring and Health Checks | Completed |
| Phase 4 | Automated Monitoring and Alerts | Completed |
| Phase 5 | Database Integration, SQL Reporting, and Visualization | Completed |
| Phase 6 | Interactive Dashboard, Continuous Integration, Documentation, and Portfolio Preparation | Completed |

### Phase 6 Milestones

- [x] Develop an interactive multipage Streamlit dashboard.
- [x] Implement System Overview and Performance Monitoring pages.
- [x] Implement Alerts & Events and SQL Reports & Analytics pages.
- [x] Implement custom navigation and shared Dark and Light appearance modes.
- [x] Integrate SQLite monitoring data and SQL reporting functions.
- [x] Configure automated testing with GitHub Actions.
- [x] Create a centralized dependency management file.
- [x] Capture and document dashboard screenshots.
- [x] Add GitHub Actions status badge and CI documentation.
- [x] Complete final project documentation review.

## Project Goals

Through ITOps360, I aim to gain practical experience with:

- Python scripting and modular programming.
- Operating system resource monitoring.
- IT operations and system health management.
- Automation and scheduled monitoring.
- Application logging and error handling.
- SQLite database management and SQL queries.
- Database relationships and data integrity.
- SQL reporting and data analysis.
- Data manipulation and analysis using Pandas.
- Data visualization using Matplotlib.
- Interactive dashboard development using Streamlit.
- Multipage application design and navigation.
- User interface customization and appearance management.
- Automated testing and troubleshooting.
- Test isolation using mock dependencies.
- Dependency and virtual environment management.
- Continuous integration using GitHub Actions.
- Version control using Git and GitHub.
- Technical documentation and system architecture design.
- Building and documenting a practical IT portfolio project.

## Project Status

All six development phases of ITOps360 have been successfully completed.

ITOps360 currently includes the following implemented capabilities:

- Modular system resource monitoring.
- Automated system health assessment.
- Application logging and error handling.
- Scheduled monitoring and alert management.
- SQLite database integration and foreign key relationships.
- SQL-based reporting and historical data analysis.
- Matplotlib data visualization.
- Interactive multipage Streamlit dashboard.
- Custom dashboard navigation and shared Dark and Light appearance modes.
- Automated unit testing and dependency management.
- Continuous integration using GitHub Actions.

The automated testing suite contains 32 unit tests that have successfully passed in both the local development environment and the GitHub Actions CI environment.

All four Streamlit dashboard pages have been manually tested to verify navigation, appearance modes, monitoring data presentation, alert history, and SQL reporting functionality.

The project includes technical documentation, system architecture diagrams, installation instructions, dashboard screenshots, and continuous integration documentation.

ITOps360 is a completed hands-on learning and portfolio project demonstrating the integration of IT operations, Python automation, database management, SQL analytics, interactive dashboards, and software engineering practices.
