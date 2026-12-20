# ITOps360 – IT Operations Monitoring System

A Python-based IT Operations Monitoring System designed to collect system performance metrics, monitor system health, log operational events, and detect potential system issues.

This project is being developed as a hands-on portfolio project to strengthen practical skills in Python programming, system monitoring, automation, logging, and IT operations.

## Project Overview

ITOps360 provides a centralized approach to monitoring essential system resources, including CPU, memory, disk, and network activity.

The system evaluates resource utilization, assigns health statuses, records monitoring information, and supports automated health alerts.

## Features

### 1. System Information Monitoring
- Collect operating system and system information.
- Retrieve hostname and platform details.
- Monitor CPU, memory, and disk information.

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

Health status levels:

| Status | Threshold |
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
- Track changes in overall system health.
- Generate log alerts when health status changes.
- Support continuous monitoring with configurable monitoring intervals.
- Handle keyboard interruption and stop monitoring gracefully.

## Technologies Used

- **Python** – Core programming language.
- **psutil** – System and process monitoring.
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
│   └── automation/
│       ├── __init__.py
│       ├── scheduler.py
│       └── alert_manager.py
│
├── tests/
│   ├── test_logger.py
│   ├── test_error_handling.py
│   ├── test_cpu_monitor.py
│   ├── test_memory_monitor.py
│   ├── test_disk_monitor.py
│   ├── test_network_monitor.py
│   ├── test_alert_manager.py
│   └── test_scheduler.py
│
├── logs/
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

### 7. Run Automated Tests

```bash
python -m tests.test_cpu_monitor
python -m tests.test_memory_monitor
python -m tests.test_disk_monitor
python -m tests.test_network_monitor
python -m tests.test_alert_manager
python -m tests.test_scheduler
python -m tests.test_logger
python -m tests.test_error_handling
```

## Development Roadmap

| Phase | Description | Status |
|---|---|---|
| Phase 1 | Initial System Monitoring | Completed |
| Phase 2 | Logging and Error Handling | Completed |
| Phase 3 | Advanced System Monitoring and Health Checks | Completed |
| Phase 4 | Automated Monitoring and Alerts | Completed |
| Phase 5 | Reporting and Visualization | Planned |
| Phase 6 | Documentation and Portfolio Preparation | Planned |

## Project Goals

Through ITOps360, I aim to gain practical experience with:

- Python scripting and modular programming.
- Operating system resource monitoring.
- IT operations and system health management.
- Application logging and error handling.
- Automated testing and troubleshooting.
- Version control using Git and GitHub.
- Building and documenting a real-world IT portfolio project.

## Project Status

Phases 1–4 have been implemented and tested, covering system monitoring, health assessment, logging, error handling, automated monitoring, and health status change alerts.

The project will continue with reporting, visualization, and portfolio documentation in the upcoming phases.
