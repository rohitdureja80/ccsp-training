# Metastructure vs Applistructure

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

## Metastructure
Metastructure refers to the cloud's underlying management, orchestration, and virtualization mechanisms that enable cloud services.

Examples:
- Hypervisors
- Control plane
- Orchestration
- Management APIs
- Virtual networking fabric
- Tenant-isolation mechanisms

Think:
> **The cloud foundation and management fabric**

## Applistructure
Applistructure refers to applications and services running on top of cloud infrastructure.

Examples:
- SaaS applications
- APIs
- Containers
- Microservices
- Serverless functions

Think:
> **What runs on the cloud**

## Impact Model
Metastructure failures can potentially affect multiple customers because shared infrastructure or control systems may be involved.

Applistructure failures usually affect a smaller application or customer scope, although multi-tenant SaaS failures can affect many customers.

## Exam Trap
Treat “metastructure = multi-customer impact” as a useful heuristic, not an absolute rule.
