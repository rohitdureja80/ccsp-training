# Side-Channel Attacks and Information Bleed

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

A side-channel attack learns sensitive information indirectly by observing how a system behaves rather than directly bypassing access controls.

## Examples
- Timing attacks
- CPU cache attacks
- Power analysis
- Electromagnetic analysis
- Acoustic attacks

## Cloud Relevance
Multi-tenant systems can share:
- CPU
- Cache
- Memory buses
- Hypervisor resources

Weak isolation can create information leakage between tenants.

## Information Bleed
Information bleed is a broader concept describing unintended leakage of information across trust boundaries.

Examples:
- Metadata leakage
- Debug information
- Error messages
- Logs containing sensitive data

## Exam Thinking
Shared hardware + timing/cache behavior + tenant isolation concerns → think **side-channel attack**.
