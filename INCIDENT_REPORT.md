# Practice Incident Report: INC-001

This is a practice scenario. Maple Bank is a fictional company, and all data is made up.

**Severity:** High

## Summary

An unknown person failed to log in to the admin account 5 times in 29 seconds, then logged in successfully. In this scenario, the admin confirmed that it was not them.

## Timeline

| Time | Event |
|---|---|
| 09:00:01 | First failed login from 203.0.113.5 |
| 09:00:30 | Fifth failed login, MEDIUM alert |
| 09:00:41 | Successful login as admin, HIGH alert |

## Evidence

- `sample.log`
- Alerts from `detector.py`

## MITRE ATT&CK

- T1110: Brute Force
- T1078: Valid Accounts

## Response plan

1. Disable the admin account and end its sessions to remove the attacker.
2. Block 203.0.113.5. This is not enough alone, because attackers can change IP addresses.
3. Check whether the same IP address tried other accounts.
4. Review everything the admin account did after 09:00:41.
5. Reset the password and turn on MFA before restoring access.

## Likely cause

A weak or reused password and no MFA. This needs to be confirmed.

## Prevention

- Require MFA, especially for admin accounts
- Limit repeated login attempts
- Block common and leaked passwords
- Add a detection rule for slow attacks

## Still unknown

- Who the attacker is
- What they did after logging in
- How they learned or guessed the password
