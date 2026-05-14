# Phishing Email Analysis Template

## Case Information

**Case ID:** PHISH-YYYY-MM-DD-001  
**Analyst:** Benjamin Williams  
**Date:** YYYY-MM-DD  
**Status:** Open / Closed  
**Verdict:** Benign / Suspicious / Malicious

## Email Details

**Reported by:**  
**Sender display name:**  
**Sender email address:**  
**Reply-to address:**  
**Subject:**  
**Received time:**  
**Attachments:**  
**URLs observed:**  

## Indicators of Compromise

| Type | Indicator | Notes |
| --- | --- | --- |
| Email | example@example.com | Sender or reply-to address |
| URL | hxxps://example[.]com/login | Defanged URL |
| File | invoice.html | Suspicious attachment |
| Domain | example[.]com | Newly registered or suspicious domain |

## Analysis

### Social Engineering Indicators

- Urgency or pressure:
- Request for credentials:
- Payment or invoice theme:
- Impersonation:
- Grammar or branding issues:

### Technical Indicators

- Sender and reply-to mismatch:
- Suspicious domain:
- Suspicious attachment:
- Link destination mismatch:
- Authentication failures, if headers are available:

## Verdict

State whether the email is benign, suspicious, or malicious. Explain the decision in plain language.

## Recommended Actions

- Do not click links or open attachments.
- Report the email to the security team.
- Block sender or domain if malicious.
- Search for similar emails across mailboxes.
- Reset credentials if the user interacted with the message.
- Add IOCs to detection or block lists where appropriate.

