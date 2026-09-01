# Jumpboxes and Bastion Hosts

**Priority:** 🟡 Important  
**Exam Frequency:** ⭐⭐⭐⭐

A jumpbox or bastion host is a hardened administrative access point used to reach otherwise restricted systems.

## Purpose
- Centralize administrative access
- Reduce direct exposure of internal resources
- Improve monitoring and logging
- Enforce MFA and privileged access controls
- Limit management-plane attack surface

## Typical Flow

```text
Administrator
      ↓
Jumpbox / Bastion Host
      ↓
Private Workload
```

## Security Requirements
A jumpbox should be:
- Hardened
- Closely monitored
- Minimally exposed
- Patched
- Protected with strong authentication

## Exam Thinking
A jumpbox reduces the number of direct administrative paths into sensitive infrastructure.
