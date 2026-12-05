# Network Diagnostic Tool

## 1. Project Overview

Network Diagnostic Tool is a Python application designed to
centralize basic network diagnostics for multiple computers.

The application provides a dashboard to register computers,
check network connectivity, test TCP ports, perform DNS
reverse lookups and generate PDF diagnostic reports.

## 2. Features

- Register and manage multiple computers.
- Validate IP addresses.
- Test network connectivity using Ping.
- Measure average latency and packet loss.
- Scan common TCP ports.
- Retrieve local network information.
- Perform DNS resolution and reverse DNS lookup.
- Display diagnostic results in a Streamlit dashboard.
- Generate downloadable PDF reports.

## 3. Technologies

- Python
- Streamlit
- Socket
- Subprocess
- ReportLab

## 4. Project Structure

```text
NetworkDiagnosticTool/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── device_scanner.py
│   ├── network_info.py
│   ├── ping_test.py
│   ├── dns_test.py
│   ├── port_test.py
│   └── report_generator.py
├── tests/
│   ├── test_ping.py
│   └── test_network_info.py
├── reports/
├── devices.json
├── requirements.txt
├── README.md
└── .gitignore