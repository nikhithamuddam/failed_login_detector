# Failed Login Detector

A small Python tool that reads login logs and alerts on possible brute-force attacks.

## Why I built it

Attackers often guess passwords again and again until one works. This tool spots that pattern early and raises a more serious alert if the attacker gets in. I built it to practice how a security operations team detects and responds to login attacks.

## How it works

| Severity | Rule |
|---|---|
| MEDIUM | One IP address fails 5 logins within 5 minutes |
| HIGH | That IP address then logs in successfully |

A single mistyped password does not trigger an alert, which helps reduce false positives.

## Run it

You need Python 3. No other packages are required.

```
python detector.py
```

## Example output

```
MEDIUM: 203.0.113.5 failed 5 logins in 5 minutes
HIGH: 203.0.113.5 logged in as admin after many failures
```

## Run the tests

```
python -m pip install pytest
python -m pytest
```

The tests check that an attack is detected and that one typo is ignored.

## Project files

| File | Purpose |
|---|---|
| `detector.py` | Reads the log and creates alerts |
| `test_detector.py` | Automated tests |
| `sample.log` | Made-up login data |
| `INCIDENT_REPORT.md` | Practice investigation of the HIGH alert |

## MITRE ATT&CK

- T1110: Brute Force
- T1078: Valid Accounts

## Known limits

- It misses slow attacks, such as one attempt every 10 minutes.
- It misses attacks spread across many IP addresses.
- It reads one simple log format.

## Next improvements

- Add a second rule with a longer time window
- Count failures by username as well as by IP address
- Save alerts to a CSV file

All log data in this project is made up.
