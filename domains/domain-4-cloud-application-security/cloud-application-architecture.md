# Cloud Application Architecture

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

Cloud applications commonly use distributed architectures rather than traditional monolithic designs.

## Common Architectures
- Monolithic applications
- Service-oriented architecture (SOA)
- Microservices
- Containers
- Serverless / Functions as a Service
- API-driven applications

## Cloud Security Considerations
Distributed applications create additional:
- APIs
- Identities
- Network connections
- Secrets
- Dependencies
- Trust boundaries

## Service Model Impact

### IaaS
Customer typically manages the application, runtime, middleware, and guest operating system.

### PaaS
Provider manages more of the runtime/platform. Customer focuses on application code, data, identities, and configuration.

### SaaS
Provider develops and operates the application; customer focuses heavily on data, identities, configuration, and usage.

## Exam Thinking
As provider responsibility increases, customer responsibility does not disappear—it shifts toward data, identity, application configuration, and governance.
