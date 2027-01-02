# ITOps360 – Development Roadmap and Project Status

[← Back to Project README](../README.md)

---

## Development Roadmap

ITOps360 was developed through seven incremental phases, progressing from basic system resource monitoring to an interactive, cloud-deployed IT operations monitoring and analytics application.

Each phase introduced additional technical capabilities while building upon the existing project architecture.

| Phase | Description | Key Deliverables | Status |
|---|---|---|---|
| Phase 1 | Initial System Monitoring | Python-based system resource collection | Completed |
| Phase 2 | Logging and Error Handling | Application logging, exception handling, and diagnostic information | Completed |
| Phase 3 | Advanced System Monitoring and Health Checks | Modular resource monitoring and system health classification | Completed |
| Phase 4 | Automated Monitoring and Alerts | Scheduled monitoring, health transition detection, and alert management | Completed |
| Phase 5 | Database Integration, SQL Reporting, and Visualization | SQLite persistence, relational database integration, SQL analytics, and Matplotlib charts | Completed |
| Phase 6 | Interactive Dashboard, Continuous Integration, Documentation, and Portfolio Preparation | Multipage Streamlit dashboard, automated testing, GitHub Actions, and technical documentation | Completed |
| Phase 7 | Demo Mode, Cloud Deployment, and Portfolio Finalization | Isolated operating modes, synthetic data generation, public deployment, native themes, and expanded documentation | Completed |

### Phase 1 Milestones — Initial System Monitoring

- [x] Establish the initial Python project structure.
- [x] Implement system information collection.
- [x] Collect CPU utilization metrics.
- [x] Collect memory utilization metrics.
- [x] Collect disk utilization metrics.
- [x] Collect network activity information.
- [x] Establish the foundation for modular system monitoring.

### Phase 2 Milestones — Logging and Error Handling

- [x] Implement centralized application logging.
- [x] Configure console and file-based logging.
- [x] Record monitoring activity and diagnostic information.
- [x] Introduce exception handling for monitoring operations.
- [x] Improve application troubleshooting and maintainability.

### Phase 3 Milestones — Advanced Monitoring and Health Checks

- [x] Develop dedicated CPU monitoring functionality.
- [x] Develop dedicated memory monitoring functionality.
- [x] Develop dedicated disk monitoring functionality.
- [x] Develop dedicated network monitoring functionality.
- [x] Implement resource utilization thresholds.
- [x] Implement Healthy, Warning, and Critical status classification.
- [x] Implement overall system health assessment.
- [x] Integrate modular monitoring components.

### Phase 4 Milestones — Automated Monitoring and Alerts

- [x] Implement the automated monitoring scheduler.
- [x] Configure periodic system monitoring.
- [x] Implement system health transition detection.
- [x] Implement Warning and Critical alert handling.
- [x] Implement recovery event handling.
- [x] Prevent repeated alerts when the system health status remains unchanged.
- [x] Integrate monitoring, logging, health assessment, and alert management.

### Phase 5 Milestones — Database Integration, SQL Reporting, and Visualization

- [x] Implement SQLite database integration.
- [x] Create system monitoring and alert database tables.
- [x] Implement persistent monitoring record storage.
- [x] Implement persistent alert history storage.
- [x] Establish foreign key relationships between alerts and monitoring records.
- [x] Implement historical monitoring data retrieval.
- [x] Develop SQL-based system performance reports.
- [x] Develop daily monitoring and resource utilization reports.
- [x] Develop alert frequency and status distribution reports.
- [x] Implement CPU, memory, and disk utilization visualizations.
- [x] Implement alert frequency and status distribution visualizations.
- [x] Generate five Matplotlib charts.
- [x] Establish automated testing for database, reporting, and visualization functionality.

### Phase 6 Milestones — Interactive Dashboard and Continuous Integration

- [x] Develop an interactive multipage Streamlit dashboard.
- [x] Implement the System Overview page.
- [x] Implement the Performance Monitoring page.
- [x] Implement the Alerts & Events page.
- [x] Implement the SQL Reports & Analytics page.
- [x] Implement custom multipage dashboard navigation.
- [x] Implement the initial shared Dark and Light appearance modes.
- [x] Integrate SQLite monitoring data and SQL reporting functions.
- [x] Implement dashboard data caching and refresh functionality.
- [x] Establish an automated test suite containing 32 tests.
- [x] Configure continuous integration using GitHub Actions.
- [x] Create a centralized dependency management file.
- [x] Capture and document the initial dashboard screenshots.
- [x] Add the GitHub Actions status badge and CI documentation.
- [x] Complete the initial portfolio documentation review.

The Phase 6 dashboard, testing, and appearance implementations established the foundation for the public demonstration environment introduced in Phase 7.

Subsequent improvements to operating modes, automated testing, cloud deployment, native theme architecture, and portfolio documentation are documented in the following phase.


### Phase 7 Milestones — Demo Mode, Cloud Deployment, and Portfolio Finalization

Phase 7 extends ITOps360 beyond its original local monitoring environment by introducing isolated operating modes, reproducible synthetic monitoring data, public cloud deployment, native Streamlit themes, expanded automated testing, and comprehensive portfolio documentation.

The objective of this phase is to provide an accessible demonstration of the project's technical capabilities without exposing personal monitoring data or requiring visitors to install the application locally.

#### Phase 7.1 — Demo Mode Architecture

- [x] Define the requirements for a publicly accessible demonstration environment.
- [x] Design isolated Local Mode and Demo Mode operating environments.
- [x] Establish separate database paths for local and synthetic monitoring data.
- [x] Design a shared database schema and reporting architecture.
- [x] Establish safeguards against unintended modification of the local monitoring database.
- [x] Preserve compatibility with existing monitoring, reporting, and visualization functionality.

#### Phase 7.2 — Synthetic Data Generation

- [x] Implement a dedicated synthetic monitoring data generation module.
- [x] Establish reproducible data generation using a fixed random seed.
- [x] Generate 720 synthetic monitoring records.
- [x] Generate 30 days of historical monitoring data.
- [x] Generate 24 hourly monitoring records per day.
- [x] Generate Healthy, Warning, and Critical system health classifications.
- [x] Generate alert records based on system health transitions.
- [x] Establish relationships between synthetic alert records and monitoring records.
- [x] Implement transactional demo database initialization.
- [x] Implement duplicate prevention and database reuse.
- [x] Implement transaction rollback for initialization failures.
- [x] Implement automated testing for synthetic data generation and database initialization.

##### Synthetic Monitoring Dataset

| System Health Status | Monitoring Records | Percentage |
|---|---:|---:|
| Healthy | 576 | 80% |
| Warning | 108 | 15% |
| Critical | 36 | 5% |
| **Total** | **720** | **100%** |

##### Synthetic Alert Dataset

| Alert Status | Alert Records |
|---|---:|
| Healthy Recovery | 114 |
| Warning | 94 |
| Critical | 33 |
| **Total** | **241** |

The monitoring dataset represents synthetic system resource observations. Alert records represent transitions between system health classifications rather than individual monitoring observations.

#### Phase 7.3 — Operating Mode Integration

- [x] Implement centralized application mode configuration.
- [x] Introduce the ITOPS360_MODE environment variable.
- [x] Preserve Local Mode as the default operating mode.
- [x] Implement mode-specific database selection.
- [x] Integrate automatic demo database initialization into the dashboard.
- [x] Implement visible Local Mode and Demo Mode indicators.
- [x] Prevent the monitoring scheduler from starting in Demo Mode.
- [x] Preserve existing SQL reporting functionality across both operating modes.
- [x] Preserve dashboard navigation and refresh functionality.
- [x] Implement error handling for application configuration and initialization failures.
- [x] Verify that demo initialization does not modify the existing local monitoring database.

#### Phase 7.4 — Automated Testing and Regression Verification

- [x] Expand the automated test suite from 32 to 48 tests.
- [x] Add five application configuration tests.
- [x] Add eleven synthetic data and demo database tests.
- [x] Verify operating mode selection and validation.
- [x] Verify scheduler protection in Demo Mode.
- [x] Verify synthetic monitoring record counts and distributions.
- [x] Verify synthetic alert generation and monitoring record relationships.
- [x] Verify database initialization and duplicate prevention.
- [x] Verify local database protection.
- [x] Verify concurrent demo database initialization under controlled test conditions.
- [x] Verify transaction rollback behavior.
- [x] Perform regression testing for existing monitoring, alert, database, reporting, and visualization functionality.

##### Automated Test Suite Evolution

| Test Category | Phase 6 | Phase 7 |
|---|---:|---:|
| Alert Management | 4 | 4 |
| Application Configuration | 0 | 5 |
| Database Management | 9 | 9 |
| Synthetic Demo Data | 0 | 11 |
| SQL Reporting | 10 | 10 |
| Monitoring Scheduler | 3 | 3 |
| Data Visualization | 6 | 6 |
| **Total** | **32** | **48** |

Phase 7 introduced 16 additional automated tests, representing a 50% increase in the number of tests executed by the standard unittest discovery command.

This increase represents test suite expansion rather than a measured increase in code coverage.

#### Phase 7.5 — GitHub Integration and Continuous Integration

- [x] Review source code changes before integration.
- [x] Verify Python syntax for modified application modules.
- [x] Verify automated test execution in the local development environment.
- [x] Protect local databases, runtime logs, virtual environments, and application secrets through Git ignore rules.
- [x] Integrate Demo Mode functionality into the main GitHub branch.
- [x] Verify GitHub Actions workflow execution.
- [x] Confirm successful execution of the expanded 48-test suite in the CI environment.
- [x] Preserve centralized dependency management and reproducible installation instructions.

#### Phase 7.6 — Streamlit Community Cloud Deployment

- [x] Configure the GitHub repository for Streamlit Community Cloud deployment.
- [x] Configure the dashboard application entry point.
- [x] Configure the Python runtime environment.
- [x] Configure cloud application dependencies.
- [x] Configure Demo Mode through Streamlit Secrets.
- [x] Deploy the interactive dashboard to a public URL.
- [x] Verify automatic synthetic database initialization in the cloud environment.
- [x] Verify public dashboard access without requiring local application installation.
- [x] Verify access to all four interactive dashboard pages.
- [x] Review cloud application startup and deployment logs.

##### Public Deployment Information

| Deployment Component | Configuration |
|---|---|
| Hosting Platform | Streamlit Community Cloud |
| Source Repository | stevenguyen05-lab/ITOPS360 |
| Deployment Branch | main |
| Application Entry Point | dashboard/app.py |
| Application Operating Mode | Demo Mode |
| Monitoring Data Source | Synthetic Demo Database |
| Dashboard Pages | 4 |
| Public Access | Available |

**Public Live Demo:** [https://itops360.streamlit.app/](https://itops360.streamlit.app/)

The public demonstration environment is designed for portfolio evaluation, technical exploration, and educational use.

It does not perform live resource monitoring of visitors' computers or expose the project's local monitoring database.

#### Phase 7.7 — Public Dashboard Verification and Native Theme Improvements

- [x] Verify System Overview functionality.
- [x] Verify Performance Monitoring functionality.
- [x] Verify Alerts & Events functionality.
- [x] Verify SQL Reports & Analytics functionality.
- [x] Verify synthetic dataset consistency across dashboard pages.
- [x] Verify dashboard navigation and refresh behavior.
- [x] Identify appearance inconsistencies in the initial custom theme implementation.
- [x] Replace the legacy appearance selector with native Streamlit theme selection.
- [x] Implement centralized Light and Dark theme configuration.
- [x] Implement a shared dashboard theme utility module.
- [x] Integrate theme-aware styling across all four dashboard pages.
- [x] Resolve the identified sequential chart palette configuration warning.
- [x] Verify native Light and Dark appearance modes locally.
- [x] Perform automated regression testing after theme refactoring.
- [x] Integrate native theme improvements into the GitHub repository.
- [x] Verify successful GitHub Actions CI execution after theme refactoring.
- [x] Verify cloud application redeployment.
- [x] Verify native theme behavior in the public demonstration environment.
- [x] Complete local and cloud dashboard acceptance verification.

##### Native Theme Architecture

| Component | Implementation |
|---|---|
| Theme Configuration | .streamlit/config.toml |
| Shared Theme Utilities | dashboard/theme.py |
| Appearance Selection | Native Streamlit Settings |
| Supported Themes | Light and Dark |
| Dashboard Page Integration | 4 pages |
| Theme-Aware Charts | Supported |
| Theme-Aware Metric Styling | Supported |
| Operating Mode Independence | Supported |

##### Regression Verification Results

| Verification Environment | Verification Type | Result |
|---|---|---|
| Local Development | Automated unittest suite | 48/48 Passed |
| GitHub Actions CI | Automated unittest suite | 48/48 Passed |
| Local Dashboard | Manual acceptance criteria | 138/138 Passed |
| Public Cloud Dashboard | Manual acceptance criteria | 138/138 Passed |

The automated test results represent execution of the same 48-test suite in two environments.

The manual dashboard verification results represent 276 acceptance criteria across the local and public cloud environments. These criteria are separate from the automated test suite.

The verification results document the application behavior observed during the recorded testing sessions and do not constitute a guarantee of production reliability, comprehensive security, or future service availability.

#### Phase 7.8 — Portfolio Documentation and Finalization

- [x] Inspect the existing project README.
- [x] Perform a documentation gap analysis.
- [x] Establish a documentation update plan.
- [x] Add the Public Live Demo section.
- [x] Update project features and technical architecture documentation.
- [x] Document Local Mode and Demo Mode.
- [x] Update installation and application usage instructions.
- [x] Document Streamlit Community Cloud deployment.
- [x] Document native Light and Dark theme architecture.
- [x] Update automated testing and continuous integration documentation.
- [x] Capture and verify 15 public demonstration screenshots.
- [x] Replace the 13 legacy dashboard screenshots.
- [x] Preserve the five existing Matplotlib visualization charts.
- [x] Verify README screenshot references and local Markdown rendering.
- [x] Complete the Development Roadmap and Project Status updates.
- [x] Complete final README review and validation.

##### Final Publication and Release Verification

The portfolio documentation publication and public verification activities have been completed:

- Reviewed and staged the final portfolio documentation changes.
- Committed and published the updated portfolio documentation to GitHub.
- Verified GitHub repository rendering, documentation navigation, visual assets, and continuous integration results.
- Verified the public Streamlit demonstration, synthetic dataset consistency, dashboard functionality, and native themes.
- Completed the final professional portfolio readiness assessment and acceptance.

The final release status update is published separately to record the completed development milestones. Remote synchronization and continuous integration verification are required following publication of the status update.

##### Phase 7 Deliverables Summary

| Deliverable | Result |
|---|---|
| Application Operating Modes | Local and Demo |
| Synthetic Monitoring Records | 720 |
| Synthetic Alert Records | 241 |
| Synthetic Monitoring History | 30 Days |
| Interactive Dashboard Pages | 4 |
| Automated Tests | 48 |
| Additional Automated Tests | 16 |
| Automated Test Count Increase | 50% |
| Native Appearance Modes | Light and Dark |
| Local Dashboard Acceptance Criteria | 138/138 Passed |
| Cloud Dashboard Acceptance Criteria | 138/138 Passed |
| Combined Manual Acceptance Criteria | 276/276 Passed |
| Public Dashboard Screenshots | 15 |
| Matplotlib Visualization Charts | 5 |
| Public Cloud Deployment | Implemented |
| GitHub Actions CI | Implemented |
| Portfolio Documentation | Completed |

Phase 7 establishes ITOps360 as a publicly accessible IT operations monitoring and analytics portfolio project while preserving its original local monitoring functionality.

The public deployment, isolated operating modes, synthetic data generation, expanded automated testing, and native theme architecture demonstrate the integration of application development, IT operations, database management, business analytics, cloud deployment, and software engineering practices.

Phase 7 development milestones, portfolio documentation publication, public GitHub repository verification, and final professional portfolio acceptance have been completed.


## Project Goals

ITOps360 is a hands-on learning and portfolio project designed to develop practical experience across IT operations, Python application development, database management, business analytics, cloud deployment, and software engineering.

The project combines system resource monitoring with historical data analysis, interactive reporting, automated testing, and technical documentation.

### IT Operations and System Monitoring

- Develop practical experience with operating system resource monitoring.
- Understand CPU, memory, disk, and network activity metrics.
- Implement system health assessment and resource utilization thresholds.
- Develop automated monitoring and scheduling workflows.
- Implement health transition detection and alert management.
- Improve application troubleshooting through centralized logging and error handling.

### Python Development and Software Engineering

- Develop Python scripting and modular programming skills.
- Design maintainable application structures with separated responsibilities.
- Implement centralized application configuration.
- Use environment variables to control application behavior.
- Implement isolated application operating modes.
- Manage Python dependencies and virtual environments.
- Develop defensive error handling and application initialization safeguards.

### Database Management and Data Integrity

- Implement SQLite database management and persistent data storage.
- Design relational database schemas.
- Establish foreign key relationships between monitoring and alert records.
- Develop practical SQL querying and aggregation skills.
- Implement database transactions and rollback mechanisms.
- Implement duplicate prevention and repeatable database initialization.
- Understand database isolation and local data protection.
- Generate reproducible synthetic datasets for demonstration and testing.

### Business Analytics and Data Visualization

- Transform system monitoring observations into actionable analytical summaries.
- Develop SQL-based historical performance reports.
- Analyze resource utilization trends and daily monitoring activity.
- Analyze alert frequency and system health transitions.
- Use Pandas for data manipulation and analytical presentation.
- Develop static data visualizations using Matplotlib.
- Develop interactive monitoring and analytics dashboards using Streamlit.
- Communicate technical information through charts, tables, and key performance indicators.

### Dashboard Development and User Experience

- Design interactive multipage dashboard applications.
- Implement application navigation and data refresh functionality.
- Implement dashboard data caching.
- Develop consistent visual presentation across application pages.
- Implement centralized native Light and Dark theme configuration.
- Develop reusable theme-aware presentation utilities.
- Perform manual dashboard acceptance verification.

### Automated Testing and Quality Assurance

- Develop automated unit testing skills using Python unittest.
- Isolate test dependencies using mocks and temporary databases.
- Verify application configuration and operating mode behavior.
- Verify database integrity and synthetic data generation.
- Test transaction rollback and controlled concurrent initialization.
- Perform regression testing after application changes.
- Distinguish automated testing from manual acceptance verification.
- Understand the limitations of functional testing and verification evidence.

### Version Control and Continuous Integration

- Develop practical version control skills using Git and GitHub.
- Review source code changes before committing.
- Maintain appropriate Git exclusion rules for runtime artifacts and secrets.
- Configure automated testing workflows using GitHub Actions.
- Verify automated test execution in local and CI environments.
- Maintain technical documentation alongside application development.

### Cloud Deployment and Portfolio Development

- Deploy an interactive Python application using Streamlit Community Cloud.
- Configure application dependencies and cloud runtime settings.
- Manage environment configuration using Streamlit Secrets.
- Understand the separation between local monitoring and public demonstration environments.
- Provide a publicly accessible demonstration using synthetic monitoring data.
- Verify cloud application behavior following deployment and application updates.
- Understand the limitations of community-hosted cloud infrastructure.
- Develop professional technical documentation and system architecture diagrams.
- Build and document a practical IT operations and analytics portfolio project.

## Future Enhancements

ITOps360 currently provides a functional monitoring, reporting, visualization, and public demonstration environment within its defined educational and portfolio scope.

The following enhancements represent potential future development opportunities. They are not implemented features or commitments to a specific development timeline.

### Priority 1 — Reliability, Testing, and Maintainability

| Potential Enhancement | Objective |
|---|---|
| Automated Dashboard Testing | Expand automated verification of dashboard rendering, navigation, and user interactions. |
| Code Coverage Reporting | Measure automated test coverage and identify insufficiently tested application components. |
| Static Code Analysis | Introduce automated linting and additional code quality checks. |
| Dependency Maintenance | Review Python dependencies and GitHub Actions versions for compatibility and maintenance requirements. |
| Expanded Database Validation | Strengthen validation of existing demo database contents and initialization edge cases. |
| Accessibility Verification | Evaluate keyboard navigation, color contrast, and accessible dashboard presentation. |
| Cross-Platform Testing | Expand verification across additional operating systems and supported runtime environments. |

### Priority 2 — Monitoring, Reporting, and Analytics

| Potential Enhancement | Objective |
|---|---|
| Configurable Monitoring Thresholds | Allow resource utilization thresholds to be configured without modifying monitoring source code. |
| Configurable Monitoring Intervals | Support more flexible monitoring schedules through centralized configuration. |
| Advanced Historical Filtering | Introduce date range, resource, and system health filters across analytical reports. |
| Anomaly Detection | Explore statistical techniques for identifying unusual resource utilization patterns. |
| Alert Notification Channels | Explore email, webhook, or external notification integrations. |
| Report Export Functionality | Support downloadable analytical reports and monitoring datasets. |
| Advanced Performance Analytics | Introduce additional historical comparisons, trend analysis, and resource utilization summaries. |
| Data Retention Management | Explore configurable retention policies and historical data archival. |

### Priority 3 — Infrastructure, Security, and Scalability

| Potential Enhancement | Objective |
|---|---|
| Multi-Host Monitoring | Extend the architecture to collect and distinguish monitoring records from multiple systems. |
| Persistent Cloud Database | Explore managed database infrastructure for durable cloud data storage. |
| Containerization | Package application components using container-based deployment approaches. |
| Authentication and Authorization | Introduce appropriate access controls for environments containing non-public monitoring data. |
| Deployment Environment Separation | Establish separate development, staging, and production deployment environments. |
| Deployment Quality Gates | Explore deployment workflows that require successful validation before release. |
| Application Observability | Introduce additional application-level health checks, diagnostics, and operational metrics. |
| Scalability and Load Testing | Evaluate application behavior under larger datasets and concurrent usage. |

### Future Development Considerations

Future enhancements should preserve the project's existing architectural principles:

- Separation between monitoring, database management, reporting, visualization, and dashboard presentation.
- Isolation between Local Mode and Demo Mode.
- Protection of local monitoring databases and runtime artifacts.
- Use of synthetic data in the public demonstration environment.
- Consistent database schemas and reporting interfaces.
- Incremental development supported by automated testing.
- Documentation updates that accurately reflect implemented functionality.

Any transition toward production deployment would require additional security assessment, operational monitoring, infrastructure planning, performance testing, and reliability verification.

The current public demonstration environment should not be interpreted as a production-grade infrastructure monitoring service.

## Project Status

### Current Development Status

ITOps360 has completed all seven development phases, including isolated operating modes, synthetic data generation, public cloud deployment, native Streamlit themes, expanded automated testing, and portfolio documentation.

The technical documentation, documentation quality review, privacy assessment, and public portfolio verification have been completed.

All 149 documented development milestones and all 20 professional portfolio readiness criteria have been completed and accepted. ITOps360 is a completed educational and professional portfolio project, with future enhancements documented separately.

### Implemented Application Capabilities

| Application Component | Current Status |
|---|---|
| Modular System Resource Monitoring | Implemented |
| System Health Assessment | Implemented |
| Application Logging and Error Handling | Implemented |
| Automated Monitoring Scheduler | Implemented |
| Alert Management and Recovery Detection | Implemented |
| SQLite Database Integration | Implemented |
| Relational Database Integrity | Implemented |
| SQL Reporting and Historical Analytics | Implemented |
| Matplotlib Data Visualization | Implemented |
| Multipage Streamlit Dashboard | Implemented |
| Dashboard Caching and Refresh | Implemented |
| Local Mode | Implemented |
| Isolated Demo Mode | Implemented |
| Synthetic Monitoring Data Generation | Implemented |
| Transactional Demo Database Initialization | Implemented |
| Native Light and Dark Themes | Implemented |
| Automated Testing | Implemented |
| GitHub Actions Continuous Integration | Implemented |
| Streamlit Community Cloud Deployment | Implemented |
| Public Live Demo | Deployed |
| Technical and Portfolio Documentation | Completed |

### Project Metrics

| Metric | Current Result |
|---|---:|
| Development Phases | 7 |
| Completed Development Phases | 7 |
| Application Operating Modes | 2 |
| Interactive Dashboard Pages | 4 |
| Synthetic Monitoring Records | 720 |
| Synthetic Alert Records | 241 |
| Synthetic Monitoring History | 30 Days |
| Monitoring Records per Demo Day | 24 |
| Automated Tests | 48 |
| Additional Tests Introduced in Phase 7 | 16 |
| Automated Test Count Increase | 50% |
| Local Manual Acceptance Criteria Passed | 138 |
| Cloud Manual Acceptance Criteria Passed | 138 |
| Combined Manual Acceptance Criteria Passed | 276 |
| Native Appearance Modes | 2 |
| Public Demo Dashboard Screenshots | 15 |
| Matplotlib Visualization Charts | 5 |

### Quality Assurance Status

The standard automated test suite contains 48 tests covering alert management, application configuration, database management, synthetic data generation, SQL reporting, monitoring scheduling, and data visualization.

During the recorded regression verification sessions, all 48 tests passed in both the local development environment and the GitHub Actions CI environment.

All four Streamlit dashboard pages were also manually evaluated in the local and public cloud environments, including native Light and Dark themes, navigation, monitoring data presentation, alert analysis, SQL reporting, and refresh behavior.

| Verification Activity | Recorded Result |
|---|---|
| Local Automated Regression Testing | 48/48 Passed |
| GitHub Actions Automated Regression Testing | 48/48 Passed |
| Local Dashboard Acceptance Verification | 138/138 Passed |
| Public Cloud Dashboard Acceptance Verification | 138/138 Passed |
| Demo Database Integrity Verification | Passed |
| Local Database Protection Verification | Passed |
| Public Demo Screenshot Verification | 15/15 Passed |
| Dashboard Screenshot Reference Verification | 15/15 Passed |
| Project Structure Full Path Verification | 62/62 Matched |

These results describe verification activities completed during recorded development sessions.

Automated test results, manual acceptance criteria, database integrity checks, and documentation verification results represent different forms of evidence and should not be interpreted as a single automated test count.

### Public Demonstration Environment

ITOps360 is deployed on Streamlit Community Cloud as a publicly accessible demonstration application.

**Live Demo:** [https://itops360.streamlit.app/](https://itops360.streamlit.app/)

**GitHub Repository:** [https://github.com/stevenguyen05-lab/ITOPS360](https://github.com/stevenguyen05-lab/ITOPS360)

The public demonstration provides access to four interactive dashboard pages using an isolated synthetic dataset.

Visitors can explore system health summaries, historical resource utilization, alert activity, SQL-based analytical reports, and native Light and Dark appearance modes without installing the application locally.

The public deployment does not use the local monitoring database or perform resource monitoring on visitors' computers.

Cloud service availability remains subject to Streamlit Community Cloud hosting conditions, including application sleep behavior and runtime infrastructure limitations.

### Portfolio Project Summary

ITOps360 demonstrates the integration of IT operations, Python automation, relational database management, SQL analytics, interactive dashboard development, automated testing, continuous integration, cloud deployment, and technical documentation.

The project illustrates an incremental software development lifecycle, beginning with basic system resource collection and progressing toward a publicly accessible monitoring and analytics application.

Its architecture preserves the distinction between actual local system monitoring and synthetic public demonstration data while providing a shared reporting and dashboard experience.

ITOps360 is designed as an educational and professional portfolio project rather than a production-grade monitoring platform.

All seven development phases and the final professional portfolio acceptance have been completed. Future development opportunities remain documented as optional enhancements beyond the completed portfolio scope.
