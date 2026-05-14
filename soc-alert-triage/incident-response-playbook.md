# Incident Response Playbook - Junior SOC Workflow

## Purpose

Provide a repeatable process for investigating common security alerts.

## Triage Checklist

- What triggered the alert?
- Which asset or user is affected?
- When did the activity occur?
- What evidence supports the alert?
- Is there a known business reason for the activity?
- Is the activity isolated or part of a broader pattern?
- What is the likely impact?
- What immediate action is needed?

## Severity Guide

**Low:** Suspicious but limited evidence, no confirmed impact.  
**Medium:** Strong suspicious pattern, limited confirmed impact.  
**High:** Confirmed compromise indicators, credential misuse, malware, or active exploitation.  
**Critical:** Active compromise of critical systems, widespread impact, data exposure, or ransomware indicators.

## Common Response Actions

- Preserve logs and evidence.
- Review related events before and after the alert.
- Identify affected users, systems, and network segments.
- Escalate high-confidence or high-impact alerts.
- Recommend containment if compromise is likely.
- Document what was reviewed and why decisions were made.

## Ticket Format

```text
Alert:
Date/time:
Affected asset:
Affected user:
Evidence:
Analysis:
Severity:
Recommended action:
Escalation needed:
```

