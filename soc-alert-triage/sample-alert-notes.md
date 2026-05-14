# Sample SOC Alert Notes

## Alert 001 - Possible Port Scan

**Date:** YYYY-MM-DD  
**Analyst:** Benjamin Williams  
**Severity:** Medium  
**Status:** Investigated

### Summary

Multiple connection attempts were observed from one source host to several ports on a target system over a short time window. The pattern is consistent with reconnaissance or service enumeration.

### Evidence Reviewed

- Firewall or IDS alert
- Destination host and port list
- Packet capture summary
- Source and destination IP addresses
- Time window of activity

### Observations

- The source attempted connections to several common service ports.
- No successful authentication was observed in the reviewed logs.
- The scan did not show evidence of exploitation in the available data.

### Assessment

This activity is suspicious and should be treated as reconnaissance. Confidence is medium because the traffic pattern matches scanning behavior, but no payload or exploitation attempt was confirmed.

### Recommended Actions

- Confirm whether the source host is authorized to perform scanning.
- Review endpoint logs on the source system.
- Block or restrict source traffic if unauthorized.
- Monitor the target host for follow-on exploitation attempts.

## Alert 002 - Repeated Failed Logins

**Date:** YYYY-MM-DD  
**Analyst:** Benjamin Williams  
**Severity:** Medium  
**Status:** Investigated

### Summary

Multiple failed authentication attempts were observed for one user account within a short time window.

### Evidence Reviewed

- Windows Security Event logs
- Source host
- Target account
- Number of failed attempts
- Successful login activity after failures

### Observations

- Failed attempts exceeded normal baseline behavior.
- No confirmed successful login followed the failures.
- Account lockout policy should be reviewed to confirm whether controls worked as expected.

### Assessment

Activity may indicate password spraying, brute force activity, or a user misconfiguration. Confidence is medium until source ownership is confirmed.

### Recommended Actions

- Contact account owner or help desk to validate expected activity.
- Review successful login events for the same account.
- Check for similar failures across other accounts.
- Reset password if suspicious activity is confirmed.
- Recommend MFA enforcement if not already enabled.

