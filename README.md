# SOC Alert Triage Simulator

## About

I built this project to get a better understanding of how a SOC (Security Operations Center) analyst investigates security events. While preparing for SOC interviews, I realized that reading about Event IDs wasn't enough. I wanted to build something that could simulate a basic SOC workflow so I could understand how logs are analyzed and how incidents are handled.

The simulator reads Windows Security Event logs from a CSV file, detects common security events, assigns a severity level, and generates an incident report with basic response recommendations.

Although this is a simplified version of a SOC workflow, it helped me understand the concepts behind SIEM tools like Microsoft Sentinel and Splunk.

---

## Features

- Reads Windows Security Event logs from a CSV file
- Detects brute force login attempts (Event ID 4625)
- Detects new user account creation (Event ID 4720)
- Detects privileged logons (Event ID 4672)
- Classifies alerts based on severity
- Generates incident reports automatically
- Stores reports inside the `reports` folder
- Uses a modular project structure

---

## Project Structure

```text
SOC-Alert-Triage-Simulator
│
├── logs/
│   └── security_logs.csv
│
├── reports/
│
├── rules/
│   ├── rules.py
│   └── severity.py
│
├── src/
│   ├── report.py
│   └── runbook.py
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Detection Rules

| Event ID | Detection | Severity |
|----------|-----------|----------|
| 4625 | Brute Force Attempt | High |
| 4720 | New User Account Created | Medium |
| 4672 | Privileged Logon | High |

---

## How It Works

1. The simulator reads Windows Security Event logs.
2. It filters events based on Event IDs.
3. Detection rules analyze the logs.
4. If suspicious activity is found, an alert is generated.
5. An incident report is created with recommended initial response steps.

---

## Sample Output

```text
========== ALERT ==========
Severity : HIGH
Attack   : Brute Force
Source IP: 10.6.4.27
Attempts : 3
===========================

Report saved: reports/incident_1.txt
```

---

## What I Learned

Building this project helped me understand:

- Windows Security Event IDs
- Basic SOC alert triage
- Detection rule development
- Log analysis using Python
- Incident reporting
- Organizing Python projects into modules

More importantly, it helped me understand how a SOC analyst thinks while investigating security events instead of just memorizing concepts.

---

## Future Improvements

Some features I would like to add in the future are:

- Real-time Windows Event Log monitoring
- Time-based detection rules
- Microsoft Sentinel integration
- Splunk integration
- Dashboard for alerts
- Email notifications
- JSON report generation

---

## How to Run

Clone the repository.

Install the required package.

```bash
pip install -r requirements.txt
```

Run the project.

```bash
python main.py

---

## Author

**Vaibhavee Mewada**

BCA Graduate | SOC Analyst | Cybersecurity Enthusiast

This project was built as part of my hands-on learning while preparing for SOC Analyst roles.