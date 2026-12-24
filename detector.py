from datetime import datetime, timedelta

LIMIT = 5
WINDOW = timedelta(minutes=5)


def read_line(line):
    date, time, result, user, ip = line.split()
    return {
        "time": datetime.fromisoformat(f"{date} {time}"),
        "result": result,
        "user": user.replace("user=", ""),
        "ip": ip.replace("ip=", ""),
    }


def find_attacks(lines):
    failures = {}
    alerts = []
    for line in lines:
        if not line.strip():
            continue
        event = read_line(line)
        ip = event["ip"]
        recent = [t for t in failures.get(ip, []) if event["time"] - t <= WINDOW]

        if event["result"] == "FAILED":
            recent.append(event["time"])
            if len(recent) == LIMIT:
                alerts.append(f"MEDIUM: {ip} failed {LIMIT} logins in 5 minutes")
        elif len(recent) >= LIMIT:
            alerts.append(f"HIGH: {ip} logged in as {event['user']} after many failures")

        failures[ip] = recent
    return alerts


if __name__ == "__main__":
    with open("sample.log") as file:
        for alert in find_attacks(file):
            print(alert)