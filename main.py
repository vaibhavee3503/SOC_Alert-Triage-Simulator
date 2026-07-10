import pandas as pd
from rules.rules import detect_bruteforce, detect_new_user, detect_privileged_logon
from src.report import generate_report

logs = pd.read_csv("logs/security_logs.csv")

failed_logins = logs[logs["EventID"] == 4625]

incident = detect_bruteforce(failed_logins)  
 
if incident:
    print("\n========== ALERT ==========")
    print(f"Severity : {incident['severity']}")
    print(f"Attack   : {incident['attack']}")
    print(f"Source IP: {incident['ip']}")
    print(f"Attempts : {incident['attempts']}")
    print("===========================\n")

    generate_report(
        incident["attack"],
        incident["severity"],
        incident["ip"],
        incident["attempts"]
    )

    incident = detect_new_user(logs)

if incident:
    generate_report(
        incident["attack"],
        incident["severity"],
        incident["ip"],
        incident["attempts"]
    )

    incident = detect_privileged_logon(logs)

if incident:
    generate_report(
        incident["attack"],
        incident["severity"],
        incident["ip"],
        incident["attempts"]
    )