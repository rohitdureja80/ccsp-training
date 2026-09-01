# Secure Application Design Principles

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

## Least Privilege
Users and services receive only the permissions required.

## Separation of Duties
Critical actions require multiple roles or responsibilities.

## Defense in Depth
Multiple independent security controls protect the application.

## Fail Secure
If a component fails, it should default to a secure state.

## Secure by Default
The default configuration should be the safest reasonable configuration.

## Complete Mediation
Access should be validated whenever a protected resource is accessed rather than relying blindly on previous authorization.

## Minimize Attack Surface
Remove unnecessary:
- Services
- APIs
- Ports
- Features
- Permissions

## Economy of Mechanism
Security designs should be as simple as practical.

## Exam Thinking
When several answers appear technically possible, CCSP questions often favor the answer that reduces privilege, attack surface, or unnecessary complexity.
