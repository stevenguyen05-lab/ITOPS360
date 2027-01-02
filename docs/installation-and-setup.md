# ITOps360 – Installation and Setup

[← Back to Project README](../README.md)

---

## Installation and Setup

ITOps360 provides three ways to explore and use the application, depending on the user's monitoring and demonstration requirements.

### Choose an Execution Method

| Execution Method | Purpose | Local Installation Required |
|---|---|---|
| Local Monitoring | Collect and analyze actual system monitoring data. | Yes |
| Local Demo | Explore the dashboard using an isolated synthetic dataset. | Yes |
| Public Live Demo | Access the hosted demonstration directly through a web browser. | No |

Users who only want to explore the application can access the public demonstration without completing the local installation steps.

[Launch ITOps360 Live Demo](https://itops360.streamlit.app/)

### Prerequisites

The following requirements apply to local application execution:

- Python 3.14 (developed and tested with Python 3.14.7).
- Git for cloning the project repository.
- A terminal or command-line environment.
- A web browser for accessing the Streamlit dashboard.
- Internet access for downloading the repository and installing dependencies.

The following development tools are optional:

- Visual Studio Code for source code inspection and development.
- DB Browser for SQLite for database inspection and SQL analysis.
- GitHub CLI for inspecting GitHub Actions workflow results.

### Development and Deployment Environments

| Environment | Platform | Purpose |
|---|---|---|
| Local Development | macOS | Application development, monitoring, and local testing. |
| Continuous Integration | Ubuntu | Automated testing through GitHub Actions. |
| Public Deployment | Streamlit Community Cloud | Hosted synthetic data demonstration. |

### 1. Clone the Repository

Clone the ITOps360 GitHub repository:

```bash
git clone https://github.com/stevenguyen05-lab/ITOPS360.git
```

Navigate to the project directory:

```bash
cd ITOPS360
```

Run the remaining installation and application commands from the project root directory unless otherwise specified.

### 2. Verify Python and Create a Virtual Environment

Verify the installed Python version:

```bash
python3 --version
```

Ensure that Python 3.14 is available before creating the virtual environment.

Create an isolated Python virtual environment:

```bash
python3 -m venv .venv
```

The virtual environment keeps project dependencies separate from the system-wide Python environment.

### 3. Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

Verify the Python version inside the activated virtual environment:

```bash
python --version
```

The terminal prompt may display `(.venv)` to indicate that the virtual environment is active.

Use the same project virtual environment when installing dependencies, running monitoring modules, launching the Streamlit dashboard, and executing automated tests.

If a separate terminal session is opened for the monitoring scheduler or dashboard, activate the virtual environment in that session before running the application.


### 4. Install Dependencies

Ensure that the project virtual environment is activated before installing dependencies.

Install the required third-party Python packages using the project's dependency configuration file:

```bash
python -m pip install -r requirements.txt
```

The `requirements.txt` file specifies pinned versions of the project's direct third-party dependencies to improve consistency across local development, automated testing, and cloud deployment environments.

#### Required Third-Party Dependencies

| Dependency | Version | Purpose |
|---|---|---|
| psutil | 7.2.2 | System information and CPU, memory, disk, and network resource monitoring. |
| Matplotlib | 3.11.2 | Static performance charts and alert visualizations. |
| Pandas | 3.1.2 | Tabular data processing, reporting, and dashboard analytics. |
| Streamlit | 1.69.0 | Interactive multipage dashboard, data visualization, and native theme support. |

#### Python Standard Library Modules

ITOps360 also uses Python standard library modules that do not require separate installation.

| Module | Purpose |
|---|---|
| sqlite3 | SQLite database connections, SQL execution, and transaction management. |
| logging | Application monitoring logs and alert logging. |
| unittest | Automated unit testing. |
| unittest.mock | Mocking dependencies and isolating test behavior. |
| pathlib | File and directory path management. |
| os | Environment variable configuration. |
| datetime | Monitoring timestamps and historical date calculations. |
| random | Reproducible synthetic demo data generation. |
| time | Monitoring scheduler timing. |
| platform | Operating system and platform information. |
| socket | System hostname information. |
| sys | Python module search path configuration. |

#### Verify Dependency Installation

Display the installed versions of the four required third-party packages:

```bash
python -m pip show psutil matplotlib pandas streamlit
```

Compare the installed versions with the versions specified in `requirements.txt`.

Check the installed environment for dependency compatibility issues:

```bash
python -m pip check
```

Expected output when no dependency conflicts are detected:

```text
No broken requirements found.
```

#### Dependency Management

The `requirements.txt` file serves as the primary reference for the project's direct third-party dependencies.

The same dependency configuration is used for:

- Local application development.
- Local monitoring and dashboard execution.
- Local Demo Mode execution.
- Automated testing through GitHub Actions.
- Public deployment through Streamlit Community Cloud.

Additional transitive dependencies are resolved and installed automatically by the package installer.

Pinning direct dependencies improves environment consistency but does not guarantee identical transitive dependency versions across all installations.

Dependency upgrades should be evaluated through automated regression testing and dashboard verification before deployment.


### 5. Run Standalone System Monitoring

Ensure that the project virtual environment is activated and the required dependencies have been installed.

Run the standalone system monitoring module in Local Mode:

```bash
ITOPS360_MODE=local python -m src.monitoring.system_monitor
```

This command retrieves actual system information and resource statistics from the machine on which the monitoring module is executed.

The monitoring information includes:

- Operating system information.
- System hostname.
- CPU utilization.
- Memory utilization.
- Disk utilization.
- Cumulative network statistics.

Network statistics provide additional system monitoring information but are not included in the overall system health classification or persisted in the historical system metrics table.

Standalone system monitoring is useful for verifying basic monitoring functionality before starting automated monitoring.

### 6. Start the Local Monitoring Scheduler

Start automated system monitoring explicitly in Local Mode:

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

The monitoring scheduler runs periodic system health checks every 60 seconds by default.

During each monitoring cycle, the scheduler:

1. Collects actual CPU, memory, and disk utilization metrics.
2. Evaluates overall system health.
3. Detects changes in system health status.
4. Stores monitoring metrics in SQLite.
5. Generates and stores alerts when health status changes.
6. Records monitoring activity through the application logging system.

The local SQLite database is initialized automatically when the monitoring scheduler starts.

Actual monitoring records are stored in:

```text
data/itops360.db
```

The monitoring scheduler continues collecting system metrics while its process remains active.

Press `Ctrl+C` in the scheduler terminal to stop automated monitoring gracefully.

### 7. Launch the Local Interactive Dashboard

The Streamlit dashboard operates independently of the monitoring scheduler.

For continuous monitoring and dashboard analysis, keep the monitoring scheduler running in one terminal session and launch the dashboard in a separate terminal session.

#### Terminal 1 — Monitoring Scheduler

From the project root directory, with the virtual environment activated:

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

If the monitoring scheduler is already running, do not start a duplicate scheduler process.

#### Terminal 2 — Streamlit Dashboard

Open a separate terminal session and navigate to the ITOps360 project root directory.

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Launch the dashboard explicitly in Local Mode:

```bash
ITOPS360_MODE=local streamlit run dashboard/app.py
```

Open the local dashboard in a web browser:

[http://localhost:8501](http://localhost:8501)

If Streamlit assigns a different port, use the Local URL displayed in the terminal output.

#### Local Dashboard Pages

| Page | Purpose |
|---|---|
| System Overview | Overall system health, resource utilization, historical summaries, and alert analytics. |
| Performance Monitoring | Historical CPU, memory, and disk utilization analysis. |
| Alerts & Events | Alert history, status filtering, alert frequency, and related system metrics. |
| SQL Reports & Analytics | SQL-based monitoring reports, aggregated statistics, and interactive visualizations. |

#### Dashboard Appearance

ITOps360 supports native Streamlit Light and Dark themes.

To change the dashboard appearance:

1. Open the Streamlit menu in the upper-right corner.
2. Select Settings.
3. Locate the Theme setting.
4. Select the preferred appearance mode.

The dashboard uses shared theme configuration and styling across all four pages.

#### Refresh Local Dashboard Data

Use the Refresh Dashboard control in the sidebar to clear cached dashboard data and reload available monitoring records.

Refreshing the dashboard does not:

- Start the monitoring scheduler.
- Initiate a new monitoring cycle.
- Generate additional monitoring records.
- Switch the active application mode.

New monitoring records become available as the independent monitoring scheduler collects and stores system metrics.

#### Viewing Previously Collected Data

The dashboard can display existing historical monitoring records even when the monitoring scheduler is not running.

For a new Local Mode installation, start the monitoring scheduler to initialize the local database and collect monitoring records before accessing historical reports.

If the initialized database contains no monitoring records, some dashboard sections may display empty-data messages until monitoring data becomes available.

#### Stop the Local Application

The monitoring scheduler and Streamlit dashboard are independent processes.

To stop the Streamlit dashboard, press `Ctrl+C` in the dashboard terminal.

To stop automated system monitoring, press `Ctrl+C` in the scheduler terminal.

Stopping either process does not automatically stop the other process.

Previously collected monitoring records remain available in the local SQLite database for future analysis.

### 8. Launch the Local Demo Dashboard

Demo Mode allows users to explore the complete ITOps360 dashboard using synthetic monitoring data without running the actual system monitoring scheduler.

Complete the repository setup, virtual environment activation, and dependency installation steps before launching the local demonstration.

#### Start Demo Mode

From the project root directory, ensure that the existing virtual environment is activated:

```bash
source .venv/bin/activate
```

Launch the Streamlit dashboard explicitly in Demo Mode:

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

Open the dashboard in a web browser:

[http://localhost:8501](http://localhost:8501)

If Streamlit assigns a different port, use the Local URL displayed in the terminal output.

#### Automatic Database Initialization

When required, the application automatically creates and initializes the synthetic demo database:

```text
data/itops360_demo.db
```

The initialization process generates synthetic monitoring metrics and associated alert records before the dashboard loads its reporting data.

An existing demo dataset that passes initialization validation is reused without generating duplicate records.

No manual SQL execution or database preparation is required for normal Demo Mode startup.

#### Verify Demo Mode

After launching the dashboard, verify the following application indicators:

| Verification Item | Expected Result |
|---|---|
| Application Mode | Demo Mode |
| Data Source | Synthetic monitoring data |
| Total Monitoring Records | 720 |
| Total Alert Records | 241 |
| Historical Monitoring Period | 30 days |
| Dashboard Pages | 4 |
| Native Appearance Modes | Light and Dark |
| Monitoring Scheduler | Not required |

The Demo Mode indicator in the sidebar distinguishes synthetic demonstration data from actual system monitoring data.

#### Explore the Demo Dashboard

Users can navigate between all four dashboard pages:

1. System Overview
2. Performance Monitoring
3. Alerts & Events
4. SQL Reports & Analytics

The synthetic dataset supports historical performance analysis, resource utilization trends, alert filtering, alert frequency analysis, and SQL-based reporting.

Users can change the dashboard appearance through the native Streamlit theme settings.

The Refresh Dashboard control reloads cached data without appending additional synthetic monitoring records.

#### Monitoring Scheduler Restrictions

The monitoring scheduler is not required for Demo Mode.

The application configuration prevents the monitoring scheduler from starting when Demo Mode is active.

Demo Mode does not collect actual system monitoring records through the scheduler.

#### Switch Between Local Mode and Demo Mode

The application mode is selected through the environment configuration when the application starts.

To switch operating modes:

1. Stop the running Streamlit dashboard by pressing `Ctrl+C`.
2. Launch the dashboard using the command for the desired application mode.

For Local Mode:

```bash
ITOPS360_MODE=local streamlit run dashboard/app.py
```

For Demo Mode:

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

Switching the dashboard operating mode does not merge, overwrite, or transfer monitoring records between the local and demo databases.

The monitoring scheduler operates independently of the dashboard and must be managed separately.

#### Stop the Demo Dashboard

Press `Ctrl+C` in the dashboard terminal to stop the Streamlit server.

The initialized demo database remains available for subsequent local application sessions.

Deleting or regenerating the demo database is not required during normal application usage.


### 9. Access the Public Live Demo

ITOps360 provides a publicly accessible interactive dashboard hosted on Streamlit Community Cloud.

The public demonstration allows users, recruiters, hiring managers, and technical reviewers to explore the application without completing the local installation process.

#### Launch the Public Dashboard

Access the hosted application directly through a web browser:

[Launch ITOps360 Live Demo](https://itops360.streamlit.app/)

No local Python installation, repository cloning, virtual environment, dependency installation, or monitoring scheduler is required.

The public application does not require a GitHub account or access to the developer's local machine.

#### Explore the Public Dashboard

The public demonstration supports the following interactive dashboard pages:

| Dashboard Page | Available Functionality |
|---|---|
| System Overview | Overall system health, resource utilization, historical performance summaries, and alert analytics. |
| Performance Monitoring | CPU, memory, and disk utilization trends and historical performance analysis. |
| Alerts & Events | Alert history, status filtering, alert frequency, and related system metrics. |
| SQL Reports & Analytics | Aggregated SQL reports, historical statistics, and interactive visualizations. |

#### Recommended Demonstration Workflow

1. Open the public ITOps360 dashboard.
2. Verify the Demo Mode indicator in the sidebar.
3. Review the System Overview page.
4. Explore historical resource utilization through Performance Monitoring.
5. Examine alert history and status filtering through Alerts & Events.
6. Review aggregated monitoring reports through SQL Reports & Analytics.
7. Switch between native Light and Dark themes.
8. Use the Refresh Dashboard control to reload available dashboard data.

#### Expected Demo Dataset

| Dataset Component | Expected Value |
|---|---|
| Application Mode | Demo Mode |
| Monitoring Records | 720 |
| Alert Records | 241 |
| Historical Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Dashboard Pages | 4 |
| Appearance Modes | Light and Dark |
| Data Source | Synthetic monitoring data |

The public dashboard uses the same application components, database schema, SQL reporting functions, and visualization capabilities as the locally executed demonstration.

#### Change Dashboard Appearance

The public dashboard supports native Streamlit theme settings.

To change the appearance:

1. Open the Streamlit menu in the upper-right corner.
2. Select Settings.
3. Locate the Theme setting.
4. Select the preferred Light or Dark appearance.

The shared theme configuration provides consistent dashboard styling across all four pages.

#### Refresh Public Dashboard Data

Use the Refresh Dashboard control in the sidebar to reload cached monitoring and reporting data.

Refreshing the public dashboard does not:

- Collect actual system monitoring data.
- Start a monitoring scheduler.
- Append additional synthetic monitoring records.
- Access the developer's local database.
- Switch the application to Local Mode.

#### Public Application Availability

The public application is hosted on Streamlit Community Cloud and operates independently of the developer's local development environment.

The developer's computer and local monitoring scheduler do not need to remain active for visitors to access the hosted demonstration.

Streamlit Community Cloud may suspend inactive applications.

If the application is sleeping, follow the on-screen instructions to wake the application and allow time for initialization.

Temporary startup delays, maintenance, or hosting platform availability may affect access to the public demonstration.

If the public application is temporarily unavailable, users can follow the Local Demo Mode instructions to run the demonstration independently.

#### Public Demo Data Privacy

The public application operates exclusively in Demo Mode and uses an isolated synthetic SQLite database.

The displayed monitoring records, alerts, resource utilization statistics, and historical reports are generated for demonstration purposes.

The public dashboard does not collect actual system monitoring metrics from visitors' computers.

The developer's local monitoring database, application logs, and database backups are not required for public application execution.

The synthetic dataset does not represent actual production infrastructure or organizational monitoring activity.


### 10. Run Automated Tests

ITOps360 includes an automated test suite implemented using Python's built-in `unittest` framework.

Ensure that the project virtual environment is activated and the required dependencies have been installed.

Run the complete automated test suite from the project root directory:

```bash
ITOPS360_MODE=local python -m unittest discover -s tests -v
```

The explicit Local Mode configuration provides a consistent application environment for test execution.

The current automated test suite includes 48 tests.

| Test Category | Number of Tests |
|---|---:|
| Alert Management | 4 |
| Application Configuration | 5 |
| Database Management | 9 |
| Synthetic Demo Data | 11 |
| SQL Reporting | 10 |
| Monitoring Scheduler | 3 |
| Data Visualization | 6 |
| Total | 48 |

The automated tests cover application mode validation, database operations, alert generation, SQL reporting, synthetic data generation, transaction rollback, concurrent demo initialization, duplicate prevention, scheduler restrictions, and visualization functionality.

The test suite uses temporary databases and mocked dependencies where appropriate to isolate test behavior from normal application execution.

A running monitoring scheduler or Streamlit dashboard is not required to execute the automated test suite.

A successful test run should include the following summary:

```text
Ran 48 tests

OK
```

The actual execution time may vary depending on the operating environment.

The automated test suite has been successfully executed locally on macOS and through GitHub Actions on Ubuntu.

Automated unit testing is complemented by manual dashboard verification, including navigation, native theme switching, data consistency, and public deployment verification.

### 11. Troubleshooting

The following troubleshooting guidance addresses common installation, configuration, database, and dashboard startup issues.

#### Python Version Issues

Verify the installed Python version:

```bash
python3 --version
```

If the virtual environment is already activated, verify its Python version:

```bash
python --version
```

ITOps360 was developed and tested using Python 3.14.7.

Ensure that a compatible Python 3.14 installation is available before creating the project virtual environment.

#### Virtual Environment Issues

If Python packages or application commands cannot be located, ensure that the terminal is currently inside the ITOps360 project root directory.

Activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Activate the virtual environment separately in each terminal session used for application execution.

#### Missing Dependencies

If a required third-party package is unavailable, install the dependencies from the project's dependency configuration file:

```bash
python -m pip install -r requirements.txt
```

Check the installed environment for dependency compatibility issues:

```bash
python -m pip check
```

Avoid upgrading individual dependencies without evaluating compatibility with the pinned project requirements.

#### Invalid Application Mode

ITOps360 supports the following application mode values:

- `local`
- `demo`

An unsupported `ITOPS360_MODE` value causes application mode validation to fail.

Restart the application using an explicit supported mode.

For Local Mode:

```bash
ITOPS360_MODE=local streamlit run dashboard/app.py
```

For Demo Mode:

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

#### Local Dashboard Contains No Monitoring Data

If the Local Mode database has not been initialized or contains no monitoring records, historical dashboard reports may be unavailable or empty.

Start the monitoring scheduler in Local Mode:

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

Allow the scheduler to complete a monitoring cycle before refreshing the dashboard.

If the scheduler is already running, do not start another scheduler process.

#### Demo Database Initialization Issues

The application automatically initializes the synthetic demo database when required.

If Demo Mode initialization fails:

1. Verify that the application is running in Demo Mode.
2. Confirm that the application has permission to access its runtime data directory.
3. Review the terminal output or deployment logs for initialization errors.
4. Verify that the local and demo database paths remain separate.

An existing demo database that fails initialization validation is not automatically overwritten.

Preserve existing database files and backups before attempting manual database recovery.

Do not replace or delete the local monitoring database to resolve a Demo Mode initialization issue.

#### Monitoring Scheduler Does Not Start in Demo Mode

The monitoring scheduler is intentionally disabled when Demo Mode is active.

This behavior protects the separation between actual monitoring activity and synthetic demonstration data.

To collect actual system monitoring records, explicitly start the scheduler in Local Mode:

```bash
ITOPS360_MODE=local python -m src.automation.scheduler
```

#### Streamlit Dashboard Does Not Open

Ensure that the Streamlit server has started successfully.

Review the terminal output for the Local URL.

The default local dashboard address is:

[http://localhost:8501](http://localhost:8501)

If the default port is unavailable, use the alternative Local URL displayed by Streamlit.

If necessary, stop an existing Streamlit process that is no longer needed before launching another dashboard instance.

#### Dashboard Data Does Not Update

Use the Refresh Dashboard control in the sidebar to clear cached dashboard data and reload available monitoring records.

In Local Mode, verify that the monitoring scheduler is running if continuous data collection is required.

In Demo Mode, the synthetic dataset remains stable during normal dashboard refresh operations.

Refreshing the dashboard does not independently collect or generate new monitoring records.

#### Dashboard Appearance Issues

Use the native Streamlit theme settings to switch between Light and Dark appearance modes.

Open the Streamlit menu, select Settings, and locate the Theme setting.

The application uses shared theme configuration and styling through:

- `.streamlit/config.toml`
- `dashboard/theme.py`

Avoid modifying theme configuration files solely to switch the dashboard appearance.

#### Public Live Demo Is Sleeping or Temporarily Unavailable

The public demonstration is hosted on Streamlit Community Cloud:

[Launch ITOps360 Live Demo](https://itops360.streamlit.app/)

Inactive applications may enter a sleeping state.

Follow the on-screen instructions to wake the application and allow time for startup and database initialization.

If the hosted demonstration remains unavailable, use the Local Demo Mode instructions to run the application independently.

#### Automated Tests Fail

If an automated test fails:

1. Verify the Python version.
2. Confirm that the project virtual environment is activated.
3. Verify the installed dependencies against `requirements.txt`.
4. Confirm that the test command is executed from the project root directory.
5. Review the failing test name and associated traceback.

Run the complete test suite again after resolving the identified issue.

Do not modify test assertions solely to suppress failures without investigating the underlying application behavior.

#### Application Shutdown

Press `Ctrl+C` in the terminal running the monitoring scheduler or Streamlit dashboard to stop the corresponding process.

The monitoring scheduler and dashboard operate independently and must be stopped separately when both are running.

Stopping the application does not require deleting runtime databases, application logs, database backups, or the Python virtual environment.
