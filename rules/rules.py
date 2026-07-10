from src.report import generate_report

def detect_bruteforce(failed_logins):
    ip_counts = failed_logins["SourceIPAddress"].value_counts()

    for ip, count in ip_counts.items():
        if count >= 3:
            return {
                "attack": "Brute Force",
                "severity": "HIGH",
                "ip": ip,
                "attempts": count
            }

    return None

def detect_new_user(logs):

    new_users = logs[logs["EventID"] == 4720]

    if not new_users.empty:

        event = new_users.iloc[0]

        print("\n========== ALERT ==========")
        print("Severity : MEDIUM")
        print("Attack   : New User Created")
        print(f"Username : {event['Username']}")
        print("===========================\n")

        return {
            "attack": "New User Created",
            "severity": "MEDIUM",
            "ip": event["SourceIPAddress"],
            "attempts": 1
        }

    return None


def detect_privileged_logon(logs):

    privileged = logs[logs["EventID"] == 4672]

    if not privileged.empty:

        event = privileged.iloc[0]

        print("\n========== ALERT ==========")
        print("Severity : HIGH")
        print("Attack   : Privileged Logon")
        print(f"Username : {event['Username']}")
        print("===========================\n")

        return {
            "attack": "Privileged Logon",
            "severity": "HIGH",
            "ip": event["SourceIPAddress"],
            "attempts": 1
        }

    return None