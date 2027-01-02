
# ITOps360 – IT Operations Monitoring System

[![ITOps360 Automated Tests](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml/badge.svg?branch=main)](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml)
[![Streamlit Live Demo](https://img.shields.io/badge/Streamlit-Live%20Demo-FF4B4B?logo=streamlit&logoColor=white)](https://itops360.streamlit.app/)

A Python-based IT Operations Monitoring and Analytics System integrating system resource monitoring, automation, relational databases, SQL analytics, interactive dashboards, automated testing, and cloud deployment.

## Live Demo

**[Launch ITOps360 Live Demo](https://itops360.streamlit.app/)**

Explore the interactive dashboard directly in your browser without installing Python or running a local monitoring scheduler.

| Demo Highlight | Details |
|---|---|
| Monitoring Records | 720 synthetic records |
| Alert Records | 241 synthetic records |
| Monitoring Period | 30 days |
| Sampling Frequency | 24 records per day |
| Dashboard Pages | 4 interactive pages |
| Operating Modes | Local and Demo |
| Appearance Modes | Native Light and Dark themes |
| Automated Tests | 48 unit tests |
| Hosting Platform | Streamlit Community Cloud |

The public application runs exclusively in Demo Mode using an isolated synthetic dataset. It does not collect visitors' system resource information or access the local monitoring database.

> **Hosting Note:** Streamlit Community Cloud may place the application into a sleep state after inactivity. If prompted, wake the application and allow it to initialize.

## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Interactive Streamlit Dashboard](#interactive-streamlit-dashboard)
- [System Architecture](#system-architecture)
- [Technologies Used](#technologies-used)
- [Application Operating Modes](#application-operating-modes)
- [Quick Start](#quick-start)
- [Database and SQL Analytics](#database-and-sql-analytics)
- [System Monitoring Visualizations](#system-monitoring-visualizations)
- [Automated Testing and CI](#automated-testing-and-ci)
- [Cloud Deployment](#cloud-deployment)
- [Project Structure](#project-structure)
- [Technical Documentation](#technical-documentation)
- [Development Roadmap and Status](#development-roadmap-and-status)

## Project Overview

ITOps360 provides a modular approach to collecting, storing, analyzing, and visualizing system monitoring data.

The project addresses the need to transform raw system resource measurements into structured information that supports system health assessment, historical performance analysis, and operational reporting.

The application integrates four primary functional areas:

- **IT Operations:** System resource monitoring, health assessment, logging, and automated alerts.
- **Data Management:** SQLite database operations, relational data modeling, foreign key relationships, and isolated datasets.
- **Business Analytics:** SQL aggregation, historical trend analysis, performance reporting, and data visualization.
- **Software Engineering:** Modular Python development, automated testing, configuration management, continuous integration, and cloud deployment.

Two isolated operating modes allow the application to support actual local monitoring and a publicly accessible synthetic demonstration while reusing shared database schemas, reporting functions, and dashboard components.

ITOps360 is an educational portfolio project demonstrating practical technical implementation rather than a production-grade enterprise monitoring platform.

## Key Features

### System Monitoring and Health Assessment

- Collect operating system, hostname, and platform information.
- Monitor overall and per-core CPU utilization and CPU frequency.
- Retrieve total and available memory and calculate memory utilization.
- Retrieve total, used, and available disk space and monitor disk utilization.
- Collect cumulative network bytes and packets sent and received using psutil.
- Evaluate CPU, memory, and disk utilization to determine overall system health.

Network monitoring collects cumulative I/O statistics rather than real-time network throughput. Network statistics are not included in the overall health classification.

| Health Status | Resource Utilization |
|---|---|
| Healthy | Below 80% |
| Warning | At least 80% but below 90% |
| Critical | 90% or higher |

### Automated Monitoring, Alerts, and Logging

- Execute periodic monitoring cycles using configurable monitoring intervals.
- Detect changes in overall system health.
- Generate alerts for Warning, Critical, and Healthy recovery transitions.
- Store monitoring metrics and alert history in SQLite.
- Support INFO, WARNING, ERROR, and CRITICAL logging.
- Record application events and errors in `logs/itops360.log`.
- Handle keyboard interruption and stop the monitoring scheduler gracefully.

### Database Management and SQL Analytics

- Maintain separate SQLite databases for Local and Demo modes.
- Initialize database schemas and enforce foreign key constraints.
- Associate alert records with their corresponding monitoring metrics.
- Use parameterized SQL queries for database operations.
- Generate five SQL-based historical performance and alert reports.
- Support database transactions, duplicate prevention, and rollback during demo initialization.

### Interactive Dashboard and Visualization

- Provide four dedicated Streamlit monitoring and analytics pages.
- Support custom multipage navigation and interactive charts.
- Display system health indicators, performance metrics, and analytical tables.
- Support native Light and Dark themes with centralized configuration.
- Cache database queries and provide manual dashboard refresh.
- Handle empty monitoring datasets.
- Retrieve historical monitoring records without modifying those records.
- Generate five static Matplotlib charts.

### Configuration, Testing, and Deployment

- Select the operating mode through the `ITOPS360_MODE` environment variable.
- Validate application configuration and reject unsupported operating modes.
- Prevent the monitoring scheduler from starting in Demo Mode.
- Generate reproducible synthetic monitoring data using a fixed random seed.
- Protect the local monitoring database during demo initialization.
- Maintain 48 automated unit tests and a GitHub Actions CI workflow.
- Host the public demonstration on Streamlit Community Cloud.
- Support GitHub-connected application updates.

## Interactive Streamlit Dashboard

The Streamlit dashboard provides a centralized interface for exploring system health, historical resource utilization, alert activity, and SQL-based monitoring reports.

The dashboard and monitoring scheduler operate independently. Starting the dashboard does not automatically start the monitoring scheduler.

| Dashboard Page | Analytical Capabilities |
|---|---|
| System Overview | Latest health status, resource metrics, historical averages and maximums, performance trends, daily monitoring activity, and alert summaries |
| Performance Monitoring | CPU, memory, and disk KPIs, historical trends, daily averages, and recent monitoring records |
| Alerts & Events | Alert history, status filtering, alert frequency, and related monitoring metrics retrieved through SQL joins |
| SQL Reports & Analytics | Five SQL-based reports presented through summary metrics, interactive charts, and analytical tables |

The detailed alert history and related system metrics views display up to 100 recent alert records. Status filtering applies to the retrieved alert history, while aggregate SQL reports analyze the complete alert dataset in the active database.

### Dashboard Preview

![ITOps360 Public Demo Dashboard](docs/screenshots/demo_dashboard_overview.png)

*Public demonstration dashboard featuring synthetic monitoring data, multipage navigation, system health indicators, and historical performance analytics.*

**[Explore the Interactive Dashboard](https://itops360.streamlit.app/)**

### Synthetic Demo Dataset

The demonstration dataset contains 720 hourly monitoring records across 30 days and 241 alerts generated from simulated system health transitions.

| Alert Status | Total Alerts | Percentage |
|---|---:|---:|
| Healthy Recovery | 114 | 47.30% |
| Warning | 94 | 39.00% |
| Critical | 33 | 13.69% |
| **Total** | **241** | **Approximately 100%** |

Individual percentages are rounded independently.

| Resource | Average Usage | Maximum Usage |
|---|---:|---:|
| CPU | 48.73% | 99.78% |
| Memory | 58.76% | 99.59% |
| Disk | 51.84% | 99.21% |

These values describe the reproducible synthetic dataset, not production infrastructure, personal computer activity, or real operational incidents.

Displayed dates may change when the demo database is regenerated.

### Detailed Dashboard Screenshots

<details>
<summary><strong>System Overview — 3 screenshots</strong></summary>

#### Overall System Health and Performance History

![Demo System Overview and Performance History](docs/screenshots/demo_system_overview_01.png)

#### Daily Monitoring Summary and Alert Status Breakdown

![Demo Daily Monitoring Summary and Alert Breakdown](docs/screenshots/demo_system_overview_02.png)

#### Historical Alert Frequency

![Demo System Overview Alert Frequency](docs/screenshots/demo_system_overview_03.png)

</details>

<details>
<summary><strong>Performance Monitoring — 2 screenshots</strong></summary>

#### Performance KPIs, Maximum Resource Usage, and Trends

![Demo Performance Monitoring KPIs and Trends](docs/screenshots/demo_performance_monitoring_01.png)

#### Daily Performance Analysis and Recent Records

![Demo Daily Performance Analysis and Recent Records](docs/screenshots/demo_performance_monitoring_02.png)

</details>

<details>
<summary><strong>Alerts &amp; Events — 2 screenshots</strong></summary>

#### Alert Overview, Status Filtering, and Alert History

![Demo Alert Overview and Alert History](docs/screenshots/demo_alerts_events_01.png)

#### Alert Frequency and Related System Metrics

![Demo Alert Frequency and Related System Metrics](docs/screenshots/demo_alerts_events_02.png)

</details>

<details>
<summary><strong>SQL Reports &amp; Analytics — 5 screenshots</strong></summary>

#### System Performance Report

![Demo SQL System Performance Report](docs/screenshots/demo_sql_reports_01.png)

#### Daily Monitoring Report

![Demo SQL Daily Monitoring Report](docs/screenshots/demo_sql_reports_02.png)

#### Daily Average Resource Utilization Report

![Demo SQL Daily Average Resource Utilization Report](docs/screenshots/demo_sql_reports_03.png)

#### Alert Frequency Report

![Demo SQL Alert Frequency Report](docs/screenshots/demo_sql_reports_04.png)

#### Alert Status Distribution Report

![Demo SQL Alert Status Distribution Report](docs/screenshots/demo_sql_reports_05.png)

</details>

### Native Light and Dark Themes

ITOps360 uses native Streamlit appearance settings, centralized theme configuration in `.streamlit/config.toml`, and shared styling and color utilities in `dashboard/theme.py`.

Users can change the appearance through:

**⋮ → Settings → Theme**

Theme selection is maintained when navigating between dashboard pages within the same application session. Changing the theme does not change the operating mode, monitoring dataset, alert history, or SQL reporting results.

<details>
<summary><strong>Native Theme Showcase — 2 screenshots</strong></summary>

#### Dark Theme

![ITOps360 Native Dark Theme](docs/screenshots/demo_dark_theme.png)

#### Light Theme

![ITOps360 Native Light Theme](docs/screenshots/demo_light_theme.png)

Both screenshots demonstrate the same Performance Monitoring page and synthetic dataset under different appearance modes.

</details>

All 15 dashboard screenshots are available in [`docs/screenshots/`](docs/screenshots/).

The screenshots document the public demonstration at the time of capture and complement, rather than replace, automated testing and manual application verification.

For detailed theme configuration, color palettes, shared styling, and verification results, see [Native Theme Architecture](docs/native-theme-architecture.md).

## System Architecture

ITOps360 follows a modular, configuration-driven architecture that separates monitoring, automation, database management, analytics, presentation, and deployment.

```mermaid
flowchart TD
    CONFIG["Application Configuration: ITOPS360_MODE"] --> MODE{"Application Mode"}

    subgraph LOCAL["Local Mode"]
        OS["Operating System"]
        SCHED["Monitoring Scheduler"]
        MON["System Monitoring Modules"]
        HEALTH["Health Assessment"]
        ALERT["Alert Manager"]
        LOG["Application Logging"]
        LDB[("Local SQLite Database")]

        SCHED --> MON
        OS --> MON
        MON --> HEALTH
        HEALTH --> ALERT
        HEALTH --> LDB
        ALERT --> LDB
        ALERT --> LOG
        SCHED --> LOG
    end

    subgraph DEMO["Demo Mode"]
        INIT["Demo Database Initialization"]
        GEN["Synthetic Data Generator"]
        DDB[("Demo SQLite Database")]

        INIT --> GEN
        GEN --> DDB
    end

    MODE -->|Local| SCHED
    MODE -->|Demo| INIT
    MODE --> DB["Database Selection Layer"]
    LDB --> DB
    DDB --> DB

    subgraph ANALYTICS["Analytics and Presentation"]
        SQL["SQL Reporting"]
        MPL["Matplotlib Visualization"]
        PNG["Static PNG Charts"]
        DASH["Streamlit Dashboard"]
        THEME["Native Theme Configuration"]

        MPL --> PNG
        SQL --> DASH
        SQL --> MPL
        THEME --> DASH
        DASH --> P1["System Overview"]
        DASH --> P2["Performance Monitoring"]
        DASH --> P3["Alerts & Events"]
        DASH --> P4["SQL Reports & Analytics"]
    end

    DB --> SQL
    DB --> MPL
    DB --> DASH

    DASH --> HOST["Local Browser"]
    DASH --> CLOUD["Streamlit Community Cloud: Demo Only"]

    GIT["GitHub Repository"] --> CI["GitHub Actions"]
    CI --> TESTS["48 Automated Tests"]
    GIT -.->|Application Updates| CLOUD
```

### Architecture Components

| Component | Responsibility |
|---|---|
| Application Configuration | Validate the operating mode and select the active database |
| Monitoring Modules | Collect system information and resource utilization statistics |
| Health Assessment | Classify CPU, memory, and disk health |
| Scheduler | Coordinate periodic monitoring cycles in Local Mode |
| Alert Manager | Detect health transitions and generate alerts |
| Logging | Record monitoring events, alerts, and application errors |
| Demo Data Module | Generate synthetic records and safely initialize the demo database |
| Database Layer | Manage SQLite connections, schemas, relationships, and data retrieval |
| SQL Reporting | Aggregate historical monitoring metrics and alert records |
| Visualization | Generate static performance and alert charts |
| Dashboard | Present interactive monitoring and analytics pages |
| Native Theme Configuration | Provide centralized appearance settings and theme-aware styling |
| Cloud Deployment | Host the public dashboard independently of the local environment |
| Continuous Integration | Automatically execute the unit test suite |

The architecture reuses the same database schema, reporting functions, and dashboard components across both operating modes while maintaining separate data files.

GitHub Actions testing and Streamlit Community Cloud deployment are separate processes. The CI workflow does not implement a deployment approval gate.

## Technologies Used

| Category | Technologies and Tools |
|---|---|
| Programming | Python |
| System Monitoring | psutil |
| Database Management | SQLite, sqlite3, SQLite transactions |
| Data Analytics | SQL, Pandas |
| Data Visualization | Matplotlib |
| Interactive Dashboard | Streamlit |
| Application Configuration | TOML, environment variables, Streamlit Secrets |
| Synthetic Data | Python random module |
| Logging | Python logging module |
| Automated Testing | unittest, unittest.mock |
| Version Control | Git, GitHub, GitHub CLI |
| Continuous Integration | GitHub Actions |
| Cloud Hosting | Streamlit Community Cloud |
| Dependency Management | pip, requirements.txt |
| Development Tools | VS Code, DB Browser for SQLite |
| Development Environment | macOS |
| CI Environment | Ubuntu |

### Application Dependencies

| Package | Version |
|---|---|
| psutil | 7.2.2 |
| matplotlib | 3.11.2 |
| pandas | 3.1.2 |
| streamlit | 1.69.0 |

The project was developed using Python 3.14.7 locally and verified through a Python 3.14 GitHub Actions environment.

Direct application dependencies are pinned in `requirements.txt`.

## Application Operating Modes

| Capability | Local Mode | Demo Mode |
|---|---|---|
| Data Source | Actual local system metrics | Synthetic monitoring records |
| Database | `data/itops360.db` | `data/itops360_demo.db` |
| Monitoring Scheduler | Enabled | Disabled |
| Data Initialization | Local monitoring workflow | Automatic synthetic initialization when required |
| SQL Reporting | Supported | Supported |
| Dashboard Pages | 4 | 4 |
| Native Themes | Light and Dark | Light and Dark |
| Public Cloud Deployment | Not used | Supported |

Local Mode is the default operating mode.

The `ITOPS360_MODE` environment variable controls mode selection. Application configuration is implemented in `src/config.py`.

Demo initialization uses database transactions, duplicate prevention, and local database protection. The two databases remain separate and their records are not combined.

The public deployment is configured to use Demo Mode through Streamlit Secrets.

See [Application Operating Modes](docs/application-operating-modes.md) for configuration functions, database isolation, and implementation details.

## Quick Start

### Prerequisites

- Python 3.14
- Git
- Terminal
- Web browser

VS Code and DB Browser for SQLite are optional development and database inspection tools.

The following commands use a macOS or compatible Unix-style shell. Windows-specific setup has not been independently verified.

### 1. Clone the Repository

```bash
git clone https://github.com/stevenguyen05-lab/ITOPS360.git
cd ITOPS360
```

### 2. Create a Virtual Environment

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

Ensure that the Python interpreter used to create the virtual environment is compatible with the project dependencies.

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
python -m pip check
```

### 4. Run the Local Monitoring System

Run a system monitoring check:

```bash
ITOPS360_MODE=local python -m src.monitoring.system_monitor
```

Start the automated monitoring scheduler:

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

The scheduler uses a default monitoring interval of 60 seconds. Press `Ctrl+C` to stop monitoring gracefully.

In a separate terminal, activate the same virtual environment and launch the dashboard:

```bash
source .venv/bin/activate
ITOPS360_MODE=local streamlit run dashboard/app.py
```

For a fresh Local Mode installation, initialize the monitoring database through the monitoring scheduler before exploring historical dashboard reports.

### 5. Run the Synthetic Demo Locally

Alternatively, launch the dashboard using Demo Mode:

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

The application automatically initializes the isolated demo database when required. An active monitoring scheduler is not needed.

Open the dashboard at:

**[http://localhost:8501](http://localhost:8501)**

Stop the running dashboard before switching operating modes.

### 6. Run Automated Tests

```bash
ITOPS360_MODE=local python -m unittest discover -s tests -v
```

Expected test suite size: **48 automated tests**.

For complete setup instructions, configuration guidance, and troubleshooting, see [Installation and Setup](docs/installation-and-setup.md).

## Database and SQL Analytics

ITOps360 uses SQLite to store historical monitoring metrics and alert records.

Both operating modes share the same relational database schema while using separate database files.

Historical monitoring records store timestamps, overall CPU utilization, memory utilization, disk utilization, and overall system health status. Per-core CPU utilization, CPU frequency, and cumulative network statistics are monitoring capabilities but are not persisted in the current database schema.

### Database Schema

| Table | Column | Description |
|---|---|---|
| system_metrics | id | Primary key |
| system_metrics | timestamp | Monitoring record timestamp |
| system_metrics | cpu_usage | CPU utilization percentage |
| system_metrics | memory_usage | Memory utilization percentage |
| system_metrics | disk_usage | Disk utilization percentage |
| system_metrics | overall_status | Overall system health status |
| alerts | id | Primary key |
| alerts | timestamp | Alert timestamp |
| alerts | previous_status | Previous system health status |
| alerts | current_status | New system health status |
| alerts | message | Alert description |
| alerts | metric_id | Foreign key referencing system_metrics.id |

```mermaid
erDiagram
    SYSTEM_METRICS o|--o{ ALERTS : associates
    SYSTEM_METRICS {
        integer id PK
        text timestamp
        real cpu_usage
        real memory_usage
        real disk_usage
        text overall_status
    }
    ALERTS {
        integer id PK
        text timestamp
        text previous_status
        text current_status
        text message
        integer metric_id FK
    }
```

The `metric_id` relationship connects an alert to the monitoring record associated with its health status transition.

SQLite foreign key constraints are enabled. Historical alerts without an associated metric can remain available for reporting through a LEFT JOIN.

Database operations are implemented in `src/database/database_manager.py`, while synthetic data generation and demo initialization are implemented in `src/database/demo_data.py`.

### SQL Reporting Functions

The reporting module, `src/database/reporting.py`, provides five analytical functions.

| Function | Analytical Purpose |
|---|---|
| `get_system_performance_report()` | Calculate record counts, average utilization, and maximum utilization |
| `get_daily_monitoring_report()` | Summarize monitoring records by date |
| `get_daily_average_report()` | Calculate daily average CPU, memory, and disk utilization |
| `get_alert_frequency_report()` | Aggregate alert counts by date |
| `get_alert_status_report()` | Analyze alert counts and percentages by health status |

The reporting layer demonstrates SQL aggregation, date-based grouping, relational queries, and historical performance analysis.

These reports support both operating modes and are integrated into the interactive Streamlit dashboard.

## System Monitoring Visualizations

The Matplotlib visualization module, `src/visualization/system_charts.py`, generates five static charts from historical monitoring and alert data.

| Chart | Output File |
|---|---|
| CPU Usage | `reports/charts/cpu_usage.png` |
| Memory Usage | `reports/charts/memory_usage.png` |
| Disk Usage | `reports/charts/disk_usage.png` |
| Daily Alert Frequency | `reports/charts/alert_frequency.png` |
| Alert Status Distribution | `reports/charts/alert_status_distribution.png` |

<details>
<summary><strong>View Static Monitoring Charts — 5 images</strong></summary>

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

</details>

These static charts are historical visualization artifacts and are separate from the interactive synthetic demo dashboard screenshots.

## Automated Testing and CI

ITOps360 includes 48 automated unit tests implemented using Python's unittest framework.

### Test Suite Breakdown

| Test Area | Automated Tests |
|---|---:|
| Alert Management | 4 |
| Application Configuration | 5 |
| Database Management | 9 |
| Synthetic Demo Data | 11 |
| SQL Reporting | 10 |
| Monitoring Scheduler | 3 |
| Data Visualization | 6 |
| **Total** | **48** |

The test suite uses controlled inputs, temporary databases, and mocked dependencies to verify application behavior while protecting existing runtime data.

Testing includes configuration validation, database operations, foreign key relationships, duplicate prevention, concurrent demo initialization, transaction rollback, SQL reporting, scheduling, and chart generation.

### GitHub Actions

The [CI workflow](.github/workflows/python-tests.yml) runs the automated test suite using Python 3.14 on Ubuntu.

The workflow supports:

- Push events targeting the main branch.
- Pull requests targeting the main branch.
- Manual workflow execution.

### Verification Results

| Verification Activity | Recorded Result |
|---|---|
| Local Automated Testing | 48/48 PASS |
| GitHub Actions Automated Testing | 48/48 PASS |
| Local Dashboard Verification | 138/138 criteria PASS |
| Cloud Dashboard Verification | 138/138 criteria PASS |

The automated test suite increased from 32 to 48 tests during development, representing a 50% increase in test count.

The local and GitHub Actions automated results represent executions of the same test suite. Dashboard verification criteria are manual acceptance checks and are not additional automated unit tests.

These recorded results demonstrate the verified application behavior at the time of testing. They do not establish measured code coverage, production availability, security certification, or enterprise scalability.

See [Automated Testing and Continuous Integration](docs/automated-testing-and-ci.md) for test isolation, CI configuration, regression results, and verification limitations.

## Cloud Deployment

The public ITOps360 dashboard is hosted on Streamlit Community Cloud.

| Deployment Setting | Configuration |
|---|---|
| Repository | `stevenguyen05-lab/ITOPS360` |
| Branch | main |
| Application Entry Point | `dashboard/app.py` |
| Python Version | 3.14 |
| Operating Mode | Demo |
| Public URL | [itops360.streamlit.app](https://itops360.streamlit.app/) |

The public application automatically initializes its synthetic database when required and operates independently of the local monitoring environment.

GitHub-connected deployment supports application updates when repository changes are pushed.

Cloud storage may be ephemeral, and the free hosting environment may enter a sleep state after inactivity.

Runtime databases, database backups, application logs, virtual environments, and Streamlit secrets files are excluded from the intended repository contents.

See [Cloud Deployment](docs/cloud-deployment.md) for deployment configuration, runtime initialization, privacy considerations, and operational limitations.

## Project Structure

ITOps360 separates application configuration, monitoring, automation, database management, analytics, dashboard presentation, testing, and technical documentation.

<details>
<summary><strong>View Complete Repository Structure</strong></summary>

```text
ITOPS360/
├── .github/
│   └── workflows/
│       └── python-tests.yml
├── .streamlit/
│   └── config.toml
├── dashboard/
│   ├── app.py
│   ├── theme.py
│   └── pages/
│       ├── alerts.py
│       ├── performance.py
│       └── reports.py
├── docs/
│   ├── application-operating-modes.md
│   ├── automated-testing-and-ci.md
│   ├── cloud-deployment.md
│   ├── development-roadmap.md
│   ├── installation-and-setup.md
│   ├── native-theme-architecture.md
│   └── screenshots/
│       ├── demo_alerts_events_01.png
│       ├── demo_alerts_events_02.png
│       ├── demo_dark_theme.png
│       ├── demo_dashboard_overview.png
│       ├── demo_light_theme.png
│       ├── demo_performance_monitoring_01.png
│       ├── demo_performance_monitoring_02.png
│       ├── demo_sql_reports_01.png
│       ├── demo_sql_reports_02.png
│       ├── demo_sql_reports_03.png
│       ├── demo_sql_reports_04.png
│       ├── demo_sql_reports_05.png
│       ├── demo_system_overview_01.png
│       ├── demo_system_overview_02.png
│       └── demo_system_overview_03.png
├── reports/
│   └── charts/
│       ├── alert_frequency.png
│       ├── alert_status_distribution.png
│       ├── cpu_usage.png
│       ├── disk_usage.png
│       └── memory_usage.png
├── src/
│   ├── config.py
│   ├── automation/
│   │   ├── __init__.py
│   │   ├── alert_manager.py
│   │   └── scheduler.py
│   ├── database/
│   │   ├── __init__.py
│   │   ├── database_manager.py
│   │   ├── demo_data.py
│   │   └── reporting.py
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── cpu_monitor.py
│   │   ├── disk_monitor.py
│   │   ├── health_check.py
│   │   ├── logger.py
│   │   ├── memory_monitor.py
│   │   ├── network_monitor.py
│   │   └── system_monitor.py
│   └── visualization/
│       ├── __init__.py
│       └── system_charts.py
├── tests/
│   ├── test_alert_manager.py
│   ├── test_config.py
│   ├── test_cpu_monitor.py
│   ├── test_database_manager.py
│   ├── test_demo_data.py
│   ├── test_disk_monitor.py
│   ├── test_error_handling.py
│   ├── test_health_check.py
│   ├── test_logger.py
│   ├── test_memory_monitor.py
│   ├── test_network_monitor.py
│   ├── test_reporting.py
│   ├── test_scheduler.py
│   └── test_visualization.py
├── .gitignore
├── requirements.txt
└── README.md
```

</details>

### Directory Responsibilities

| Directory | Responsibility |
|---|---|
| `.github/workflows/` | Continuous integration and automated testing |
| `.streamlit/` | Application and native theme configuration |
| `dashboard/` | Dashboard entry point and shared styling |
| `dashboard/pages/` | Dedicated monitoring and analytics pages |
| `docs/` | Detailed technical documentation |
| `docs/screenshots/` | 15 public demonstration screenshots |
| `reports/charts/` | Five static Matplotlib visualizations |
| `src/automation/` | Monitoring scheduling and alert management |
| `src/database/` | Database operations, synthetic data, and SQL reporting |
| `src/monitoring/` | System monitoring, health assessment, and logging |
| `src/visualization/` | Static chart generation |
| `tests/` | Automated testing modules and supporting test files |

### Runtime Files

The following files and directories may be created during local development or application execution and are not part of the intended tracked repository structure.

| Runtime Artifact | Purpose |
|---|---|
| `.venv/` | Isolated Python virtual environment |
| `data/itops360.db` | Actual local monitoring data |
| `data/itops360_demo.db` | Synthetic demonstration data |
| `logs/itops360.log` | Monitoring events, alerts, and errors |
| `.streamlit/secrets.toml` | Optional local runtime configuration and secrets |

The public application does not depend on runtime files stored on the local development machine.

## Technical Documentation

Detailed implementation guidance, architecture explanations, configuration examples, and historical verification results are organized into six supporting documents.

| Document | Contents |
|---|---|
| [Native Theme Architecture](docs/native-theme-architecture.md) | Native Streamlit themes, configuration, shared styling, color palettes, and theme verification |
| [Application Operating Modes](docs/application-operating-modes.md) | Local and Demo modes, application configuration, database isolation, and scheduler protection |
| [Installation and Setup](docs/installation-and-setup.md) | Environment setup, dependency installation, monitoring execution, dashboard usage, and troubleshooting |
| [Cloud Deployment](docs/cloud-deployment.md) | Streamlit Community Cloud configuration, demo initialization, deployment workflow, and limitations |
| [Automated Testing and CI](docs/automated-testing-and-ci.md) | Test architecture, test isolation, GitHub Actions, regression testing, and verification results |
| [Development Roadmap](docs/development-roadmap.md) | Development phases, implementation milestones, project goals, future enhancements, and project status |

## Development Roadmap and Status

ITOps360 was developed through seven incremental phases.

| Phase | Development Focus | Status |
|---|---|---|
| 1 | Project Setup and System Information Monitoring | Completed |
| 2 | Logging and Error Handling | Completed |
| 3 | System Resource Monitoring and Health Assessment | Completed |
| 4 | Automated Monitoring and Alert Management | Completed |
| 5 | Database Integration, SQL Reporting, and Visualization | Completed |
| 6 | Portfolio Documentation and Initial Continuous Integration | Completed |
| 7 | Demo Mode, Cloud Deployment, and Portfolio Finalization | Completed |

The core application capabilities, isolated operating modes, public cloud demonstration, native themes, and automated testing infrastructure have been implemented.

All seven development phases have been completed. The technical documentation, GitHub repository presentation, public Streamlit demonstration, and professional portfolio readiness have been reviewed, verified, and accepted.

### Future Enhancements

Potential future development areas include:

- Expanded automated dashboard testing and measured test coverage.
- Configurable monitoring thresholds and advanced analytical capabilities.
- Anomaly detection, notification integrations, and report exports.
- Multi-host monitoring and persistent cloud database storage.
- Containerized deployment, authentication, and stronger deployment quality gates.

These enhancements represent future development opportunities rather than currently implemented capabilities or committed delivery timelines.

See the [Development Roadmap](docs/development-roadmap.md) for detailed milestones, learning objectives, proposed enhancements, and project status.

---

ITOps360 demonstrates the integration of IT operations, Python automation, relational database management, SQL analytics, interactive data visualization, software quality assurance, and cloud deployment in a unified portfolio project.
