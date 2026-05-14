# OWASP Secure Web Application Recommendations

## Context

This coursework reviewed a proposed three-tier health insurance web application and analyzed critical OWASP-related vulnerabilities that could affect the application design.

## Security Concerns Reviewed

- Injection attacks
- Weak input handling
- XML processing risks
- Unencrypted transactions
- Client-side scripting risk
- Database communication through application logic

## Recommended Secure Design Controls

- Use parameterized queries or prepared statements.
- Validate and sanitize all user-controlled input.
- Apply server-side validation instead of relying on client-side checks.
- Encrypt sensitive traffic in transit.
- Avoid weak XML parsing configurations.
- Apply secure error handling that does not leak sensitive details.
- Include security review throughout the software development life cycle.

## Defensive Value

These controls reduce the likelihood of:

- SQL injection
- XML injection
- Credential theft
- Unauthorized data access
- Session compromise
- Sensitive information disclosure

## Skills Demonstrated

- OWASP Top 10 awareness
- Secure SDLC thinking
- Application security analysis
- Input validation design
- Developer-focused remediation writing

