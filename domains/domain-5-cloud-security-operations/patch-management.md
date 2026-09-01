# Patch Management

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

Patch management ensures security updates are evaluated and deployed in a controlled manner.

## Typical Process
1. Identify required patches
2. Assess risk
3. Test
4. Approve
5. Deploy
6. Validate
7. Monitor

## Responsibility by Service Model

### IaaS
Customer typically patches the guest OS and applications.

### PaaS
Provider typically patches the underlying OS/runtime while the customer remains responsible for application code and dependencies.

### SaaS
Provider patches the application/platform; customer responsibilities focus on configuration, identities, and data.

## Cloud Strategy
Immutable infrastructure can replace patched systems with updated images rather than modifying existing servers.

## Exam Trap
Do not automatically answer “the CSP patches everything.” Responsibility depends on the service model.
