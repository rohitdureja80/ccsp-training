# Containers, Microservices, and Serverless Security

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

## Containers
Containers package applications and dependencies while sharing the host operating-system kernel.

### Risks
- Vulnerable images
- Excessive privileges
- Exposed secrets
- Weak isolation
- Untrusted registries
- Container escape

### Controls
- Minimal images
- Image scanning
- Trusted registries
- Signed images
- Least privilege
- Runtime monitoring

## Microservices
Microservices divide applications into smaller independently deployable services.

### Security Considerations
- Service-to-service authentication
- API authorization
- Secrets
- Increased network communication
- Distributed logging
- More trust boundaries

## Serverless
The CSP manages much of the underlying infrastructure while customers deploy functions/code.

### Security Considerations
- Function permissions
- Event/input validation
- Dependency security
- Secrets
- Logging
- Short-lived execution environments

## Exam Thinking
Serverless reduces infrastructure-management responsibility but does not eliminate application, IAM, dependency, or data-security responsibilities.
