# Secrets Management

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

Secrets include:
- Passwords
- API keys
- Database credentials
- Encryption keys
- Tokens
- Certificates/private keys

## Poor Practices
Avoid:
- Hardcoding secrets in source code
- Storing secrets in Git
- Sharing credentials
- Long-lived static credentials
- Embedding secrets in container images

## Better Practices
Use:
- Secrets managers
- Key-management services
- Managed identities
- Short-lived credentials
- Automated rotation
- Fine-grained access control
- Audit logging

## Exam Thinking
If an application needs credentials, prefer a dedicated secrets-management mechanism over embedding the secret in code or configuration files.
