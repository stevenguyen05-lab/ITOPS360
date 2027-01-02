# ITOps360 – Cloud Deployment

[← Back to Project README](../README.md)

---

## Cloud Deployment

ITOps360 is deployed as a publicly accessible interactive application on Streamlit Community Cloud.

The cloud deployment extends the local monitoring and analytics system into a hosted portfolio demonstration that can be accessed directly through a web browser.

The public application operates exclusively in Demo Mode and uses synthetic monitoring data to demonstrate the project's system monitoring, database management, SQL reporting, alert analytics, and interactive visualization capabilities.

**Public Application:** [ITOps360 Live Demo](https://itops360.streamlit.app/)

**Source Repository:** [ITOps360 GitHub Repository](https://github.com/stevenguyen05-lab/ITOPS360)

### Cloud Deployment Architecture

The cloud deployment architecture integrates the GitHub source repository, automated continuous integration, Streamlit Community Cloud, application mode configuration, synthetic database initialization, and interactive dashboard presentation.

```mermaid
flowchart TD

    subgraph DEV["Local Development Environment"]
        LOCAL["Python Development"]
        TEST["Local Automated Testing"]
        GIT["Git Version Control"]

        LOCAL --> TEST
        TEST --> GIT
    end

    subgraph REPO["GitHub Repository"]
        MAIN["ITOPS360 - main Branch"]
        REQUIREMENTS["requirements.txt"]
        SOURCE["Application Source Code"]
        WORKFLOW["GitHub Actions Workflow"]
    end

    GIT -->|Approved Commit and Push| MAIN

    MAIN --> REQUIREMENTS
    MAIN --> SOURCE
    MAIN --> WORKFLOW

    subgraph CI["Continuous Integration"]
        ACTIONS["GitHub Actions"]
        UNIT["48 Automated Unit Tests"]

        ACTIONS --> UNIT
    end

    WORKFLOW --> ACTIONS

    subgraph CLOUD["Streamlit Community Cloud"]
        DEPLOY["GitHub-Connected Deployment"]
        RUNTIME["Python 3.14 Runtime"]
        CONFIG["ITOPS360_MODE=demo"]
        APP["dashboard/app.py"]
        INIT["Automatic Demo Database Initialization"]
        DB["Synthetic SQLite Database"]
        REPORT["SQL Reporting and Analytics"]
        DASH["Interactive Streamlit Dashboard"]

        DEPLOY --> RUNTIME
        RUNTIME --> APP
        CONFIG --> APP
        APP --> INIT
        INIT --> DB
        DB --> REPORT
        REPORT --> DASH
    end

    MAIN -->|Repository Updates| DEPLOY
    REQUIREMENTS -->|Dependency Installation| RUNTIME
    SOURCE -->|Application Files| APP

    subgraph PUBLIC["Public Application Access"]
        BROWSER["Visitor Web Browser"]
        PAGES["Four Dashboard Pages"]
        THEME["Native Light and Dark Themes"]

        BROWSER --> PAGES
        PAGES --> THEME
    end

    DASH --> BROWSER

    classDef development fill:#1E3A5F,stroke:#60A5FA,color:#FFFFFF
    classDef repository fill:#374151,stroke:#9CA3AF,color:#FFFFFF
    classDef testing fill:#14532D,stroke:#4ADE80,color:#FFFFFF
    classDef cloud fill:#7F1D1D,stroke:#F87171,color:#FFFFFF
    classDef database fill:#78350F,stroke:#FBBF24,color:#FFFFFF
    classDef presentation fill:#4C1D95,stroke:#A78BFA,color:#FFFFFF

    class LOCAL,TEST,GIT development
    class MAIN,REQUIREMENTS,SOURCE,WORKFLOW repository
    class ACTIONS,UNIT testing
    class DEPLOY,RUNTIME,CONFIG,APP cloud
    class INIT,DB,REPORT database
    class DASH,BROWSER,PAGES,THEME presentation
```

#### Cloud Architecture Components

| Component | Responsibility |
|---|---|
| Local Development Environment | Develop, maintain, and validate application functionality before publishing repository changes. |
| Git Version Control | Track approved source code and documentation changes. |
| GitHub Repository | Maintain application source code, dependency configuration, documentation, and automated testing workflows. |
| GitHub Actions | Execute the automated test suite through continuous integration. |
| Streamlit Community Cloud | Host the public interactive dashboard and manage GitHub-connected application updates. |
| Python Runtime | Provide the Python execution environment required by the application. |
| Dependency Configuration | Define pinned direct third-party dependencies through `requirements.txt`. |
| Application Mode Configuration | Select Demo Mode through the cloud runtime configuration. |
| Application Entry Point | Initialize and execute the Streamlit application through `dashboard/app.py`. |
| Demo Data Initialization | Generate or reuse the validated synthetic monitoring dataset. |
| Synthetic SQLite Database | Store isolated synthetic monitoring metrics and alert records. |
| SQL Reporting | Retrieve and aggregate monitoring data for analytical reports. |
| Interactive Dashboard | Present monitoring statistics, performance trends, alert analytics, and SQL reports. |
| Native Theme Configuration | Provide consistent Light and Dark appearance modes across dashboard pages. |
| Public Web Browser | Allow visitors to access the hosted demonstration without local installation. |

#### Deployment and Continuous Integration Separation

GitHub Actions and Streamlit Community Cloud perform separate responsibilities within the project architecture.

GitHub Actions validates application functionality through automated testing, while Streamlit Community Cloud manages the hosted application and GitHub-connected deployment updates.

The current deployment architecture does not enforce successful GitHub Actions execution as an automatic deployment gate.

Local regression testing and post-deployment verification are used to evaluate application changes and confirm expected dashboard behavior.

#### Cloud Runtime Independence

The hosted application operates independently of the developer's local development environment.

The public dashboard does not require:

- An active local computer.
- A running local monitoring scheduler.
- Access to the local monitoring database.
- Local application logs or database backups.
- The developer's local Python virtual environment.

Streamlit Community Cloud provides its own application runtime, installs the required dependencies, and initializes the synthetic demonstration dataset when required.


### Streamlit Community Cloud Configuration

ITOps360 uses Streamlit Community Cloud to host its public interactive demonstration.

The deployment is connected directly to the project's GitHub repository and uses the existing Streamlit dashboard as the application entry point.

#### Deployment Configuration

| Configuration Item | Value |
|---|---|
| Hosting Platform | Streamlit Community Cloud |
| Repository Owner | `stevenguyen05-lab` |
| Repository Name | `ITOPS360` |
| Deployment Branch | `main` |
| Main Application File | `dashboard/app.py` |
| Python Version | 3.14 |
| Application Visibility | Public |
| Application Subdomain | `itops360` |
| Dependency Configuration | `requirements.txt` |
| Application Mode | Demo Mode |
| Public Application URL | [https://itops360.streamlit.app/](https://itops360.streamlit.app/) |

#### Deployment Prerequisites

Deploying a new hosted instance requires:

- A GitHub account with access to the application repository.
- A Streamlit Community Cloud account.
- Authorization for Streamlit Community Cloud to access the selected GitHub repository.
- A valid Streamlit application entry point.
- A compatible Python runtime.
- A dependency configuration file.
- Appropriate application mode configuration.

These requirements apply to application deployment and administration, not to visitors accessing the existing public demonstration.

#### Initial Deployment Procedure

The original ITOps360 cloud deployment was configured using the following procedure:

1. Access Streamlit Community Cloud.
2. Authenticate using the authorized GitHub account.
3. Create a new application from an existing GitHub repository.
4. Select the `stevenguyen05-lab/ITOPS360` repository.
5. Select the `main` deployment branch.
6. Set the main application file to `dashboard/app.py`.
7. Configure Python 3.14 in the advanced deployment settings.
8. Configure Demo Mode through Streamlit Secrets.
9. Select an available application subdomain.
10. Deploy the application.
11. Review deployment logs and verify successful application startup.
12. Validate public dashboard accessibility and synthetic data consistency.

Streamlit Community Cloud management interface labels and deployment options may change over time.

The existing public ITOps360 deployment uses the `itops360` application subdomain. Availability of a specific subdomain for additional deployments is subject to the hosting platform.

#### Cloud Python Environment

Streamlit Community Cloud provisions an independent Python execution environment for the hosted application.

| Environment | Python Configuration |
|---|---|
| Local Development | Python 3.14.7 |
| Cloud Deployment | Python 3.14 |
| Initial Cloud Runtime Observed | Python 3.14.11 |

The cloud environment is managed by the hosting platform.

The exact Python patch version may change when the cloud runtime is updated or rebuilt.

The developer's local Python virtual environment is not uploaded or reused by the hosted application.

#### Cloud Dependency Installation

Streamlit Community Cloud installs the application dependencies using the repository's `requirements.txt` file.

The current pinned direct third-party dependencies are:

| Dependency | Version |
|---|---|
| psutil | 7.2.2 |
| Matplotlib | 3.11.2 |
| Pandas | 3.1.2 |
| Streamlit | 1.69.0 |

The hosting platform resolves and installs additional transitive dependencies as required.

The same direct dependency configuration supports local development, automated testing, and cloud deployment.

#### Application Startup

After the cloud runtime and required dependencies are prepared, Streamlit Community Cloud launches the application using:

```text
dashboard/app.py
```

The application determines its operating mode from the configured runtime environment.

For the public deployment, Demo Mode is explicitly selected.

During normal startup, the application:

1. Loads the application configuration.
2. Validates the selected operating mode.
3. Initializes or reuses the synthetic demo database when required.
4. Loads monitoring metrics and SQL reporting data.
5. Configures dashboard navigation and shared styling.
6. Presents the interactive dashboard through the public application URL.

The public deployment does not start the actual system monitoring scheduler.

#### Initial Deployment Verification

The original cloud deployment was successfully verified against the following criteria:

| Verification Item | Observed Result |
|---|---|
| GitHub Repository Access | Successful |
| Repository Source Retrieval | Successful |
| Python Runtime Initialization | Successful |
| Dependency Installation | Successful |
| Streamlit Application Startup | Successful |
| Demo Mode Configuration | Successful |
| Synthetic Database Initialization | Successful |
| Public Dashboard Accessibility | Successful |
| Dashboard Navigation | Successful |
| Synthetic Data Consistency | Successful |

The deployed application was also accessed through a private browser session to verify public accessibility without requiring a GitHub account.

These results describe the observed deployment verification and do not guarantee uninterrupted future hosting availability.


### Application Mode and Secrets Configuration

ITOps360 uses a centralized application configuration module to control its operating mode, database selection, and monitoring availability.

The public cloud deployment explicitly selects Demo Mode to ensure that the hosted application uses synthetic monitoring data rather than actual system monitoring activity.

#### Cloud Runtime Configuration

The public application is configured through Streamlit Community Cloud Secrets using the following TOML configuration:

```toml
ITOPS360_MODE = "demo"
```

This configuration is managed through the Streamlit Community Cloud application settings.

Streamlit exposes the root-level configuration value as an environment variable that can be accessed by the application's configuration module.

The application does not require a separate cloud-specific source code implementation to select Demo Mode.

#### Configure Application Mode in Streamlit Community Cloud

When deploying or administering a hosted ITOps360 instance:

1. Open the Streamlit Community Cloud application management interface.
2. Select the appropriate application.
3. Open the application settings.
4. Locate the Secrets configuration.
5. Add the root-level `ITOPS360_MODE = "demo"` configuration.
6. Save the configuration.
7. Allow the application to restart or reload as required.
8. Verify that the dashboard displays the Demo Mode indicator.

The exact management interface labels may change as Streamlit Community Cloud evolves.

The existing public ITOps360 application has already been configured to use Demo Mode.

Visitors do not need to configure application secrets to access the public demonstration.

#### Application Configuration Module

The centralized application configuration is implemented in:

```text
src/config.py
```

The configuration module provides the following functions:

| Configuration Function | Responsibility |
|---|---|
| `get_application_mode()` | Retrieve and validate the configured application mode. |
| `is_local_mode()` | Determine whether Local Mode is active. |
| `is_demo_mode()` | Determine whether Demo Mode is active. |
| `get_database_path()` | Return the database path associated with the active application mode. |
| `is_monitoring_enabled()` | Determine whether actual system monitoring is permitted. |

Centralized configuration allows the local monitoring system and the public demonstration to share application components while maintaining separate operating environments.

#### Application Mode Validation

The application supports two operating modes:

| Configuration Value | Application Behavior |
|---|---|
| `local` | Enable actual system monitoring and select the local monitoring database. |
| `demo` | Disable actual monitoring scheduler execution and select the synthetic demo database. |
| Environment variable not configured | Default to Local Mode. |
| Unsupported or empty value | Reject the configuration with a validation error. |

Application mode values are normalized by removing surrounding whitespace and converting the value to lowercase before validation.

The public deployment must explicitly configure Demo Mode because the application's default operating mode is Local Mode.

An unsupported configuration value is not silently converted into a valid operating mode.

#### Environment-Specific Configuration

| Configuration Component | Local Monitoring | Local Demo | Public Cloud |
|---|---|---|---|
| Application Mode | `local` | `demo` | `demo` |
| Configuration Method | Environment variable or default | Environment variable | Streamlit Secrets |
| Database | `data/itops360.db` | `data/itops360_demo.db` | `data/itops360_demo.db` |
| Data Source | Actual monitoring data | Synthetic data | Synthetic data |
| Monitoring Scheduler | Enabled | Disabled | Disabled |
| Automatic Demo Initialization | No | Yes | Yes |
| Local Computer Required | Yes | Yes | No |

The database paths are relative to each application's project environment.

The local demonstration database and the cloud demonstration database are separate runtime database files, even though they use the same relative path and database schema.

The public application does not synchronize its database with the developer's local environment.

#### Application Mode Protection

The public dashboard does not expose an application mode selector to visitors.

Application mode selection is controlled through the runtime environment rather than through interactive dashboard controls.

The monitoring scheduler includes a configuration-based startup guard that prevents scheduler execution when Demo Mode is active.

The Refresh Dashboard control and native theme settings do not modify the configured application mode.

The public deployment is intended to remain in Demo Mode throughout normal application execution.

#### Secrets Management and Git Exclusion

The application mode value is a runtime configuration setting rather than a confidential credential.

Streamlit Secrets provides a convenient mechanism for managing this setting independently of the application's tracked source code.

The following file may be used for optional local Streamlit runtime configuration:

```text
.streamlit/secrets.toml
```

Local Streamlit secrets files are excluded from Git tracking through the project's `.gitignore` configuration.

The repository includes the shared Streamlit appearance configuration:

```text
.streamlit/config.toml
```

The appearance configuration and secrets configuration serve different responsibilities.

| Configuration File | Purpose | Git Tracking |
|---|---|---|
| `.streamlit/config.toml` | Shared Streamlit theme and appearance configuration. | Tracked |
| `.streamlit/secrets.toml` | Optional local runtime configuration and confidential settings when required. | Excluded |
| `src/config.py` | Application mode validation and database selection logic. | Tracked |
| `.gitignore` | Exclude runtime files, local secrets, and other generated artifacts. | Tracked |

Actual passwords, access tokens, API keys, and other confidential credentials should not be committed to the public GitHub repository.

The current public demonstration does not require visitors to provide credentials to access its dashboard functionality.

#### Cloud Configuration Verification

The public deployment was previously verified against the following configuration requirements:

| Verification Requirement | Observed Result |
|---|---|
| Demo Mode explicitly configured | PASS |
| Demo Mode indicator visible | PASS |
| Synthetic monitoring dataset available | PASS |
| 720 synthetic monitoring records | PASS |
| 241 synthetic alert records | PASS |
| Four dashboard pages available | PASS |
| Application mode remains unchanged during navigation | PASS |
| Application mode remains unchanged during dashboard refresh | PASS |
| Public dashboard accessible without local application execution | PASS |

These results describe the previously completed deployment verification.

Configuration changes should be followed by application startup verification and synthetic data consistency checks.


### Automatic Demo Database Initialization

The public ITOps360 application automatically prepares its synthetic monitoring database when required by the cloud runtime environment.

The hosted application does not depend on a pre-generated SQLite database uploaded from the developer's local computer.

This initialization mechanism allows the public demonstration to operate independently while preserving the separation between actual monitoring data and synthetic demonstration data.

#### Initialization Components

| Component | Responsibility |
|---|---|
| `dashboard/app.py` | Initiate demo database preparation before loading dashboard data. |
| `src/config.py` | Validate the application mode and determine the appropriate database path. |
| `src/database/demo_data.py` | Generate, initialize, and validate the synthetic demonstration dataset. |
| `src/database/database_manager.py` | Provide database connectivity and monitoring data retrieval functions. |
| `src/database/reporting.py` | Retrieve and aggregate monitoring records for analytical reports. |
| `tests/test_demo_data.py` | Validate synthetic data generation, database initialization, and protection mechanisms. |

#### Automatic Initialization Workflow

During Demo Mode application startup, ITOps360 performs the following operations:

1. Validate the configured application mode.
2. Determine the isolated demo database path.
3. Verify that the target database does not resolve to the protected local monitoring database.
4. Prepare the required runtime database directory.
5. Establish a SQLite database connection.
6. Enable foreign key enforcement.
7. Begin an immediate SQLite transaction.
8. Create the required database tables when necessary.
9. Inspect the existing demonstration dataset.
10. Generate synthetic monitoring metrics and alert records if the database is empty.
11. Reuse an existing dataset if it satisfies initialization validation requirements.
12. Commit the successful transaction.
13. Load the available monitoring and reporting data into the interactive dashboard.

If initialization fails, the application rolls back the affected transaction and reports the initialization failure rather than continuing with an invalid demonstration dataset.

#### Synthetic Dataset Configuration

The demonstration dataset is generated using predefined configuration values.

| Dataset Configuration | Value |
|---|---:|
| Historical Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Total Monitoring Records | 720 |
| Total Alert Records | 241 |
| Random Seed | 42 |
| Healthy Monitoring Records | 576 |
| Warning Monitoring Records | 108 |
| Critical Monitoring Records | 36 |

The synthetic monitoring dataset contains hourly CPU, memory, and disk utilization records.

Alert records are generated from changes in overall system health status and are associated with their corresponding monitoring records.

The fixed random seed provides reproducible synthetic resource utilization values and status distributions.

The historical date range is determined during dataset generation and may differ when a new database is initialized at a different time or in a different runtime environment.

#### Synthetic Alert Distribution

| Alert Status | Number of Records | Percentage |
|---|---:|---:|
| Healthy / Recovery | 114 | 47.30% |
| Warning | 94 | 39.00% |
| Critical | 33 | 13.69% |
| Total | 241 | Approximately 100% |

Individual percentages are rounded independently.

The monitoring record status distribution and alert status distribution represent different measurements.

Monitoring records describe the overall system health at individual monitoring timestamps, while alert records describe transitions between system health statuses.

#### Initialization Behavior

| Database Condition | Application Behavior |
|---|---|
| Database file does not exist | Create and initialize the synthetic database. |
| Database exists without monitoring or alert records | Populate the empty demonstration database. |
| Existing dataset satisfies initialization validation | Reuse the existing records. |
| Existing dataset is incomplete or fails validation | Reject initialization without automatically overwriting existing records. |
| Initialization operation fails | Roll back the affected transaction and report the failure. |
| Target path resolves to the protected local monitoring database | Reject demo database initialization. |

The initialization process is designed to avoid unnecessary dataset regeneration and duplicate record creation during normal application startup.

#### Transaction Management

The demo database initialization process uses SQLite transaction management to maintain consistency between monitoring records and their associated alert records.

The initialization transaction begins using:

```sql
BEGIN IMMEDIATE;
```

An immediate transaction acquires a SQLite write reservation before the initialization process inspects and modifies the dataset.

This approach helps coordinate concurrent initialization attempts against the same database.

Monitoring records and associated alert records are inserted within the initialization transaction.

Successful initialization commits the transaction.

If an initialization operation fails, the transaction is rolled back to prevent partially committed synthetic datasets.

SQLite foreign key enforcement is enabled to maintain valid relationships between alert records and their associated monitoring records.

#### Idempotent Initialization

The demonstration database initializer is designed to support repeated execution without appending duplicate synthetic monitoring records or alerts to an existing validated dataset.

| Initialization Scenario | Expected Monitoring Records | Expected Alert Records |
|---|---:|---:|
| Initial successful database creation | 720 | 241 |
| Repeated initialization of a valid dataset | 720 | 241 |
| Dashboard navigation | 720 | 241 |
| Normal dashboard refresh | 720 | 241 |
| Application restart with a retained valid database | 720 | 241 |
| Successful initialization after runtime database loss | 720 | 241 |

When a valid demonstration database already exists, the initializer reuses the available records instead of regenerating the dataset.

The existing validation process checks expected record counts, required alert-to-monitoring relationships, and foreign key consistency.

These validation checks are not intended to provide exhaustive verification of every stored data value or every possible database corruption scenario.

#### Concurrent Initialization Protection

Multiple initialization attempts may occur when application sessions start or rerun within the same runtime environment.

SQLite transaction locking and dataset validation help prevent concurrent initialization attempts from independently inserting duplicate datasets.

The automated test suite includes a concurrent initialization test that verifies successful coordination between two initialization attempts against the same demonstration database.

This mechanism is designed for the project's SQLite-based demonstration environment and does not represent a distributed database coordination system.

#### Local Monitoring Database Protection

The local monitoring database and synthetic demonstration database use separate database paths:

| Database | Relative Path |
|---|---|
| Local Monitoring Database | `data/itops360.db` |
| Synthetic Demonstration Database | `data/itops360_demo.db` |

The demo database initializer checks the target database path to protect the local monitoring database from unintended synthetic data initialization.

The public cloud deployment uses its own runtime database and does not require access to the developer's local database.

Synthetic monitoring records are not merged with actual local monitoring records.

The actual monitoring scheduler remains disabled when Demo Mode is active.

#### Cloud Database Lifecycle

Streamlit Community Cloud provides an independent runtime filesystem for the hosted application.

The synthetic database may remain available across normal application reruns and certain application restarts.

However, the runtime filesystem should not be treated as guaranteed persistent storage.

Application rebuilds, redeployments, runtime replacement, or hosting platform changes may cause generated runtime files to become unavailable.

If the demonstration database is missing or empty, ITOps360 can initialize a new synthetic dataset automatically.

If an existing database fails initialization validation, the application reports the failure instead of automatically deleting or replacing the database.

The public demonstration does not require permanent storage of historical synthetic datasets.

#### Database Initialization Verification

The automatic demo database initialization mechanism is supported by automated tests and manual dashboard verification.

| Verification Area | Expected Behavior |
|---|---|
| Synthetic Monitoring Generation | Generate 720 monitoring records across 30 days. |
| Synthetic Alert Generation | Generate 241 status-transition alert records. |
| Monitoring Status Distribution | Generate the expected Healthy, Warning, and Critical record counts. |
| Database Initialization | Create the required SQLite tables and populate the synthetic dataset. |
| Database Relationships | Associate generated alert records with valid monitoring records. |
| Repeated Initialization | Reuse the existing validated dataset without duplicate insertion. |
| Concurrent Initialization | Coordinate simultaneous initialization attempts against the same database. |
| Transaction Rollback | Prevent partially committed datasets when initialization fails. |
| Local Database Protection | Reject initialization targeting the protected local monitoring database. |
| Dashboard Refresh | Preserve the expected synthetic record counts. |

The synthetic demo data test module contributes 11 automated tests to the project's complete 48-test automated test suite.

Previous local testing and public deployment verification confirmed the expected demonstration dataset and stable record counts during normal dashboard navigation and refresh operations.


### GitHub Integration and Redeployment

ITOps360 integrates GitHub version control, GitHub Actions continuous integration, and Streamlit Community Cloud deployment to support application development, automated validation, and hosted application updates.

The public application is connected to the project's GitHub repository and uses the `main` branch as its deployment source.

#### GitHub Integration Components

| Component | Configuration |
|---|---|
| Source Repository | `stevenguyen05-lab/ITOPS360` |
| Deployment Branch | `main` |
| Version Control | Git |
| Repository Hosting | GitHub |
| Continuous Integration | GitHub Actions |
| CI Workflow | `.github/workflows/python-tests.yml` |
| Automated Test Suite | 48 tests |
| Cloud Hosting | Streamlit Community Cloud |
| Application Entry Point | `dashboard/app.py` |
| Dependency Configuration | `requirements.txt` |
| Public Application | [ITOps360 Live Demo](https://itops360.streamlit.app/) |

#### Development and Release Workflow

The project follows a controlled development and release workflow:

1. Implement application or documentation changes locally.
2. Review the affected source code and configuration files.
3. Perform local regression testing when applicable.
4. Review the Git working tree and proposed changes.
5. Selectively stage the intended files.
6. Inspect the staged changes and check for formatting issues.
7. Create an approved Git commit.
8. Push the approved commit to the GitHub repository.
9. Monitor the GitHub Actions continuous integration workflow.
10. Review the Streamlit Community Cloud application update.
11. Verify the deployed dashboard and expected application behavior.
12. Confirm successful release acceptance.

This workflow is a project development practice rather than an automatically enforced release approval system.

#### Local Regression Testing

Application changes should be evaluated locally before publishing them to the deployment branch.

The complete automated test suite can be executed using:

```bash
ITOPS360_MODE=local python -m unittest discover -s tests -v
```

The current automated test suite contains 48 tests covering application configuration, alert management, database operations, synthetic data generation, SQL reporting, scheduler behavior, and visualization functionality.

Dashboard changes should also be evaluated through manual application verification when appropriate.

#### Git Change Review

Before publishing application changes, inspect the Git working tree:

```bash
git status
```

Review unstaged changes:

```bash
git diff
```

Stage only the files intended for the release.

After staging the selected files, review the staged changes:

```bash
git diff --cached
```

Check staged changes for whitespace errors:

```bash
git diff --cached --check
```

Runtime databases, database backups, application logs, virtual environments, and confidential configuration files should remain outside the tracked repository files.

Commits and repository pushes should occur only after the intended changes have been reviewed and approved.

#### Continuous Integration Workflow

The automated continuous integration workflow is defined in:

```text
.github/workflows/python-tests.yml
```

GitHub Actions provides an independent execution environment for validating the application.

The workflow supports:

- Push events targeting the `main` branch.
- Pull request events targeting the `main` branch.
- Manual workflow execution.

The workflow prepares a Python execution environment, installs the required dependencies, and executes the automated test suite.

Successful continuous integration execution provides evidence that the automated tests passed in the configured GitHub Actions environment.

It does not independently verify every interactive dashboard feature or guarantee successful cloud deployment.

#### GitHub Actions Monitoring

Continuous integration results can be reviewed through the repository's Actions interface:

[ITOps360 GitHub Actions](https://github.com/stevenguyen05-lab/ITOPS360/actions)

Developers with an installed and authenticated GitHub CLI can also inspect recent workflow executions:

```bash
gh run list --branch main --limit 1
```

After identifying the workflow run ID, monitor its execution using:

```bash
gh run watch <RUN_ID> --exit-status
```

Review the completed workflow logs using:

```bash
gh run view <RUN_ID> --log
```

Replace `<RUN_ID>` with the actual GitHub Actions workflow run identifier before executing these commands.

The GitHub CLI is optional and is not required to access or use the public ITOps360 dashboard.

#### GitHub-Connected Cloud Redeployment

Streamlit Community Cloud monitors the connected GitHub repository and supports application updates when changes are published to the configured deployment branch.

The public ITOps360 deployment uses the `main` branch as its application source.

Depending on the published changes and hosting platform behavior, an application update may involve:

- Retrieving updated repository files.
- Evaluating dependency configuration changes.
- Installing or updating required dependencies.
- Restarting or reloading the Streamlit application.
- Reusing or initializing the synthetic demonstration database.
- Presenting the updated dashboard through the existing public application URL.

The exact update behavior depends on the changed files and the hosting platform.

The public deployment does not require the developer to manually upload application source files or local monitoring databases.

#### Continuous Integration and Deployment Independence

GitHub Actions and Streamlit Community Cloud operate as separate workflows connected to the same source repository.

GitHub Actions executes automated application tests.

Streamlit Community Cloud manages hosted application updates.

The current ITOps360 configuration does not enforce successful GitHub Actions execution as an automatic prerequisite for cloud redeployment.

A repository update may trigger continuous integration and cloud application updates independently.

For this reason, local regression testing, controlled Git changes, continuous integration monitoring, and post-deployment verification remain important parts of the project's release workflow.

#### Post-Deployment Verification

After an application update, the hosted dashboard should be evaluated against the following criteria:

| Verification Area | Expected Result |
|---|---|
| Public Application Accessibility | Dashboard opens through the existing public URL. |
| Application Startup | Streamlit application initializes successfully. |
| Application Mode | Demo Mode remains active. |
| Synthetic Monitoring Records | 720 records are available. |
| Synthetic Alert Records | 241 records are available. |
| Historical Monitoring Period | 30 days of synthetic monitoring data are available. |
| Dashboard Navigation | All four dashboard pages are accessible. |
| System Overview | System health and monitoring summaries display correctly. |
| Performance Monitoring | Resource utilization charts and historical records display correctly. |
| Alerts and Events | Alert filtering, frequency analysis, and related metrics remain available. |
| SQL Reports and Analytics | Aggregated reports and analytical visualizations display correctly. |
| Native Light Theme | Dashboard components remain readable and consistent. |
| Native Dark Theme | Dashboard components remain readable and consistent. |
| Dashboard Refresh | Cached data reloads without duplicate synthetic records. |
| Database Isolation | The public application continues using its synthetic database. |
| Runtime Logs | No relevant application errors are observed during the verification period. |

Post-deployment verification complements automated testing by evaluating application behavior in the hosted runtime environment.

#### Verified Deployment History

The following application updates were successfully integrated into the GitHub repository during the cloud deployment development phase:

| Commit | Application Update | Automated Test Result |
|---|---|---|
| `c784431` | Add isolated demo mode and cloud deployment support | 48/48 PASS |
| `5eb7259` | Refactor dashboard with native Streamlit theme support | 48/48 PASS |

Associated continuous integration results:

- [Demo Mode and Cloud Deployment CI Run](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53084163875)
- [Native Streamlit Theme Refactoring CI Run](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53091421020)

The initial cloud deployment successfully launched the public application using the isolated synthetic demonstration dataset.

The subsequent native theme refactoring update was retrieved by Streamlit Community Cloud through its GitHub-connected application update mechanism.

Following the update, manual dashboard verification confirmed the expected navigation behavior, native Light and Dark themes, synthetic data consistency, and public application accessibility.

These results describe previously observed application releases and do not represent a guarantee that future changes will deploy successfully.

#### Deployment Issue Investigation

If a hosted application update fails or produces unexpected behavior:

1. Review the recently published repository changes.
2. Inspect the corresponding GitHub Actions workflow results.
3. Review Streamlit Community Cloud application logs.
4. Verify the configured deployment branch and application entry point.
5. Confirm dependency compatibility and Python runtime configuration.
6. Verify that Demo Mode remains explicitly configured.
7. Investigate database initialization errors when applicable.
8. Reproduce the issue locally using the corresponding application configuration.
9. Implement and validate the required corrective changes.
10. Publish the reviewed correction and repeat post-deployment verification.

Existing runtime databases and confidential configuration files should not be deleted or modified without investigating the underlying issue.

#### Release Management Limitations

The current project uses a GitHub-connected public demonstration deployment rather than a production-grade release management platform.

The deployment does not currently implement:

- An enforced continuous integration deployment gate.
- Separate hosted staging and production environments.
- Automated deployment rollback.
- Distributed application orchestration.
- Guaranteed hosting availability or persistent cloud database storage.

The current architecture provides a practical environment for demonstrating version control, continuous integration, application deployment, runtime configuration, and post-deployment quality assurance.


### Hosting Limitations and Data Privacy

The public ITOps360 deployment is designed as an interactive technical portfolio demonstration rather than a production-grade infrastructure monitoring service.

The hosted application demonstrates system monitoring architecture, database management, SQL analytics, automated testing, runtime configuration, and interactive dashboard development using synthetic monitoring data.

#### Hosting Availability

ITOps360 is hosted on Streamlit Community Cloud.

The hosting platform manages application execution, runtime resources, application updates, and public accessibility.

Application availability may be affected by:

- Application inactivity and sleeping behavior.
- Runtime startup and initialization delays.
- Hosting platform maintenance.
- Dependency installation or compatibility issues.
- Application restarts and redeployments.
- Hosting resource limitations.
- Network connectivity and service availability.

The public demonstration does not provide a guaranteed service-level agreement or uninterrupted 24-hour availability.

If the application enters a sleeping state, visitors may follow the on-screen instructions to wake the application.

Additional initialization time may be required before the dashboard becomes available.

#### Cloud Runtime and Resource Limitations

The public deployment uses the computing resources provided by Streamlit Community Cloud.

The current architecture is designed to support a lightweight interactive demonstration using a predefined synthetic monitoring dataset.

The hosted application is not designed to provide:

- Large-scale infrastructure monitoring.
- Distributed monitoring agent management.
- High-availability database services.
- Enterprise workload orchestration.
- Guaranteed concurrent user capacity.
- Production incident response automation.
- Continuous monitoring of external infrastructure.

Application performance may vary depending on hosting resources, concurrent application activity, and runtime conditions.

#### Runtime Database Persistence

The public application stores its synthetic monitoring dataset in a SQLite database within the cloud runtime environment.

The cloud runtime database uses the following relative path:

```text
data/itops360_demo.db
```

The runtime filesystem should not be treated as guaranteed permanent storage.

| Runtime Event | Expected Database Behavior |
|---|---|
| Dashboard navigation | Reuse available synthetic records. |
| Dashboard refresh | Reload available records without appending duplicate data. |
| Normal application rerun | Reuse the existing validated dataset. |
| Application restart | Reuse the database if it remains available and valid. |
| Application redeployment | Database availability depends on runtime behavior. |
| Runtime database loss | Automatically initialize a new synthetic dataset when required. |
| Invalid existing database | Report initialization failure without automatically overwriting existing records. |

The demonstration does not require permanent retention of previously generated synthetic datasets.

The automatic initialization mechanism allows the application to reconstruct its demonstration dataset when the runtime database is unavailable.

#### Synthetic Data Disclosure

All monitoring metrics, alert records, historical statistics, and analytical reports displayed in the public ITOps360 application are derived from synthetic demonstration data.

The public dataset contains:

| Data Component | Value |
|---|---:|
| Synthetic Monitoring Records | 720 |
| Synthetic Alert Records | 241 |
| Historical Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Dashboard Pages | 4 |

The synthetic dataset is intended to demonstrate application functionality and analytical capabilities.

The displayed values do not represent:

- Actual production infrastructure.
- Real organizational monitoring activity.
- Actual visitor computer resource utilization.
- Confidential enterprise operational information.
- Real production incidents or security events.
- Measured performance of the Streamlit Community Cloud infrastructure.

Synthetic monitoring values should not be interpreted as operational measurements or used to make real infrastructure management decisions.

#### Local and Cloud Data Isolation

ITOps360 maintains separate database configurations for actual monitoring activity and synthetic demonstration activity.

| Data Component | Local Monitoring | Public Cloud Demo |
|---|---|---|
| Application Mode | Local Mode | Demo Mode |
| Database | `data/itops360.db` | `data/itops360_demo.db` |
| CPU, Memory, and Disk Metrics | Actual system measurements | Synthetic values |
| Alert Records | Actual health status transitions | Synthetic health status transitions |
| Monitoring Scheduler | Available | Disabled |
| Local Monitoring Database Access | Available locally | Not required |
| Local Database Synchronization | Not implemented | Not implemented |

The public deployment initializes its own synthetic database and does not require the developer's local monitoring records.

The local monitoring database is not uploaded as part of the public application deployment.

The local and cloud runtime environments operate independently.

#### Visitor Data Privacy

The public ITOps360 application does not require visitors to submit personal information or monitoring credentials to explore its dashboard functionality.

The application does not install monitoring agents on visitors' computers or collect their actual CPU, memory, disk, or network utilization measurements.

Dashboard navigation, theme selection, alert filtering, and refresh operations are used to interact with the available synthetic demonstration dataset.

The application does not intentionally store visitor identities or personal information in its monitoring database.

Streamlit Community Cloud and other supporting infrastructure may independently process technical request information, operational logs, cookies, or usage information according to their own policies.

The application's synthetic data isolation should not be interpreted as a guarantee that the hosting platform performs no data collection.

#### Repository Data Protection

The public GitHub repository contains the source code, automated tests, documentation, dependency configuration, dashboard screenshots, and shared application configuration required to understand and reproduce the project.

Generated runtime files and confidential local configuration files are excluded from Git tracking.

| File or Directory | Repository Treatment |
|---|---|
| `data/itops360.db` | Excluded |
| `data/itops360_demo.db` | Excluded |
| Database backups | Excluded |
| Application logs | Excluded |
| `.venv/` | Excluded |
| `.streamlit/secrets.toml` | Excluded |
| `.streamlit/config.toml` | Tracked |
| `requirements.txt` | Tracked |
| Application source code | Tracked |
| Automated tests | Tracked |

The project's `.gitignore` configuration helps prevent unintended tracking of generated runtime files and local secrets.

Git exclusion rules do not automatically remove files that have already been committed to repository history.

Developers should review repository changes before committing and publishing files.

Actual passwords, API keys, access tokens, private monitoring records, and other confidential information should not be included in the public repository.

#### Application Security Scope

The project includes application-level mechanisms intended to protect the separation between Local Mode and Demo Mode.

These mechanisms include:

- Explicit application mode configuration.
- Application mode validation.
- Separate local and synthetic database paths.
- Local database path protection during demo initialization.
- Monitoring scheduler restrictions in Demo Mode.
- SQLite transaction management.
- Foreign key enforcement.
- Duplicate dataset prevention.
- Runtime file and secrets exclusion from Git tracking.

These mechanisms support the project's intended portfolio demonstration environment.

They do not constitute a comprehensive enterprise security architecture, independent security audit, or regulatory compliance certification.

The current project does not implement enterprise authentication, role-based access control, centralized security monitoring, or production infrastructure security management.

#### Intended Application Usage

ITOps360 is intended for:

- Technical portfolio demonstrations.
- Educational system monitoring exercises.
- Python application development.
- SQLite database management practice.
- SQL reporting and business analytics demonstrations.
- Interactive dashboard development.
- Automated testing and continuous integration practice.
- Cloud application deployment demonstrations.

The public application is not intended to replace production monitoring platforms or enterprise infrastructure management systems.

#### Alternative Local Demonstration

If the hosted application is temporarily unavailable, users can execute the demonstration locally by following the Installation and Setup instructions.

After installing the required dependencies and activating the project virtual environment, launch the local demonstration using:

```bash
ITOPS360_MODE=demo streamlit run dashboard/app.py
```

The local demonstration provides the same four dashboard pages, synthetic dataset configuration, SQL reporting capabilities, and native Light and Dark themes.

Local Demo Mode provides an alternative execution method that does not depend on the availability of Streamlit Community Cloud.

#### Hosting and Privacy Summary

| Consideration | Current Project Scope |
|---|---|
| Public Hosting | Streamlit Community Cloud |
| Application Data | Synthetic monitoring data |
| Actual Visitor Monitoring | Not implemented |
| Visitor Login Requirement | Not required for the existing public demo |
| Local Monitoring Database Upload | Not required |
| Cloud Database Persistence | Not guaranteed |
| Continuous Hosting Availability | Not guaranteed |
| Automatic Demo Database Initialization | Implemented |
| Local and Demo Database Isolation | Implemented |
| Enterprise Authentication | Not implemented |
| Independent Security Audit | Not performed |
| Production Service-Level Agreement | Not provided |
| Alternative Local Execution | Supported |

The current cloud deployment provides a publicly accessible demonstration of the project's technical capabilities while maintaining a clear distinction between synthetic demonstration data and actual local monitoring activity.
