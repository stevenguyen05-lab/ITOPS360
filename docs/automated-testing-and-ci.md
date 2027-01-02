# ITOps360 – Automated Testing and Continuous Integration

[← Back to Project README](../README.md)

---

## Automated Testing and Continuous Integration

ITOps360 includes an automated testing suite built with Python's `unittest` framework to support application reliability, data integrity, regression prevention, and long-term maintainability.

The testing architecture validates core monitoring functionality, database operations, application configuration, synthetic demo data generation, SQL reporting, automated scheduling, and data visualization.

The project currently includes **48 automated tests** across seven testing categories. These tests have successfully passed in both the local development environment and the GitHub Actions continuous integration environment.

The automated test suite has expanded from 32 to 48 tests following the introduction of isolated application operating modes and synthetic demo data support, representing a 50% increase in the number of automated test cases.

The Streamlit dashboard has also undergone separate manual verification in local and cloud environments to evaluate navigation, native theme behavior, data presentation, reporting functionality, and application usability.

### Automated Testing Architecture

The ITOps360 testing architecture separates automated application testing from manual dashboard verification and cloud deployment validation.

Automated tests focus on application logic, database integrity, configuration behavior, and regression prevention. Manual verification evaluates dashboard presentation and interactive behavior that are not fully covered by the automated test suite.

#### Testing Architecture Overview

```mermaid
flowchart TD

    A[ITOps360 Application] --> B[Automated Testing]
    A --> C[Manual Verification]

    subgraph Automated["Automated Testing Architecture"]
        B --> D[Python unittest]
        D --> E[Alert Management]
        D --> F[Application Configuration]
        D --> G[Database Management]
        D --> H[Synthetic Demo Data]
        D --> I[SQL Reporting]
        D --> J[Monitoring Scheduler]
        D --> K[Data Visualization]

        E --> L[48 Automated Tests]
        F --> L
        G --> L
        H --> L
        I --> L
        J --> L
        K --> L

        M[Mocked Dependencies] -.-> D
        N[Temporary Databases] -.-> D
        O[Controlled Test Data] -.-> D
    end

    subgraph Execution["Automated Test Execution"]
        L --> P[Local Test Execution]
        L --> Q[GitHub Actions CI]

        P --> R[Local Test Results]
        Q --> S[CI Test Results]
    end

    subgraph Manual["Manual Dashboard Verification"]
        C --> T[Local Dashboard Verification]
        C --> U[Cloud Dashboard Verification]

        T --> V[Navigation and Theme Behavior]
        U --> V

        T --> W[Data Presentation and Reporting]
        U --> W
    end

    classDef application fill:#1E293B,stroke:#64748B,color:#FFFFFF;
    classDef automated fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef isolation fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef execution fill:#DCFCE7,stroke:#16A34A,color:#14532D;
    classDef manual fill:#FEF3C7,stroke:#D97706,color:#78350F;

    class A application;
    class B,D,E,F,G,H,I,J,K,L automated;
    class M,N,O isolation;
    class P,Q,R,S execution;
    class C,T,U,V,W manual;
```

The architecture illustrates the relationship between application components, automated testing categories, test isolation techniques, execution environments, and manual dashboard verification.

The diagram represents logical testing relationships rather than a mandatory execution sequence.

#### Testing Architecture Components

| Component | Responsibility |
|---|---|
| Python unittest | Provides the automated testing framework |
| unittest.mock | Replaces selected dependencies with controlled test objects |
| Test Discovery | Discovers supported automated test cases within the tests directory |
| Temporary Databases | Isolate database-related test operations from normal application databases |
| Controlled Test Data | Provides predictable input values and expected results |
| Alert Management Tests | Validate alert generation and health status transitions |
| Application Configuration Tests | Validate operating modes and configuration behavior |
| Database Management Tests | Validate database initialization, storage, and relationships |
| Synthetic Demo Data Tests | Validate synthetic data generation and demo database initialization |
| SQL Reporting Tests | Validate reporting queries, calculations, and aggregated results |
| Monitoring Scheduler Tests | Validate automated monitoring and alert-triggering behavior |
| Data Visualization Tests | Validate chart generation and empty-data behavior |
| Local Test Execution | Supports regression testing during local development |
| GitHub Actions CI | Executes the automated test suite in a hosted CI environment |
| Manual Dashboard Verification | Evaluates interactive dashboard behavior and presentation |

#### Automated Testing Objectives

The automated testing suite is designed to support the following objectives:

- Validate alert generation and system health status transitions.
- Verify SQLite database initialization and monitoring data storage.
- Validate database relationships and foreign key constraints.
- Verify SQL reporting calculations and aggregated results.
- Test automated monitoring scheduler behavior.
- Validate data visualization and chart generation.
- Verify default and explicit application operating mode selection.
- Validate invalid application configuration handling.
- Verify monitoring scheduler protection in Demo Mode.
- Validate synthetic monitoring record generation.
- Verify synthetic health status distributions and alert transitions.
- Validate relationships between synthetic alerts and monitoring records.
- Verify demo database initialization and duplicate prevention.
- Test protection of the local monitoring database during demo initialization.
- Validate concurrent demo database initialization under tested conditions.
- Verify transaction rollback when demo database initialization fails.
- Reduce the risk of regressions when modifying existing functionality.

#### Testing Design Principles

**Dependency Isolation**

The project uses `unittest.mock` to replace selected dependencies and evaluate application behavior under controlled conditions.

Mocking helps test monitoring, logging, configuration, and scheduling behavior without requiring every external dependency or application process to execute normally.

**Database Isolation**

Database-related tests use temporary database environments and controlled database paths to reduce the risk of modifying normal monitoring records.

This approach supports testing database initialization, record storage, foreign key relationships, reporting queries, and synthetic data generation without relying on the application's normal monitoring databases.

**Controlled Test Data**

Tests use predefined inputs, controlled timestamps, expected health statuses, and predictable database records where appropriate.

Controlled test data supports repeatable assertions and helps identify unexpected changes in application behavior.

**Regression Prevention**

The existing automated tests are retained as new application capabilities are introduced.

Application configuration and synthetic demo data tests extend the original testing suite while preserving regression checks for existing monitoring, database, reporting, scheduling, and visualization functionality.

**Separation of Automated and Manual Verification**

Automated testing and manual dashboard verification serve different purposes.

Automated tests evaluate specific application behaviors and expected results. Manual verification evaluates interactive dashboard navigation, visual presentation, theme behavior, and deployment-specific functionality.

Manual verification criteria are reported separately and are not included in the automated test count.

#### Automated Test Discovery

The project uses Python's standard `unittest` discovery mechanism to identify and execute automated tests.

The active automated test suite contains 48 discovered test cases across seven testing categories.

The repository may also contain standalone test functions or supporting test files that are not collected by the current `unittest` discovery mechanism.

Therefore, the number of Python test files or functions named with the `test_` prefix does not necessarily equal the number of automated tests executed by the current testing workflow.

The documented automated test count is based on actual test execution results rather than filename or function-name counts.

#### Automated Test Suite Evolution

| Testing Milestone | Automated Tests | Description |
|---|---:|---|
| Original Automated Test Suite | 32 | Core alert management, database operations, SQL reporting, scheduling, and visualization |
| Application Configuration Testing | +5 | Operating mode selection, configuration validation, and scheduler protection |
| Synthetic Demo Data Testing | +11 | Synthetic data generation, database initialization, integrity, isolation, concurrency, and rollback |
| **Current Automated Test Suite** | **48** | **Seven automated testing categories** |

The introduction of application configuration and synthetic demo data testing increased the automated test count by 16 tests, representing a 50% increase compared with the original 32-test suite.

This increase represents growth in the number of automated test cases. It does not represent a measured increase in source code coverage.

#### Automated Testing and Manual Verification Comparison

| Verification Area | Automated Testing | Manual Verification |
|---|---|---|
| Primary Purpose | Application logic and regression testing | Interactive behavior and visual validation |
| Execution Method | Python unittest | User-driven verification |
| Database Operations | Controlled test scenarios | Application data presentation checks |
| Application Configuration | Automated configuration assertions | Visible operating mode confirmation |
| Synthetic Demo Data | Generation and database integrity assertions | Dashboard data consistency checks |
| Dashboard Navigation | Not comprehensively covered | Page navigation verification |
| Native Theme Behavior | Not comprehensively covered | Light and Dark appearance verification |
| Cloud Deployment | Not performed by the test workflow | Public application verification |
| Result Measurement | Executed test cases | Completed verification criteria |

Automated testing and manual verification complement each other but do not provide a guarantee that every possible application behavior, operating environment, or failure scenario has been tested.

### Test Suite Breakdown

The ITOps360 automated testing suite contains 48 test cases across seven testing categories.

Each category validates a specific area of application functionality, including application configuration, monitoring behavior, database integrity, synthetic data generation, SQL reporting, and data visualization.

| Test Suite | Test File | Number of Tests | Testing Focus |
|---|---|---:|---|
| Alert Management | `tests/test_alert_manager.py` | 4 | Alert generation and health status transitions |
| Application Configuration | `tests/test_config.py` | 5 | Operating modes, configuration validation, and scheduler protection |
| Database Management | `tests/test_database_manager.py` | 9 | Database initialization, storage, integrity, and relationships |
| Synthetic Demo Data | `tests/test_demo_data.py` | 11 | Synthetic data generation, initialization, isolation, concurrency, and rollback |
| SQL Reporting | `tests/test_reporting.py` | 10 | SQL queries, calculations, aggregated results, and empty database behavior |
| Monitoring Scheduler | `tests/test_scheduler.py` | 3 | Monitoring cycles, health status changes, and alert-triggering behavior |
| Data Visualization | `tests/test_visualization.py` | 6 | Chart generation and empty database behavior |
| **Total** | **Seven active test files** | **48** | **Core application functionality** |

All 48 automated tests have successfully passed in previously verified local development and GitHub Actions CI executions.

#### Automated Test Distribution

| Test Category | Number of Tests | Percentage of Test Suite |
|---|---:|---:|
| Alert Management | 4 | 8.33% |
| Application Configuration | 5 | 10.42% |
| Database Management | 9 | 18.75% |
| Synthetic Demo Data | 11 | 22.92% |
| SQL Reporting | 10 | 20.83% |
| Monitoring Scheduler | 3 | 6.25% |
| Data Visualization | 6 | 12.50% |
| **Total** | **48** | **100.00%** |

The percentages represent the distribution of automated test cases across testing categories rather than measured source code coverage.

#### Alert Management Testing

**Test file:** `tests/test_alert_manager.py`

**Number of automated tests:** 4

The alert management tests evaluate alert generation and system health status transitions under controlled conditions.

| Test Method | Testing Objective |
|---|---|
| `test_no_health_change` | Verify that unchanged health status does not generate an unnecessary alert |
| `test_warning_alert` | Validate Warning alert behavior |
| `test_critical_alert` | Validate Critical alert behavior |
| `test_recovery_alert` | Validate recovery alert behavior |

These tests help reduce the risk of incorrect alert generation, unnecessary duplicate notifications, and unexpected behavior during system health transitions.

#### Application Configuration Testing

**Test file:** `tests/test_config.py`

**Number of automated tests:** 5

Application configuration tests validate the operating mode architecture introduced to support isolated Local and Demo environments.

| Test Method | Testing Objective |
|---|---|
| `test_default_local_mode` | Verify Local Mode as the default application configuration |
| `test_explicit_local_mode` | Validate explicit Local Mode selection |
| `test_demo_mode` | Validate Demo Mode configuration |
| `test_invalid_mode` | Verify invalid operating mode handling |
| `test_demo_scheduler_protection` | Verify monitoring scheduler protection in Demo Mode |

The configuration tests support the separation of real monitoring operations from synthetic demonstration environments.

They also help verify that invalid configuration values are handled explicitly rather than silently selecting an unintended operating mode.

#### Database Management Testing

**Test file:** `tests/test_database_manager.py`

**Number of automated tests:** 9

Database management tests validate SQLite database operations, monitoring record storage, alert storage, and relationships between database tables.

| Test Method | Testing Objective |
|---|---|
| `test_database_connection` | Validate database connection creation |
| `test_foreign_keys_are_enabled` | Verify that SQLite foreign key enforcement is enabled |
| `test_initialize_database` | Validate database initialization |
| `test_initialize_database_is_idempotent` | Verify repeated database initialization behavior |
| `test_save_and_get_metrics` | Validate monitoring metric storage and retrieval |
| `test_save_and_get_alert` | Validate alert storage and retrieval |
| `test_save_alert_with_metric_id` | Verify alert relationships with monitoring records |
| `test_save_alert_with_invalid_metric_id` | Validate rejection of invalid foreign key references |
| `test_get_recent_metrics_limit` | Verify monitoring record retrieval limits |

These tests support database reliability and relational data integrity.

Database-related test operations use controlled database environments rather than relying on normal monitoring records.

#### Synthetic Demo Data Testing

**Test file:** `tests/test_demo_data.py`

**Number of automated tests:** 11

Synthetic demo data testing validates the generation, storage, initialization, and protection mechanisms used by the isolated demonstration environment.

| Test Method | Testing Objective |
|---|---|
| `test_generate_demo_metrics_count_and_distribution` | Validate synthetic record count and health status distribution |
| `test_generate_demo_metrics_timestamps_and_values` | Validate synthetic monitoring timestamps and resource values |
| `test_generate_demo_alerts_transitions` | Verify synthetic alert generation from health status transitions |
| `test_generate_demo_alerts_metric_linkage` | Validate relationships between synthetic alerts and monitoring records |
| `test_initialize_demo_database` | Verify demo database initialization |
| `test_demo_database_schema` | Validate the required demo database structure |
| `test_demo_database_integrity` | Verify stored synthetic data integrity |
| `test_duplicate_prevention` | Validate repeated initialization without duplicate records |
| `test_local_database_protection` | Verify protection of the local monitoring database during demo initialization |
| `test_concurrent_initialization` | Validate concurrent demo database initialization under controlled conditions |
| `test_transaction_rollback` | Verify transaction rollback when initialization fails |

##### Synthetic Data Generation Validation

The synthetic data generation tests evaluate predictable demonstration data using controlled generation parameters.

The demo dataset is designed to contain:

| Dataset Component | Expected Value |
|---|---:|
| Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Total Monitoring Records | 720 |
| Healthy Monitoring Records | 576 |
| Warning Monitoring Records | 108 |
| Critical Monitoring Records | 36 |
| Synthetic Alert Records | 241 |
| Random Seed | 42 |

The controlled generation process supports repeatable testing of monitoring record distributions, resource values, timestamps, alert transitions, and database relationships.

Synthetic data is generated independently of actual system monitoring records.

##### Demo Database Initialization Testing

Demo database initialization tests evaluate several important database behaviors:

- Creation of the required database structure.
- Storage of generated monitoring records.
- Storage of generated alert records.
- Relationships between alerts and monitoring metrics.
- Repeated initialization without duplicate records.
- Protection of the local monitoring database.
- Concurrent initialization under controlled test conditions.
- Transaction rollback when initialization fails.

These tests help reduce the risk of incomplete initialization, duplicate synthetic records, invalid database relationships, and unintended modifications to the local monitoring database.

##### Concurrent Initialization Testing

The concurrent initialization test evaluates two initialization attempts targeting the same temporary demo database.

The test verifies that initialization can complete without creating duplicate synthetic datasets under the tested concurrency conditions.

This provides regression protection for the implemented SQLite initialization mechanism.

It does not represent comprehensive distributed concurrency, high-load, or multi-server testing.

##### Transaction Rollback Testing

The transaction rollback test introduces a controlled failure during synthetic database initialization.

The test verifies that the failed transaction does not leave partially inserted synthetic monitoring and alert records in the tested database.

This supports atomic initialization behavior and helps protect database consistency when an initialization operation fails.

The test evaluates a specific controlled failure scenario rather than every possible database failure condition.

#### SQL Reporting Testing

**Test file:** `tests/test_reporting.py`

**Number of automated tests:** 10

SQL reporting tests validate the five primary reporting functions used by the ITOps360 analytics and dashboard components.

Each reporting function is tested with populated database records and an empty database scenario.

| Test Method | Testing Objective |
|---|---|
| `test_get_system_performance_report` | Validate aggregated system performance results |
| `test_get_system_performance_report_empty_database` | Verify performance reporting with no stored records |
| `test_get_daily_monitoring_report` | Validate daily monitoring record aggregation |
| `test_get_daily_monitoring_report_empty_database` | Verify daily monitoring reporting with no stored records |
| `test_get_alert_frequency_report` | Validate alert frequency aggregation |
| `test_get_alert_frequency_report_empty_database` | Verify alert frequency reporting with no stored alerts |
| `test_get_alert_status_report` | Validate alert status distribution reporting |
| `test_get_alert_status_report_empty_database` | Verify alert status reporting with no stored alerts |
| `test_get_daily_average_report` | Validate daily average resource utilization reporting |
| `test_get_daily_average_report_empty_database` | Verify daily average reporting with no stored records |

##### SQL Reporting Scenario Coverage

| Reporting Function | Populated Database | Empty Database |
|---|---|---|
| System Performance Report | Tested | Tested |
| Daily Monitoring Report | Tested | Tested |
| Alert Frequency Report | Tested | Tested |
| Alert Status Report | Tested | Tested |
| Daily Average Report | Tested | Tested |

Testing populated and empty database scenarios helps support accurate reporting calculations and predictable behavior when monitoring or alert records are unavailable.

#### Monitoring Scheduler Testing

**Test file:** `tests/test_scheduler.py`

**Number of automated tests:** 3

Monitoring scheduler tests validate selected automated monitoring behaviors and health status transition handling.

| Test Method | Testing Objective |
|---|---|
| `test_monitoring_detects_health_change` | Verify monitoring behavior when system health status changes |
| `test_first_cycle_does_not_check_health_change` | Validate first-cycle behavior without a previous health status |
| `test_no_alert_when_health_status_does_not_change` | Verify that unchanged health status does not trigger unnecessary alerts |

The scheduler tests use controlled dependencies to evaluate selected monitoring scenarios without requiring continuous real-time monitoring.

Demo Mode scheduler protection is tested separately within the application configuration test suite.

#### Data Visualization Testing

**Test file:** `tests/test_visualization.py`

**Number of automated tests:** 6

Data visualization tests validate the chart-generation functionality implemented through the project's Matplotlib visualization module.

The tests evaluate chart generation using controlled database records and empty database scenarios.

| Test Method | Testing Objective |
|---|---|
| `test_generate_system_usage_charts` | Validate CPU, memory, and disk usage chart generation |
| `test_generate_system_usage_charts_empty_database` | Verify system usage chart behavior without monitoring records |
| `test_generate_alert_frequency_chart` | Validate alert frequency chart generation |
| `test_generate_alert_frequency_chart_empty_database` | Verify alert frequency chart behavior without alert records |
| `test_generate_alert_status_distribution_chart` | Validate alert status distribution chart generation |
| `test_generate_alert_status_distribution_chart_empty_database` | Verify alert status distribution chart behavior without alert records |

##### Visualization Scenario Coverage

| Visualization Category | Populated Database | Empty Database |
|---|---|---|
| System Resource Usage Charts | Tested | Tested |
| Alert Frequency Chart | Tested | Tested |
| Alert Status Distribution Chart | Tested | Tested |

The automated visualization tests focus on chart-generation functionality.

They do not provide comprehensive automated visual regression testing for the interactive Streamlit dashboard or its native Light and Dark themes.

### Test Isolation and Data Protection

The ITOps360 automated testing architecture uses controlled test environments to support repeatable execution and reduce interference with normal application operations.

#### Test Isolation Techniques

| Isolation Technique | Purpose |
|---|---|
| Dependency Mocking | Replace selected dependencies with controlled test objects |
| Temporary Databases | Isolate database-related test operations |
| Controlled Database Paths | Direct database operations to designated test databases |
| Controlled Environment Variables | Evaluate application operating mode configurations |
| Fixed Test Inputs | Provide predictable application behavior and expected results |
| Controlled Timestamps | Support repeatable synthetic data and reporting tests |
| Controlled Monitoring Results | Evaluate scheduler and alert behavior |
| Controlled Failure Scenarios | Evaluate error handling and transaction rollback |

These techniques are applied where appropriate across the automated test suite.

Not every test requires every isolation technique.

#### Application Database Protection

ITOps360 separates its normal application databases from temporary database environments used during testing.

| Database Environment | Purpose |
|---|---|
| `data/itops360.db` | Actual local monitoring data |
| `data/itops360_demo.db` | Synthetic demonstration data |
| Temporary Test Databases | Controlled database testing scenarios |

Temporary database environments allow database initialization, record insertion, reporting calculations, and integrity checks to be evaluated without intentionally modifying normal application monitoring records.

The synthetic demo data test suite also includes a dedicated local database protection test.

This test evaluates the implemented protection mechanism against a controlled attempt to initialize demo data using the local monitoring database path.

#### Test Execution and Application Independence

The automated test suite does not require a continuously running monitoring scheduler, an active Streamlit dashboard, or a deployed public cloud application.

| Application Component | Required During Automated Test Execution |
|---|---|
| Python Environment | Yes |
| Installed Project Dependencies | Yes |
| Automated Test Files | Yes |
| Application Source Modules | Yes |
| Temporary Test Databases | As required |
| Running Monitoring Scheduler | No |
| Running Streamlit Dashboard | No |
| Public Streamlit Deployment | No |
| Existing Local Monitoring Records | No |
| Existing Demo Monitoring Records | No |

This separation supports automated test execution in both local development environments and hosted GitHub Actions runners.

#### Test Discovery and Repository Test Files

The repository contains Python test files and test functions that are not necessarily collected by the current `unittest` discovery mechanism.

In particular, standalone test functions in `tests/test_health_check.py` are not automatically collected by standard `unittest` discovery solely because their names begin with `test_`.

The documented automated test suite contains 48 executed test cases across seven active testing categories.

The test count is based on previously verified execution results rather than the total number of test files or function definitions in the repository.

#### Test Coverage Scope

The automated test suite provides targeted regression checks for important application behaviors.

| Application Area | Automated Testing Scope |
|---|---|
| Alert Generation | Selected health status transition scenarios |
| Application Configuration | Default, explicit, demo, and invalid operating modes |
| Database Operations | Initialization, storage, retrieval, and relationships |
| Synthetic Data Generation | Record generation, distributions, timestamps, and transitions |
| Demo Database Protection | Selected isolation and local database protection scenarios |
| Database Concurrency | Controlled concurrent initialization scenario |
| Transaction Management | Controlled rollback scenario |
| SQL Reporting | Populated and empty database scenarios |
| Monitoring Scheduler | Selected monitoring cycle and health transition scenarios |
| Static Data Visualization | Chart generation and empty database scenarios |
| Interactive Dashboard Navigation | Separate manual verification |
| Native Theme Appearance | Separate manual verification |
| Cloud Deployment Behavior | Separate deployment and manual verification |

The term test coverage in this documentation refers to the application behaviors and testing scenarios represented by the automated test suite.

No numerical statement, branch, or line coverage percentage is claimed.

The 48 automated tests provide targeted regression protection but do not guarantee that every possible application behavior, database failure, deployment condition, or operating environment has been tested.

### Local Automated Test Execution

ITOps360 supports local automated test execution through Python's standard `unittest` framework.

Local testing allows developers to validate application behavior, identify regressions, and evaluate database-related functionality before introducing changes to the GitHub repository.

The automated test suite can be executed independently of the monitoring scheduler, interactive Streamlit dashboard, and public cloud deployment.

#### Local Testing Environment

The following environment was used during the previously verified local regression testing process:

| Environment Component | Configuration |
|---|---|
| Operating System | macOS |
| Python Version | Python 3.14.7 |
| Virtual Environment | `.venv` |
| Testing Framework | Python unittest |
| Dependency Management | `requirements.txt` |
| Application Mode | Local Mode |
| Test Directory | `tests/` |
| Automated Testing Categories | 7 |
| Automated Test Cases | 48 |

The Python patch version and test execution time may differ across development environments.

#### Local Testing Prerequisites

Before executing the automated test suite, ensure that:

- The ITOps360 repository is available locally.
- The Terminal is positioned in the project root directory.
- A compatible Python 3.14 environment is available.
- The project's virtual environment is activated.
- The required project dependencies are installed.
- The application source modules and automated test files are available.

An active monitoring scheduler, running Streamlit dashboard, or public cloud deployment is not required.

#### Execute the Complete Automated Test Suite

From the project root directory, activate the existing virtual environment:

```bash
source .venv/bin/activate
```

Execute the complete automated test suite using:

```bash
ITOPS360_MODE=local python -m unittest discover -s tests -v
```

The explicit `ITOPS360_MODE=local` environment variable establishes Local Mode as the starting application configuration for the test execution process.

Individual configuration tests may temporarily override environment variables to evaluate other supported operating modes and invalid configuration scenarios.

The environment variable assignment applies to the launched Python process and does not permanently change the application's operating mode configuration.

#### Automated Test Command Explanation

| Command Component | Responsibility |
|---|---|
| `ITOPS360_MODE=local` | Explicitly establishes the initial application operating mode |
| `python` | Executes Python from the active development environment |
| `-m unittest` | Runs Python's standard unittest framework |
| `discover` | Discovers supported automated test cases |
| `-s tests` | Specifies the test discovery directory |
| `-v` | Enables verbose test execution output |

Verbose execution displays individual test names and their execution results, helping developers identify the affected testing category when a test fails.

#### Local Test Execution Workflow

```mermaid
flowchart TD

    A[Local Development Environment] --> B[Activate Virtual Environment]
    B --> C[Execute unittest Discovery]
    C --> D[Discover Automated Test Cases]
    D --> E[Prepare Controlled Test Environments]

    E --> F[Execute 48 Automated Tests]

    G[Mocked Dependencies] -.-> F
    H[Temporary Databases] -.-> F
    I[Controlled Test Data] -.-> F

    F --> J[Generate Test Results]
    J --> K{All Tests Successful?}

    K -->|Yes| L[Successful Test Execution]
    K -->|No| M[Review Failures and Errors]

    M --> N[Investigate Affected Functionality]
    N --> O[Apply Reviewed Corrections]
    O --> C

    classDef environment fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef testing fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef success fill:#DCFCE7,stroke:#16A34A,color:#14532D;
    classDef review fill:#FEF3C7,stroke:#D97706,color:#78350F;

    class A,B,C,D environment;
    class E,F,G,H,I,J,K testing;
    class L success;
    class M,N,O review;
```

The workflow represents the logical local testing process. Individual tests prepare their required fixtures, mocked dependencies, and temporary resources as appropriate.

#### Previously Verified Local Regression Testing Results

Following the Native Streamlit Theme Refactoring, the complete automated test suite was executed successfully in the local development environment.

The previously recorded test execution summary was:

```text
Ran 48 tests in 0.444s

OK
```

| Verification Metric | Recorded Result |
|---|---:|
| Executed Automated Tests | 48 |
| Successful Tests | 48 |
| Failed Tests | 0 |
| Test Errors | 0 |
| Automated Test Pass Rate | 100% |
| Recorded Execution Time | 0.444 seconds |
| Overall Execution Status | PASS |

The recorded execution time represents one previously verified local test run.

Execution time may vary depending on hardware performance, operating system behavior, Python version, installed dependencies, and available system resources.

It is not presented as a formal application performance benchmark.

#### Local Automated Test Results by Category

| Test Category | Executed Tests | Passed Tests | Result |
|---|---:|---:|---|
| Alert Management | 4 | 4 | PASS |
| Application Configuration | 5 | 5 | PASS |
| Database Management | 9 | 9 | PASS |
| Synthetic Demo Data | 11 | 11 | PASS |
| SQL Reporting | 10 | 10 | PASS |
| Monitoring Scheduler | 3 | 3 | PASS |
| Data Visualization | 6 | 6 | PASS |
| **Total** | **48** | **48** | **PASS** |

These results represent the previously verified automated regression testing execution.

They confirm that the existing automated test suite completed successfully following the native theme refactoring.

They do not independently establish comprehensive automated coverage of Streamlit appearance, dashboard navigation, or cloud deployment behavior.

#### Understanding Automated Test Results

Python's unittest framework reports individual test outcomes and an overall execution summary.

| Test Result | Meaning |
|---|---|
| `ok` | An individual test completed successfully |
| `FAIL` | A test assertion did not match the expected result |
| `ERROR` | An unexpected exception occurred during test execution |
| `skipped` | A test was intentionally skipped |
| `Ran 48 tests` | The number of test cases executed in the recorded run |
| `OK` | The test execution completed without failures or errors |
| `FAILED` | One or more test failures or errors occurred |

The overall test result should be reviewed together with the number of executed tests and any reported failures, errors, or skipped tests.

An `OK` result alone does not establish that every intended test case was discovered and executed.

#### Local Testing and Application Data Independence

The automated test suite uses controlled testing environments where appropriate and does not require existing monitoring or synthetic demonstration records.

| Application Resource | Required for Local Automated Testing |
|---|---|
| Application Source Code | Yes |
| Automated Test Files | Yes |
| Python Dependencies | Yes |
| Temporary Test Databases | As required |
| Mocked Dependencies | As required |
| Existing Local Monitoring Database | No |
| Existing Demo Database | No |
| Existing Monitoring Logs | No |
| Running Monitoring Scheduler | No |
| Running Streamlit Dashboard | No |
| Public Cloud Application | No |

Database-related tests use temporary database environments and controlled paths to evaluate application behavior without intentionally modifying normal monitoring records.

Existing application databases, monitoring logs, backups, and virtual environments should not be deleted as part of normal test execution or troubleshooting.

#### Recommended Local Regression Testing Workflow

During future application development, the following workflow is recommended:

1. Review the intended application changes.
2. Inspect the affected source modules and automated tests.
3. Implement the reviewed changes.
4. Execute the complete automated test suite.
5. Confirm that the expected number of tests was executed.
6. Review individual failures, errors, or skipped tests if present.
7. Investigate unexpected results before proceeding.
8. Repeat automated testing after reviewed corrections.
9. Review Git changes before staging.
10. Proceed with repository integration after the required verification and review.

Successful local testing provides useful regression evidence before repository integration.

It does not replace GitHub Actions CI execution, manual dashboard verification, or cloud deployment validation.

#### Local Automated Testing Troubleshooting

| Issue | Recommended Investigation |
|---|---|
| Python command is unavailable | Verify Python installation and the active development environment |
| Incorrect Python version | Check the Python version used by the virtual environment |
| Missing project dependency | Verify dependency installation against `requirements.txt` |
| Import error | Confirm execution from the project root and inspect module imports |
| No tests discovered | Verify the test directory, test class structure, and discovery compatibility |
| Unexpected test count | Review discovered test cases and recent changes to the test suite |
| Test assertion failure | Inspect the expected and actual results reported by unittest |
| Unexpected test exception | Review the traceback and affected test environment |
| Invalid application mode | Verify the initial `ITOPS360_MODE` environment variable |
| Database-related test failure | Inspect temporary database configuration and test isolation |
| Unexpected chart-generation failure | Verify visualization dependencies and controlled test inputs |

Troubleshooting should focus on identifying the underlying cause rather than deleting existing application data or modifying tests solely to produce successful results.

#### Local Testing Verification Scope

The previously recorded local regression testing results demonstrate successful execution of the 48-test automated suite under the tested development conditions.

The results provide targeted evidence for application logic, configuration behavior, database operations, synthetic data generation, SQL reporting, monitoring scheduler behavior, and static chart generation.

The local automated test results do not establish:

- Complete statement, branch, or line coverage.
- Comprehensive automated visual regression testing.
- Exhaustive operating system compatibility.
- Comprehensive database failure or concurrency coverage.
- Application performance or scalability benchmarks.
- Continuous public cloud availability.
- Complete application security validation.

These limitations are addressed through separate verification activities where appropriate.

### Continuous Integration with GitHub Actions

ITOps360 uses GitHub Actions to automatically execute its automated testing suite and provide regression testing evidence when changes are introduced to the repository.

The continuous integration workflow validates application logic, configuration behavior, database operations, synthetic demo data generation, SQL reporting, monitoring scheduler behavior, and static data visualization.

The workflow is defined in [`.github/workflows/python-tests.yml`](../.github/workflows/python-tests.yml).

The current workflow executes 48 automated tests across seven testing categories.

#### Continuous Integration Objectives

The continuous integration architecture supports the following objectives:

- Automatically execute the project's automated testing suite.
- Identify application regressions following repository changes.
- Validate application behavior in a hosted Linux environment.
- Verify dependency installation using the project's requirements file.
- Evaluate database operations using controlled test environments.
- Validate application configuration and synthetic demo data functionality.
- Provide visible automated testing results through GitHub Actions.
- Support consistent regression testing across development environments.
- Maintain an accessible history of automated workflow executions.

Continuous integration provides targeted application verification rather than comprehensive validation of every possible application behavior.

#### CI Environment

| Component | Configuration |
|---|---|
| CI Platform | GitHub Actions |
| Workflow Name | ITOps360 Automated Tests |
| Workflow File | `.github/workflows/python-tests.yml` |
| Job Name | `test` |
| Operating System | Ubuntu |
| Runner Configuration | `ubuntu-latest` |
| Python Version | Python 3.14 |
| Repository Checkout | `actions/checkout@v4` |
| Python Environment Setup | `actions/setup-python@v5` |
| Dependency Management | `requirements.txt` |
| Testing Framework | Python unittest |
| Test Discovery Directory | `tests/` |
| Target Branch | `main` |
| Repository Contents Permission | `read` |
| Automated Testing Categories | 7 |
| Automated Test Cases | 48 |

The `ubuntu-latest` runner label allows GitHub Actions to select its currently supported Ubuntu runner environment.

The exact Ubuntu release, Python patch version, and underlying runner configuration may change over time.

#### Workflow Triggers

The automated testing workflow supports three execution triggers.

| Workflow Trigger | Configuration | Purpose |
|---|---|---|
| Push | `main` branch | Execute automated tests following changes pushed to main |
| Pull Request | Targeting `main` | Evaluate proposed changes through automated testing |
| Manual Execution | `workflow_dispatch` | Allow authorized repository users to initiate the workflow manually |

These triggers support automated regression testing during repository integration and on-demand verification.

A successful workflow execution does not independently establish that branch protection rules or mandatory merge restrictions are configured.

#### Continuous Integration Architecture

```mermaid
flowchart TD

    subgraph Triggers["Workflow Triggers"]
        A[Push to main]
        B[Pull Request Targeting main]
        C[Manual Workflow Execution]
    end

    A --> D[GitHub Actions]
    B --> D
    C --> D

    subgraph Environment["Hosted CI Environment"]
        D --> E[Ubuntu Runner]
        E --> F[Check Out Repository]
        F --> G[Configure Python 3.14]
        G --> H[Upgrade pip]
        H --> I[Install Project Dependencies]
    end

    subgraph Testing["Automated Test Execution"]
        I --> J[Python unittest Discovery]
        J --> K[48 Automated Tests]

        L[Mocked Dependencies] -.-> K
        M[Temporary Databases] -.-> K
        N[Controlled Test Data] -.-> K

        K --> O[Automated Test Results]
    end

    subgraph Results["Continuous Integration Results"]
        O --> P{Workflow Successful?}

        P -->|Yes| Q[Successful Workflow]
        P -->|No| R[Failed Workflow]

        Q --> S[GitHub Actions Run History]
        R --> S

        S --> T[Workflow Status Badge]
    end

    classDef trigger fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef environment fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef testing fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef success fill:#DCFCE7,stroke:#16A34A,color:#14532D;
    classDef failure fill:#FEE2E2,stroke:#DC2626,color:#7F1D1D;
    classDef results fill:#E2E8F0,stroke:#64748B,color:#1E293B;

    class A,B,C trigger;
    class D,E,F,G,H,I environment;
    class J,K,L,M,N,O,P testing;
    class Q success;
    class R failure;
    class S,T results;
```

The diagram illustrates the logical continuous integration process from workflow initiation through automated testing and result reporting.

Workflow failures may also occur during repository checkout, Python environment setup, or dependency installation before automated test execution begins.

#### Complete GitHub Actions Workflow Configuration

The following configuration represents the implemented GitHub Actions workflow:

```yaml
name: ITOps360 Automated Tests

on:
  push:
    branches: [main]

  pull_request:
    branches: [main]

  workflow_dispatch:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.14"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          python -m pip install -r requirements.txt

      - name: Run automated tests
        run: python -m unittest discover -s tests -v
```

The workflow configuration is maintained in the repository's `.github/workflows/python-tests.yml` file.

Future workflow changes should be reflected in this documentation.

#### CI Workflow Process

The workflow contains four configured execution steps.

##### Step 1: Check Out Repository

```yaml
- name: Check out repository
  uses: actions/checkout@v4
```

The checkout action makes the repository source code, automated test files, dependency configuration, and other tracked project resources available within the hosted CI environment.

##### Step 2: Configure Python Environment

```yaml
- name: Set up Python
  uses: actions/setup-python@v5
  with:
    python-version: "3.14"
```

The Python setup action configures a Python 3.14 environment for dependency installation and automated test execution.

The workflow specifies the Python minor version rather than an exact patch version.

##### Step 3: Install Project Dependencies

```yaml
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
```

The dependency installation step upgrades pip and installs the project dependencies defined in `requirements.txt`.

The same project dependency file is used for local development and cloud deployment.

Pinned direct dependencies support consistency across execution environments, although they do not constitute a complete lock of every transitive dependency.

##### Step 4: Execute Automated Tests

```yaml
- name: Run automated tests
  run: python -m unittest discover -s tests -v
```

The final configured workflow step discovers and executes the project's automated test suite.

The verbose execution output includes individual test names and the overall test execution summary.

GitHub Actions records the command output and execution status in the workflow run history.

#### CI Automated Test Execution

The automated testing command used by GitHub Actions is:

```bash
python -m unittest discover -s tests -v
```

The current workflow does not explicitly configure the `ITOPS360_MODE` environment variable.

When the environment variable is absent, the application configuration defaults to Local Mode.

Individual configuration tests evaluate supported operating modes and invalid configuration scenarios through controlled environment settings.

The workflow does not launch a continuously running monitoring scheduler or an interactive Streamlit dashboard.

#### Local and CI Testing Comparison

| Testing Component | Local Development | GitHub Actions CI |
|---|---|---|
| Operating System | macOS | Ubuntu |
| Python Version | 3.14.7 in the verified environment | Python 3.14 |
| Python Environment | Local `.venv` | Hosted runner environment |
| Dependency Configuration | `requirements.txt` | `requirements.txt` |
| Testing Framework | Python unittest | Python unittest |
| Initial Application Mode | Explicit Local Mode | Default Local Mode when no mode is configured |
| Test Discovery Directory | `tests/` | `tests/` |
| Automated Testing Categories | 7 | 7 |
| Automated Test Cases | 48 | 48 |
| Running Monitoring Scheduler | Not required | Not required |
| Running Streamlit Dashboard | Not required | Not required |
| Existing Application Databases | Not required | Not required |
| Result Reporting | Local Terminal | GitHub Actions logs and workflow history |

Both environments execute the same automated testing suite using Python's unittest discovery mechanism.

Successful execution in these environments provides useful cross-environment regression evidence but does not establish compatibility with every operating system or Python configuration.

#### Repository Permissions

The workflow explicitly configures the following repository contents permission:

```yaml
permissions:
  contents: read
```

This configuration grants read access to repository contents through the workflow's GitHub token.

The current automated testing workflow does not require repository write permissions to execute its configured testing steps.

This supports a limited-permission CI configuration.

The permission setting is not a substitute for comprehensive repository security auditing, dependency security analysis, or review of third-party GitHub Actions.

#### Previously Verified GitHub Actions Results

Following the introduction of isolated Demo Mode and the subsequent Native Streamlit Theme Refactoring, the automated testing suite successfully completed in GitHub Actions.

| Development Milestone | Commit | Workflow Run ID | Automated Tests | Recorded Test Time | Result |
|---|---|---|---:|---:|---|
| Isolated Demo Mode and Cloud Deployment Support | `c784431` | `53084163875` | 48 | 1.000s | PASS |
| Native Streamlit Theme Refactoring | `5eb7259` | `53091421020` | 48 | 0.606s | PASS |

The recorded test execution times represent the unittest execution durations reported in the respective workflow logs.

They do not represent total workflow execution times or formal application performance benchmarks.

##### Demo Mode and Cloud Deployment Integration

- Commit: `c784431`
- Commit message: Add isolated demo mode and cloud deployment support
- Branch: `main`
- Executed automated tests: 48
- Recorded test execution time: 1.000 seconds
- Overall result: PASS

[View Demo Mode Integration CI Run](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53084163875)

##### Native Streamlit Theme Refactoring Integration

- Commit: `5eb7259`
- Commit message: Refactor dashboard with native Streamlit theme support
- Branch: `main`
- Executed automated tests: 48
- Recorded test execution time: 0.606 seconds
- Overall result: PASS

The previously recorded unittest execution summary was:

```text
Ran 48 tests in 0.606s

OK
```

[View Native Theme Refactoring CI Run](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53091421020)

#### Verified CI Test Results by Category

| Test Category | Executed Tests | Passed Tests | Result |
|---|---:|---:|---|
| Alert Management | 4 | 4 | PASS |
| Application Configuration | 5 | 5 | PASS |
| Database Management | 9 | 9 | PASS |
| Synthetic Demo Data | 11 | 11 | PASS |
| SQL Reporting | 10 | 10 | PASS |
| Monitoring Scheduler | 3 | 3 | PASS |
| Data Visualization | 6 | 6 | PASS |
| **Total** | **48** | **48** | **PASS** |

The previously verified CI execution completed with no reported test failures or errors.

The successful execution represents a 100% pass rate for the 48 executed automated tests.

The pass rate does not represent a measured source code coverage percentage.

#### GitHub Actions Workflow Monitoring

Workflow execution results can be reviewed through the GitHub repository's Actions interface.

The workflow history provides access to:

- Workflow execution status.
- Workflow trigger information.
- Associated repository commits.
- Workflow run identifiers.
- Job execution results.
- Repository checkout logs.
- Python environment setup logs.
- Dependency installation logs.
- Individual automated test results.
- Overall test execution summaries.
- Workflow failure and diagnostic information.

[View ITOps360 GitHub Actions Workflow and Test History](https://github.com/stevenguyen05-lab/ITOPS360/actions/workflows/python-tests.yml)

#### GitHub CLI Verification

The GitHub CLI can optionally be used to inspect workflow execution results from the local development environment.

GitHub CLI installation and appropriate repository access are required.

List the most recent workflow run associated with the main branch:

```bash
gh run list --branch main --limit 1
```

Watch the previously verified Native Theme Refactoring workflow run:

```bash
gh run watch 53091421020 --exit-status
```

Inspect the recorded automated test execution summary:

```bash
gh run view 53091421020 --log | grep -E 'Ran [0-9]+ tests|OK$|FAILED'
```

The recorded workflow run identifier is provided as a historical verification reference.

For future verification, use the workflow run identifier associated with the relevant repository commit.

The filtered log command provides a convenient test summary. It does not replace inspection of the complete workflow status and logs when investigating failures.

These commands inspect workflow execution information without modifying application source code or application databases.

#### GitHub Actions Status Badge

The GitHub Actions status badge at the top of this README displays the reported workflow status for the `main` branch.

The badge provides a convenient indication of the automated testing workflow status.

It should be interpreted together with the workflow execution history and associated commit information.

The badge does not independently indicate:

- Public Streamlit application availability.
- Successful cloud redeployment.
- Dashboard visual correctness.
- Comprehensive source code coverage.
- Application security certification.
- Successful execution of every possible application scenario.

#### Continuous Integration and Cloud Deployment Separation

GitHub Actions CI and Streamlit Community Cloud deployment serve different responsibilities within the ITOps360 architecture.

| Responsibility | GitHub Actions CI | Streamlit Community Cloud |
|---|---|---|
| Automated Test Execution | Yes | Not configured as part of deployment |
| Python Environment Setup | Yes | Yes |
| Project Dependency Installation | Yes | Yes |
| Temporary Test Database Operations | As required by tests | Not part of the configured test workflow |
| Public Dashboard Hosting | No | Yes |
| Synthetic Demo Database Initialization | Evaluated through automated tests | Performed during application startup |
| Native Theme Presentation | Not comprehensively tested | Presented through the running dashboard |
| Workflow Test Results | GitHub Actions logs | Not a CI result |
| Application Runtime Logs | Not a cloud runtime log | Streamlit application logs |
| Public Application Verification | Separate activity | Performed against the deployed application |

The GitHub Actions workflow does not contain a deployment job or a command that directly deploys the application to Streamlit Community Cloud.

Streamlit Community Cloud independently retrieves repository changes through its GitHub integration.

The current architecture does not implement an explicit CI-success deployment gate.

Therefore, successful automated testing and successful cloud deployment must be verified separately.

#### CI Troubleshooting

| Workflow Issue | Recommended Investigation |
|---|---|
| Workflow does not execute | Review workflow triggers, branch configuration, and repository Actions settings |
| Repository checkout fails | Inspect repository access and checkout action logs |
| Python setup fails | Review Python version availability and setup action logs |
| Dependency installation fails | Inspect dependency requirements and installation output |
| No automated tests are discovered | Review test directory structure and unittest discovery compatibility |
| Unexpected test count | Compare discovered tests with the intended automated test suite |
| Automated test assertion fails | Inspect the affected test and reported assertion results |
| Automated test raises an exception | Review the traceback and controlled test environment |
| Database-related test fails | Inspect temporary database paths, initialization, and test isolation |
| Action compatibility warning appears | Review the action version and GitHub Actions compatibility guidance |
| CI passes but the public dashboard fails | Investigate cloud deployment and application runtime logs separately |

Workflow troubleshooting should focus on identifying the underlying failure rather than bypassing automated tests or modifying expected results solely to produce a successful workflow status.

#### GitHub Actions Workflow Maintenance

Future CI maintenance should consider:

- Compatibility of repository checkout and Python setup actions.
- Supported GitHub Actions runner environments.
- Python version compatibility.
- Project dependency updates.
- Automated test discovery behavior.
- Expected automated test counts.
- Repository token permissions.
- Workflow execution triggers.
- Test isolation and temporary database protection.
- Workflow documentation accuracy.

The currently documented action versions reflect the implemented workflow configuration.

Future action version upgrades should be evaluated and verified separately before integration.

#### Continuous Integration Verification Scope

The previously verified GitHub Actions results demonstrate successful execution of the 48-test automated suite within the tested hosted CI environment.

The workflow provides targeted regression evidence for application logic, configuration behavior, database operations, synthetic data generation, SQL reporting, monitoring scheduler behavior, and static visualization.

The current continuous integration workflow does not provide:

- Comprehensive automated browser testing.
- Comprehensive Streamlit visual regression testing.
- Automated accessibility auditing.
- Measured statement, branch, or line coverage.
- Comprehensive application security scanning.
- Formal performance or scalability benchmarking.
- Exhaustive operating system compatibility testing.
- Continuous public application availability monitoring.
- Automated cloud deployment validation.
- An explicit CI-success deployment gate.

These limitations distinguish the implemented automated testing workflow from a comprehensive production-grade quality assurance and deployment pipeline.

Continuous integration remains an important component of the project's regression testing and maintainability strategy.

### Regression Testing and Verification Results

ITOps360 uses multiple verification activities to evaluate application reliability, data integrity, regression prevention, dashboard functionality, and cloud deployment behavior.

The verification strategy combines automated testing, local dashboard verification, cloud dashboard verification, database integrity checks, and deployment validation.

Each verification activity provides a different type of evidence and is reported separately.

#### Quality Assurance Architecture

```mermaid
flowchart TD

    A[ITOps360 Application Changes] --> B[Quality Assurance Activities]

    subgraph Automated["Automated Regression Testing"]
        B --> C[48 Automated Tests]
        C --> D[Local Test Execution]
        C --> E[GitHub Actions CI]

        D --> F[Local Results: 48 of 48]
        E --> G[CI Results: 48 of 48]
    end

    subgraph Manual["Manual Dashboard Verification"]
        B --> H[Local Dashboard Verification]
        B --> I[Cloud Dashboard Verification]

        H --> J[138 Verification Criteria]
        I --> K[138 Verification Criteria]

        J --> L[276 Completed Manual Criteria]
        K --> L
    end

    subgraph Deployment["Deployment and Data Validation"]
        B --> M[Database Integrity Checks]
        B --> N[Demo Data Consistency]
        B --> O[Cloud Deployment Verification]
        B --> P[Public Application Access]
    end

    F --> Q[Combined Verification Evidence]
    G --> Q
    L --> Q
    M --> Q
    N --> Q
    O --> Q
    P --> Q

    Q --> R[Documented Verification Scope]
    Q --> S[Documented Verification Limitations]

    classDef application fill:#1E293B,stroke:#64748B,color:#FFFFFF;
    classDef automated fill:#DBEAFE,stroke:#2563EB,color:#1E3A8A;
    classDef manual fill:#EDE9FE,stroke:#7C3AED,color:#4C1D95;
    classDef deployment fill:#FEF3C7,stroke:#D97706,color:#78350F;
    classDef results fill:#DCFCE7,stroke:#16A34A,color:#14532D;
    classDef scope fill:#E2E8F0,stroke:#64748B,color:#1E293B;

    class A,B application;
    class C,D,E automated;
    class H,I,J,K manual;
    class M,N,O,P deployment;
    class F,G,L,Q results;
    class R,S scope;
```

The architecture illustrates the relationship between automated testing, manual verification, deployment validation, and documented verification evidence.

It represents complementary verification activities rather than a fully automated quality assurance pipeline.

#### Regression Testing Objectives

Regression testing is performed to reduce the risk of unintended changes to existing application functionality when introducing new capabilities or refactoring application components.

The regression testing strategy supports the following objectives:

- Preserve existing monitoring functionality.
- Preserve alert generation and health status transition behavior.
- Preserve database initialization and storage operations.
- Preserve SQLite foreign key relationships.
- Preserve SQL reporting calculations and aggregated results.
- Preserve monitoring scheduler behavior.
- Preserve static chart-generation functionality.
- Preserve Local and Demo operating mode separation.
- Preserve synthetic data generation and database initialization.
- Preserve demo database duplicate prevention.
- Preserve local database protection mechanisms.
- Preserve dashboard navigation and reporting functionality.
- Preserve native Light and Dark theme compatibility.
- Identify unexpected application behavior following repository changes.

Automated and manual verification activities are selected according to the functionality affected by each development milestone.

#### Regression Testing Milestones

| Development Milestone | Verification Focus |
|---|---|
| Core Application Development | Monitoring, alert management, database operations, reporting, and visualization |
| Initial Streamlit Dashboard | Dashboard functionality, data presentation, and navigation |
| Isolated Demo Mode | Operating mode configuration, synthetic data generation, database isolation, and initialization |
| Cloud Deployment | Public application startup, synthetic data availability, and dashboard accessibility |
| Native Theme Refactoring | Shared styling, native theme behavior, dashboard consistency, and regression prevention |

The automated test suite expanded from 32 to 48 tests during the introduction of isolated Demo Mode and synthetic data functionality.

The subsequent native theme refactoring retained the 48-test automated suite and included separate local and cloud manual verification.

#### Automated Regression Testing Results

The complete 48-test automated suite was successfully executed following the Native Streamlit Theme Refactoring.

| Execution Environment | Executed Tests | Passed Tests | Failures | Errors | Recorded Test Time | Result |
|---|---:|---:|---:|---:|---:|---|
| Local Development | 48 | 48 | 0 | 0 | 0.444s | PASS |
| GitHub Actions CI | 48 | 48 | 0 | 0 | 0.606s | PASS |

The recorded results represent two successful executions of the same 48-test automated suite in different environments.

They do not represent 96 unique automated test cases.

The execution times represent previously observed unittest durations and are not formal application performance benchmarks.

The corresponding GitHub Actions verification record is available at:

[Native Theme Refactoring Automated Test Results](https://github.com/stevenguyen05-lab/ITOPS360/actions/runs/53091421020)

#### Manual Dashboard Verification

Manual dashboard verification was performed separately from the automated testing suite.

The verification process evaluated dashboard behavior in both the local development environment and the deployed Streamlit Community Cloud environment.

The verification activities included:

- Dashboard page availability.
- System Overview presentation.
- Performance Monitoring functionality.
- Alerts and Events presentation.
- SQL Reports and Analytics functionality.
- Native Light theme appearance.
- Native Dark theme appearance.
- Theme-aware charts and tables.
- Metric card readability.
- Health status presentation.
- Navigation between dashboard pages.
- Theme consistency during navigation.
- Dashboard data consistency.
- Final application acceptance criteria.

Manual verification provides evidence of observed application behavior under the tested conditions.

It does not represent automated browser testing or comprehensive visual regression testing.

#### Local Manual Verification Results

Following the Native Streamlit Theme Refactoring, the local dashboard was evaluated using the defined manual verification checklist.

| Verification Category | Light Theme | Dark Theme | Total Completed |
|---|---:|---:|---:|
| System Overview | 14 | 14 | 28 |
| Performance Monitoring | 14 | 14 | 28 |
| Alerts & Events | 14 | 14 | 28 |
| SQL Reports & Analytics | 16 | 16 | 32 |
| **Dashboard Page Verification** | **58** | **58** | **116** |

Additional local verification activities included:

| Additional Verification Category | Completed Criteria |
|---|---:|
| Theme Switching and Navigation | 12 |
| Final Acceptance Verification | 10 |
| **Total Additional Criteria** | **22** |

The complete local manual verification process recorded 138 completed criteria out of 138 defined criteria.

#### Cloud Manual Verification Results

Following the cloud application update associated with the native theme refactoring, the deployed dashboard was evaluated using the corresponding manual verification checklist.

| Verification Category | Light Theme | Dark Theme | Total Completed |
|---|---:|---:|---:|
| System Overview | 14 | 14 | 28 |
| Performance Monitoring | 14 | 14 | 28 |
| Alerts & Events | 14 | 14 | 28 |
| SQL Reports & Analytics | 16 | 16 | 32 |
| **Dashboard Page Verification** | **58** | **58** | **116** |

Additional cloud verification activities included:

| Additional Verification Category | Completed Criteria |
|---|---:|
| Theme Switching and Navigation | 12 |
| Final Acceptance Verification | 10 |
| **Total Additional Criteria** | **22** |

The complete cloud manual verification process recorded 138 completed criteria out of 138 defined criteria.

These results describe the observed deployed application behavior during the verification period.

They do not establish continuous availability or identical behavior across all browsers, devices, and future hosting environments.

#### Combined Manual Verification Results

| Verification Category | Local Environment | Cloud Environment | Combined Completed Criteria |
|---|---:|---:|---:|
| System Overview | 28 | 28 | 56 |
| Performance Monitoring | 28 | 28 | 56 |
| Alerts & Events | 28 | 28 | 56 |
| SQL Reports & Analytics | 32 | 32 | 64 |
| Theme Switching and Navigation | 12 | 12 | 24 |
| Final Acceptance Verification | 10 | 10 | 20 |
| **Total** | **138** | **138** | **276** |

The combined manual verification results consist of:

- 232 dashboard page verification criteria.
- 24 theme switching and navigation verification criteria.
- 20 final acceptance verification criteria.

The local and cloud verification processes recorded successful completion of all 276 combined checklist criteria.

The combined total represents completed verification instances across two environments rather than 276 unique automated tests.

Some verification criteria evaluate equivalent functionality in different environments or appearance modes.

#### Synthetic Demo Data Verification

The demonstration environment was evaluated separately to confirm the expected synthetic dataset structure and dashboard data consistency.

| Verification Component | Previously Verified Result |
|---|---:|
| Monitoring Period | 30 days |
| Monitoring Records per Day | 24 |
| Total Synthetic Monitoring Records | 720 |
| Healthy Monitoring Records | 576 |
| Warning Monitoring Records | 108 |
| Critical Monitoring Records | 36 |
| Total Synthetic Alert Records | 241 |
| Healthy / Recovery Alerts | 114 |
| Warning Alerts | 94 |
| Critical Alerts | 33 |

The synthetic monitoring record distribution describes the health status of generated monitoring records.

The synthetic alert distribution describes generated health status transition events.

These distributions represent different application concepts and should not be interpreted as equivalent measurements.

The verified demonstration dataset also produced the following aggregated performance results:

| Resource | Average Utilization | Maximum Utilization |
|---|---:|---:|
| CPU | 48.73% | 99.78% |
| Memory | 58.76% | 99.59% |
| Disk | 51.84% | 99.21% |

These values represent synthetic demonstration data rather than actual system performance measurements.

The synthetic monitoring dates depend on the database initialization date, while the controlled generation parameters support reproducible demonstration characteristics.

#### Database Integrity and Protection Verification

Database-related verification activities evaluated the implemented data storage, initialization, and protection mechanisms.

| Verification Area | Verification Method |
|---|---|
| SQLite Database Initialization | Automated tests and controlled initialization checks |
| Foreign Key Enforcement | Automated database tests |
| Monitoring Record Storage | Automated database tests |
| Alert Record Relationships | Automated database and synthetic data tests |
| Synthetic Database Integrity | Automated tests and SQLite integrity checks |
| Duplicate Prevention | Automated repeated initialization tests |
| Concurrent Initialization | Controlled concurrent initialization test |
| Transaction Rollback | Controlled failure scenario |
| Local Database Protection | Automated protection test and local verification |
| Demo Data Consistency | Database inspection and dashboard verification |
| Dashboard Refresh Behavior | Manual data consistency verification |

Previously completed demo database checks confirmed the expected synthetic record counts, successful SQLite integrity verification, and no reported foreign key violations in the inspected database.

The local monitoring database was also checked during demo initialization verification to confirm that its recorded file checksum remained unchanged under the tested conditions.

These results provide targeted evidence for the implemented database protection mechanisms.

They do not establish comprehensive protection against every possible filesystem, database corruption, concurrency, or external modification scenario.

#### Native Theme Refactoring Regression Verification

The native theme refactoring replaced the previous custom appearance selection mechanism with Streamlit's native theme configuration and shared dashboard styling utilities.

Regression verification evaluated the preservation of existing application functionality following this architectural change.

| Application Component | Verification Evidence |
|---|---|
| Alert Management | Automated regression testing |
| Application Configuration | Automated regression testing |
| Database Management | Automated regression testing |
| Synthetic Demo Data | Automated regression testing |
| SQL Reporting | Automated regression testing and dashboard verification |
| Monitoring Scheduler | Automated regression testing |
| Static Data Visualization | Automated regression testing |
| Dashboard Navigation | Local and cloud manual verification |
| Native Light Theme | Local and cloud manual verification |
| Native Dark Theme | Local and cloud manual verification |
| Dashboard Data Presentation | Local and cloud manual verification |
| Theme-Aware Charts and Tables | Local and cloud manual verification |
| Application Mode Separation | Automated and manual verification |
| Synthetic Data Consistency | Database and dashboard verification |

The automated regression testing suite completed successfully in both local and GitHub Actions environments.

The defined manual dashboard verification criteria were also completed successfully in local and cloud environments.

Together, these activities provide evidence that the tested application functionality was preserved following the native theme refactoring.

#### Cloud Deployment Verification

Cloud deployment verification was performed independently of GitHub Actions automated testing.

The verification process evaluated:

- Application startup.
- Public dashboard accessibility.
- Demo Mode configuration.
- Synthetic database initialization or reuse.
- Expected synthetic monitoring and alert record counts.
- Availability of all four dashboard pages.
- Dashboard navigation.
- Native Light and Dark theme behavior.
- Dashboard reporting functionality.
- Available application runtime logs.

The public application was previously verified through a browser session without requiring access to the local development computer or a GitHub login.

Public application access is available at:

[ITOps360 Live Demo](https://itops360.streamlit.app/)

The observed cloud update logs indicated that Streamlit Community Cloud retrieved repository changes and restarted the application successfully.

The available deployment logs did not explicitly identify the deployed commit hash.

The available log excerpt also ended at the application update confirmation and did not include additional post-update runtime log entries.

Consequently, cloud verification is based on the observed deployment activity and subsequent manual application verification rather than independent commit-level deployment attestation or continuous runtime log monitoring.

#### Quality Assurance Evidence Summary

| Verification Activity | Recorded Result | Evidence Type |
|---|---|---|
| Local Automated Regression Testing | 48/48 passed | Automated test execution |
| GitHub Actions CI | 48/48 passed | Automated test execution |
| Local Manual Theme Verification | 138/138 completed | Manual verification checklist |
| Cloud Manual Theme Verification | 138/138 completed | Manual verification checklist |
| Combined Manual Theme Verification | 276/276 completed | Combined verification instances |
| Synthetic Monitoring Dataset | 720 records | Database and dashboard verification |
| Synthetic Alert Dataset | 241 records | Database and dashboard verification |
| SQLite Integrity | Successful in inspected databases | Database integrity checks |
| Foreign Key Integrity | No reported violations in inspected demo database | Database integrity checks |
| Public Dashboard Accessibility | Previously verified | Manual cloud verification |
| Native Theme Functionality | Previously verified | Local and cloud manual verification |

The results represent previously completed verification activities.

Automated test counts, manual checklist criteria, database record counts, and deployment observations are different measurement types.

They should not be combined into a single automated test count or interpreted as a comprehensive application quality score.

### Verification Scope and Limitations

The ITOps360 verification strategy provides targeted evidence for the implemented application functionality and previously tested development and deployment conditions.

The project does not claim exhaustive application testing, production-grade certification, or complete verification of every possible operating scenario.

#### Verification Scope

| Verification Area | Implemented Verification |
|---|---|
| Core Application Logic | Automated regression tests |
| Application Operating Modes | Automated configuration tests |
| SQLite Database Operations | Automated database tests |
| Synthetic Data Generation | Automated synthetic data tests |
| Database Initialization Protection | Controlled automated tests |
| SQL Reporting | Automated tests and manual dashboard verification |
| Monitoring Scheduler | Controlled automated tests |
| Static Chart Generation | Automated visualization tests |
| Interactive Dashboard Navigation | Manual verification |
| Native Theme Appearance | Manual verification |
| Public Cloud Application | Deployment and manual verification |

#### Automated Testing Limitations

The automated testing suite contains 48 discovered and previously executed test cases.

The suite does not currently establish:

- Complete statement, branch, or line coverage.
- Exhaustive testing of every source module.
- Comprehensive testing of all possible input combinations.
- Exhaustive database failure scenario coverage.
- Comprehensive distributed concurrency testing.
- Comprehensive automated browser testing.
- Automated visual regression testing.
- Automated accessibility auditing.
- Comprehensive security vulnerability testing.
- Formal performance and scalability benchmarking.

A successful automated test execution indicates that the executed tests completed successfully under the tested conditions.

It does not establish that untested application behaviors are free from defects.

#### Manual Verification Limitations

Manual dashboard verification evaluates application behavior through defined verification criteria and observed application interactions.

The completed manual verification results do not establish:

- Exhaustive browser compatibility.
- Exhaustive device or screen-size compatibility.
- Automated pixel-level visual comparison.
- Comprehensive accessibility compliance.
- Identical appearance across every Streamlit version.
- Persistent theme selection across every browser session or device.
- Continuous verification after future application updates.

Manual verification results reflect the application behavior observed during the recorded verification activities.

#### Database Verification Limitations

Database-related automated tests and manual checks evaluate selected initialization, storage, integrity, and protection scenarios.

The implemented verification does not establish:

- Protection against every possible database corruption scenario.
- Comprehensive filesystem failure recovery.
- Distributed database availability.
- High-volume concurrent database access.
- Multi-server transaction coordination.
- Enterprise backup and disaster recovery guarantees.
- Durable cloud filesystem persistence.

The demonstration database is designed for synthetic portfolio data and is not intended to provide enterprise-grade persistent data storage.

#### Continuous Integration Limitations

The GitHub Actions workflow executes the project's automated test suite in a hosted Ubuntu environment using Python 3.14.

The current workflow does not include comprehensive security scanning, numerical code coverage measurement, automated browser testing, or cloud deployment validation.

The workflow also does not implement an explicit CI-success deployment gate for Streamlit Community Cloud.

Successful CI execution and successful public application deployment must therefore be verified independently.

#### Cloud Deployment Limitations

The public demonstration application is hosted using Streamlit Community Cloud.

Cloud verification does not establish:

- Continuous public application availability.
- Guaranteed application response times.
- Unlimited hosting resources.
- Permanent cloud filesystem storage.
- Automatic deployment rollback.
- Comprehensive production monitoring.
- Enterprise service-level guarantees.

The public application may become temporarily unavailable, require a startup period, or behave differently following platform updates.

#### Verification Results Interpretation

| Reported Metric | Meaning | Does Not Establish |
|---|---|---|
| 48 Automated Tests | Number of executed automated test cases | Complete source code coverage |
| 100% Automated Test Pass Rate | All tests passed in the recorded execution | Absence of defects |
| 50% Test Count Growth | Increase from 32 to 48 automated tests | A 50% increase in measured code coverage |
| 276 Manual Verification Criteria | Completed checklist instances across local and cloud environments | 276 unique automated tests |
| 0.444s Local Test Time | Previously recorded unittest execution duration | Application performance benchmark |
| 0.606s CI Test Time | Previously recorded CI unittest execution duration | Total CI workflow duration |
| 720 Synthetic Monitoring Records | Generated demonstration dataset size | Actual system monitoring activity |
| 241 Synthetic Alert Records | Generated demonstration alert count | Actual operational incidents |
| Successful Cloud Verification | Observed deployed application functionality | Continuous availability guarantee |

#### Future Quality Assurance Improvements

Potential future verification improvements include:

- Expand automated tests for additional application modules and edge cases.
- Evaluate conversion of standalone test functions into unittest-compatible test cases.
- Introduce numerical source code coverage measurement.
- Expand automated Streamlit application testing and introduce automated browser-based testing.
- Introduce automated visual regression testing.
- Evaluate accessibility and responsive layout behavior.
- Expand database failure and concurrency testing.
- Introduce dependency and application security scanning.
- Evaluate performance and scalability under controlled workloads.
- Review GitHub Actions compatibility and action versions.
- Evaluate deployment validation and rollback mechanisms.
- Introduce application availability monitoring where appropriate.

These improvements represent potential future development opportunities rather than currently implemented verification capabilities.

#### Quality Assurance Conclusion

ITOps360 combines automated regression testing, controlled database testing, manual dashboard verification, and cloud deployment validation to support application reliability and maintainability.

The previously verified results include successful execution of the 48-test automated suite in both local and GitHub Actions environments, completion of the defined local and cloud manual theme verification criteria, and successful verification of the synthetic demonstration environment.

The documented results provide evidence for the application's tested functionality while maintaining a clear distinction between implemented verification capabilities, observed results, and future quality assurance opportunities.
