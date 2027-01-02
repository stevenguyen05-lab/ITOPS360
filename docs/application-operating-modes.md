# ITOps360 – Application Operating Modes

[← Back to Project README](../README.md)

---

## Application Operating Modes

ITOps360 supports two isolated operating modes: Local Mode and Demo Mode.

Both modes share the same database schema, SQL reporting functions, dashboard components, and native theme configuration while maintaining separate data sources and database files.

### Application Mode Selection

The active application mode is controlled through the `ITOPS360_MODE` environment variable.

Application configuration is centralized in `src/config.py`.

| Configuration | Value |
|---|---|
| Environment Variable | `ITOPS360_MODE` |
| Default Mode | `local` |
| Supported Modes | `local`, `demo` |
| Local Database | `data/itops360.db` |
| Demo Database | `data/itops360_demo.db` |
| Invalid Configuration Handling | `ValueError` |
| Case Normalization | Supported |
| Whitespace Normalization | Supported |

When the environment variable is not configured, ITOps360 defaults to Local Mode.

Configuration values are normalized by removing leading and trailing whitespace and converting characters to lowercase.

Unsupported or empty configuration values raise a `ValueError` rather than silently selecting an unintended operating mode.

### Configuration Functions

| Function | Responsibility |
|---|---|
| `get_application_mode()` | Retrieve, normalize, and validate the configured application mode. |
| `is_local_mode()` | Determine whether the application is running in Local Mode. |
| `is_demo_mode()` | Determine whether the application is running in Demo Mode. |
| `get_database_path()` | Return the SQLite database path associated with the active application mode. |
| `is_monitoring_enabled()` | Determine whether actual system monitoring is permitted under the active application mode. |

### Operating Mode Comparison

| Component | Local Mode | Demo Mode |
|---|---|---|
| Configuration Value | `local` | `demo` |
| Default Mode | Yes | No |
| Data Source | Actual system monitoring metrics | Synthetic demonstration data |
| SQLite Database | `itops360.db` | `itops360_demo.db` |
| Monitoring Scheduler | Supported | Disabled |
| Data Collection | Periodic system monitoring | Pre-generated synthetic dataset |
| Monitoring Records | Depends on monitoring activity | 720 |
| Alert Records | Depends on health status changes | 241 |
| Historical Monitoring Period | Depends on monitoring activity | 30 days |
| Automatic Demo Database Initialization | No | Yes |
| Dashboard Pages | 4 | 4 |
| Native Light and Dark Themes | Supported | Supported |
| SQL Reporting and Analytics | Supported | Supported |
| Local Dashboard Execution | Supported | Supported |
| Public Streamlit Community Cloud Deployment | Not configured | Supported |

Application mode selection occurs through runtime configuration rather than through a dashboard mode-switching control.

Selecting Local Mode permits actual system monitoring but does not automatically start the monitoring scheduler.


### Local Mode

Local Mode is the default operating mode of ITOps360 and is designed for actual IT operations monitoring and historical system performance analysis.

In this mode, the application collects system resource information from the machine on which the monitoring modules are executed.

#### Local Mode Capabilities

- Collect actual CPU, memory, disk, and network statistics using psutil.
- Evaluate system health based on CPU, memory, and disk utilization.
- Execute periodic monitoring cycles through the monitoring scheduler.
- Detect system health status changes and generate alerts.
- Store historical monitoring metrics and alert records in SQLite.
- Analyze collected data through SQL reporting functions.
- Generate static performance and alert visualizations using Matplotlib.
- Present historical monitoring data through the interactive Streamlit dashboard.

#### Local Mode Configuration

Local Mode is selected automatically when the `ITOPS360_MODE` environment variable is not configured.

The mode can also be selected explicitly when launching an application component.

The following commands assume that the project dependencies have been installed and the Python virtual environment has been activated.

#### Start the Monitoring Scheduler

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

The monitoring scheduler periodically collects actual system metrics, evaluates system health, detects health status transitions, and stores monitoring records in the local SQLite database.

The scheduler operates independently of the Streamlit dashboard.

To stop the monitoring scheduler, press `Ctrl+C` in its Terminal session.

#### Launch the Local Dashboard

Open a separate Terminal session, activate the project virtual environment, and run:

```bash
ITOPS360_MODE=local streamlit run dashboard/app.py
```

Access the dashboard at:

[http://localhost:8501](http://localhost:8501)

The dashboard provides four interactive pages:

1. System Overview
2. Performance Monitoring
3. Alerts & Events
4. SQL Reports & Analytics

Starting the dashboard does not automatically start the monitoring scheduler.

The dashboard can display previously collected monitoring records even when the scheduler is not running.

The Refresh Dashboard control refreshes cached dashboard data but does not initiate a new monitoring cycle.

#### Local Data Storage

Local Mode stores actual monitoring metrics and alert records in:

```text
data/itops360.db
```

The number of monitoring records, alert records, and available historical dates depends on actual monitoring activity.

Unlike Demo Mode, Local Mode does not use a predefined synthetic dataset.

Application monitoring events and alerts are recorded through the logging system.

#### Local Data Privacy

The local SQLite database, application logs, and database backups are excluded from Git tracking.

Actual system monitoring records remain separate from the synthetic dataset used by the public demonstration application.

The public Streamlit Community Cloud deployment does not require access to the local monitoring database or an active monitoring scheduler on the user's machine.


### Demo Mode

Demo Mode is designed to provide a safe, reproducible, and interactive demonstration of ITOps360 without requiring actual system monitoring activity.

Instead of collecting real system resource information, Demo Mode uses an isolated synthetic dataset that represents historical IT operations monitoring activity.

This mode allows users, recruiters, and technical reviewers to explore the application's monitoring, reporting, visualization, and analytics capabilities without requiring access to personal system monitoring data.

#### Demo Mode Capabilities

- Automatically initialize an isolated synthetic monitoring database when required.
- Generate reproducible synthetic monitoring metrics using a fixed random seed.
- Simulate Healthy, Warning, and Critical system health conditions.
- Generate synthetic alerts based on system health status transitions.
- Maintain relationships between alert records and their associated monitoring metrics.
- Support all four interactive Streamlit dashboard pages.
- Provide the same SQL reporting and analytics functions used in Local Mode.
- Support native Light and Dark dashboard themes.
- Operate without an active monitoring scheduler.

#### Synthetic Dataset

The synthetic dataset is generated through `src/database/demo_data.py`.

| Dataset Component | Value |
|---|---|
| Monitoring Records | 720 |
| Alert Records | 241 |
| Historical Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Monitoring Frequency | Hourly synthetic timestamps |
| Random Seed | 42 |
| Data Source | Programmatically generated synthetic data |
| Database | `data/itops360_demo.db` |

The synthetic monitoring dataset includes the following system health distribution:

| System Health Status | Monitoring Records | Percentage |
|---|---:|---:|
| Healthy | 576 | 80% |
| Warning | 108 | 15% |
| Critical | 36 | 5% |
| Total | 720 | 100% |

Synthetic alerts are generated when the system health status changes between consecutive monitoring records.

| Alert Status | Alert Records | Percentage |
|---|---:|---:|
| Healthy / Recovery | 114 | 47.30% |
| Warning | 94 | 39.00% |
| Critical | 33 | 13.69% |
| Total | 241 | 100% |

Individual percentages may differ slightly from the total due to rounding.

The fixed random seed provides reproducible synthetic resource values and health status distributions. Historical timestamps are generated relative to the selected dataset reference date, so independently initialized databases may represent different calendar dates.

#### Demo Mode Configuration

Demo Mode must be explicitly selected through the `ITOPS360_MODE` environment variable or the supported deployment configuration.

The following command assumes that the project dependencies have been installed and the Python virtual environment has been activated.

#### Launch the Demo Dashboard Locally

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

Access the dashboard at:

[http://localhost:8501](http://localhost:8501)

When required, the application automatically initializes the synthetic demo database before loading dashboard data.

A separate monitoring scheduler is not required and must not be started in Demo Mode.

#### Automatic Demo Database Initialization

The demo database initialization process is designed to support safe and repeatable application startup.

The initialization process:

- Generates synthetic monitoring metrics and alert records.
- Creates the required SQLite database tables when necessary.
- Maintains foreign key relationships between monitoring metrics and alerts.
- Uses database transactions to support atomic initialization.
- Reuses an existing demo dataset that passes initialization validation.
- Prevents duplicate dataset generation during repeated application startup.
- Rolls back database changes if initialization fails.
- Protects the local monitoring database from demo initialization.

An existing incomplete or inconsistent dataset that fails initialization validation is not silently overwritten.

#### Demo Data Storage

Demo Mode stores synthetic monitoring metrics and alert records in:

```text
data/itops360_demo.db
```

The demo database uses the same schema as the local monitoring database while remaining physically separate.

Refreshing the dashboard reloads cached monitoring and reporting data without generating additional synthetic monitoring records.

#### Public Live Demo

The public ITOps360 dashboard is hosted on Streamlit Community Cloud.

[Launch ITOps360 Live Demo](https://itops360.streamlit.app/)

The public deployment is configured to run exclusively in Demo Mode.

Visitors can explore all four dashboard pages without installing Python, cloning the GitHub repository, or running a monitoring scheduler on their own machines.

The public dashboard does not require access to the developer's local monitoring database or personal system resource information.

Streamlit Community Cloud may suspend inactive applications. The application may require a short startup period when accessed again.

If the cloud runtime database is unavailable after a restart or redeployment, the application can initialize a new synthetic dataset.

#### Synthetic Data Disclosure

All monitoring metrics, health status records, alerts, and historical performance reports displayed in Demo Mode are based on synthetic demonstration data.

The dataset is intended to demonstrate the application's technical functionality and analytics capabilities.

It does not represent actual production infrastructure, real organizational monitoring activity, or the personal system performance of dashboard visitors.


### Database Isolation and Protection

ITOps360 maintains separate SQLite databases for Local Mode and Demo Mode to prevent the unintended mixing of actual monitoring data and synthetic demonstration data.

#### Database Separation

| Database Property | Local Mode | Demo Mode |
|---|---|---|
| Database File | `data/itops360.db` | `data/itops360_demo.db` |
| Data Source | Actual system monitoring | Synthetic data generation |
| Database Schema | Shared application schema | Shared application schema |
| Data Population | Monitoring scheduler | Demo database initialization |
| Historical Records | Based on monitoring activity | Pre-generated synthetic dataset |
| Git Tracking | Excluded | Excluded |
| Public Cloud Usage | Not used | Supported |

Both databases use the same application schema, allowing shared database operations, SQL reporting functions, and dashboard components to operate without combining records from different application modes.

#### Configuration-Based Database Selection

Database selection is centralized through `src/config.py` and integrated with the database management layer.

The `get_database_path()` function returns the database path associated with the active application mode.

The application accesses the database selected for the current operating mode rather than combining data from both database files.

Invalid application mode values are rejected to prevent unintended database selection.

#### Database Integrity

ITOps360 uses SQLite foreign key enforcement to maintain relationships between monitoring metrics and associated alert records.

The database schema supports historical monitoring analysis and relationships between the `system_metrics` and `alerts` tables.

Demo alert records reference their associated monitoring records through the `metric_id` foreign key.

#### Transaction Management

Demo database initialization uses SQLite transactions to maintain consistency during synthetic dataset creation.

The initialization process uses `BEGIN IMMEDIATE` to coordinate database initialization and prevent conflicting concurrent write operations.

Monitoring metrics and their associated synthetic alerts are inserted within the initialization transaction.

If initialization fails, the transaction is rolled back to prevent partially committed synthetic datasets.

#### Duplicate Prevention and Idempotent Initialization

The demo initialization process is designed to support repeated application startup without generating duplicate monitoring records or alerts.

An existing demo dataset that passes initialization validation is reused.

Repeated dashboard startup and manual dashboard refresh operations do not append additional synthetic monitoring records to an initialized demo database.

Concurrent initialization protection helps prevent multiple application processes from independently populating the same demo database.

#### Local Database Protection

The demo initialization process includes database path validation to protect the local monitoring database from unintended synthetic data generation.

The local database is not used as the destination for demo dataset initialization.

An incomplete or inconsistent demo dataset that fails initialization validation is not automatically deleted or overwritten.

The monitoring scheduler also checks the active application mode before starting periodic monitoring activity.

Actual system monitoring through the scheduler is permitted in Local Mode and disabled in Demo Mode.

#### Version Control and Runtime Data Protection

The following runtime artifacts are excluded from Git tracking:

- Local SQLite monitoring databases.
- Synthetic demo SQLite databases.
- Database backups and database-related runtime files.
- Application logs.
- Python virtual environments.
- Streamlit secrets files.

The GitHub repository contains the application source code, database schema implementation, synthetic data generation logic, configuration files, automated tests, and project documentation.

Runtime databases are created and maintained independently of the tracked repository files.

The public Streamlit Community Cloud application generates its own synthetic dataset and does not require the developer's local database or actual monitoring records.

#### Database Protection Summary

| Protection Mechanism | Implementation |
|---|---|
| Application Mode Validation | Restricts configuration to supported operating modes. |
| Database Isolation | Maintains separate local and demo SQLite database files. |
| Foreign Key Enforcement | Preserves relationships between monitoring metrics and alerts. |
| Atomic Initialization | Uses transactions during synthetic dataset creation. |
| Transaction Rollback | Reverses uncommitted initialization changes when an error occurs. |
| Duplicate Prevention | Reuses an existing demo dataset that passes initialization validation. |
| Concurrent Initialization Protection | Coordinates database initialization through SQLite transaction locking. |
| Local Database Protection | Prevents demo initialization from targeting the local monitoring database. |
| Scheduler Protection | Prevents periodic monitoring scheduler startup in Demo Mode. |
| Git Exclusion | Keeps runtime databases, logs, backups, and secrets outside tracked repository files. |

These mechanisms support database consistency, reproducible demonstrations, and separation between actual monitoring activity and public portfolio data.
