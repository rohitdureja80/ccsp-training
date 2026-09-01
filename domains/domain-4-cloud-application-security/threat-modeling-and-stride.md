# Threat Modeling and STRIDE

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Threat modeling systematically identifies potential threats during application design.

## Why Threat Model?
Threat modeling helps teams answer:
1. What are we building?
2. What can go wrong?
3. What should we do about it?
4. Did we address the threats?

It is most valuable **early in the design process**.

## STRIDE

| STRIDE | Threat | Security Property |
|---|---|---|
| S | Spoofing | Authentication |
| T | Tampering | Integrity |
| R | Repudiation | Accountability / Non-repudiation |
| I | Information Disclosure | Confidentiality |
| D | Denial of Service | Availability |
| E | Elevation of Privilege | Authorization |

## Memory Aid

```text
S → Spoofing
T → Tampering
R → Repudiation
I → Information Disclosure
D → Denial of Service
E → Elevation of Privilege
```

## Example
An attacker modifies an API request while it is in transit.

This is primarily:
> **Tampering → Integrity**

An attacker pretends to be another user:
> **Spoofing → Authentication**

## Exam Trap
Threat modeling is not the same as vulnerability scanning or penetration testing.

Threat modeling is primarily a **design-time activity**.
