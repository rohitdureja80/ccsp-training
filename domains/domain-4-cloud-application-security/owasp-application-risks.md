# Common Web Application Security Risks

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

CCSP application-security questions frequently rely on familiar web-security concepts.

## Injection
Untrusted input is interpreted as commands or queries.

### Mitigations
- Parameterized queries
- Input validation
- Safe APIs

## Broken Authentication
Weak authentication allows account compromise.

### Mitigations
- MFA
- Strong session management
- Secure credential storage

## Broken Authorization
Users can access resources or actions they should not be permitted to use.

### Mitigations
- Server-side authorization
- Least privilege
- Deny by default

## Cross-Site Scripting (XSS)
Untrusted content executes in another user's browser.

### Mitigations
- Output encoding
- Input handling
- Content Security Policy

## Security Misconfiguration
Examples:
- Default credentials
- Unnecessary services
- Verbose errors
- Public storage
- Excessive permissions

## Exam Thinking
Do not rely solely on client-side controls. Security decisions should be enforced by trusted server-side components.
