# Active Directory Hardening Checklist

## Account Security

- Review membership of Domain Admins and other privileged groups.
- Disable or remove unused accounts.
- Require MFA where supported.
- Use separate admin accounts for privileged work.
- Document service accounts and apply least privilege.

## Password and Lockout Policy

- Enforce strong minimum password length.
- Configure account lockout threshold and duration.
- Block common or known-compromised passwords where supported.
- Review password reset procedures.

## Logging and Monitoring

- Monitor failed logons.
- Monitor successful privileged logons.
- Monitor group membership changes.
- Monitor account creation and deletion.
- Forward important Windows events to a central log platform where possible.

## Common Windows Event IDs

| Event ID | Meaning |
| --- | --- |
| 4624 | Successful logon |
| 4625 | Failed logon |
| 4720 | User account created |
| 4726 | User account deleted |
| 4728 | Member added to privileged global group |
| 4732 | Member added to privileged local group |
| 4740 | Account locked out |

## Recommendations

- Apply least privilege to all users and groups.
- Review privileged groups regularly.
- Ensure logs are retained long enough for investigation.
- Create an escalation process for suspicious account activity.

