import os

report_counter = 1

def generate_report(attack, severity, ip, attempts):

    global report_counter

    report = f"""
=============================
SOC INCIDENT REPORT
=============================

Incident ID : {report_counter}

Attack Type : {attack}
Severity    : {severity}
Source IP   : {ip}
Attempts    : {attempts}

Recommended Initial Response
----------------------------
1. Block the source IP
2. Reset affected account password
3. Check for successful logins
4. Escalate to SOC Team

=============================
"""

    filename = f"reports/incident_{report_counter}.txt"

    with open(filename, "w") as file:
        file.write(report)

    print(f"Report saved: {filename}")

    report_counter += 1