# SOC Alert Triage and Network Monitoring Lab

## Objective

Practice the workflow of a junior SOC analyst by reviewing suspicious activity, collecting evidence, deciding severity, and writing clear investigation notes.

## Lab Scenario

A small lab network contains:

- One Windows workstation
- One Linux server
- One monitoring/security host
- Simulated events such as failed logins, port scans, unusual outbound connections, and suspicious command execution

## Tools

- Security Onion or another SIEM-style monitoring platform
- Snort or Suricata
- Wireshark
- tcpdump
- Windows Event Viewer
- Linux authentication logs

## Analyst Workflow

1. Identify the alert and affected asset.
2. Review the alert source, timestamp, and rule logic.
3. Gather supporting evidence from logs and packet captures.
4. Determine whether the activity is likely benign, suspicious, or malicious.
5. Assign severity based on impact and confidence.
6. Recommend containment, remediation, or escalation.
7. Document the investigation in ticket format.

## Example Alert Types

- Multiple failed logins from one source
- Nmap-style port scan
- Suspicious PowerShell execution
- Unusual DNS request
- Unexpected outbound connection

## Skills Demonstrated

- Alert triage
- Evidence collection
- Network traffic analysis
- Log correlation
- Incident documentation
- Escalation judgment

