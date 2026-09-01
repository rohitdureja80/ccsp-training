# API Security

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Cloud applications depend heavily on APIs, making API security a major cloud concern.

## Common Risks
- Broken authentication
- Broken authorization
- Excessive permissions
- Injection
- Sensitive-data exposure
- Weak rate limiting
- Insecure API keys
- Poor input validation

## Controls
- Strong authentication
- OAuth/OIDC where appropriate
- Authorization on every protected operation
- TLS
- Input validation
- Rate limiting
- API gateways
- Logging and monitoring
- Secrets management

## API Gateway
An API gateway can centralize:
- Authentication
- Rate limiting
- Routing
- Logging
- Policy enforcement

## Exam Trap
Authentication does not automatically provide authorization.

An authenticated user must still be checked to determine whether they are permitted to perform the requested operation.
