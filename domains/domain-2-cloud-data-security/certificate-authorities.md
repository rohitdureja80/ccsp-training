# Certificate Authorities and Certificate Hierarchy

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

## Typical Hierarchy

```text
Root CA
   |
   └── Intermediate / Subordinate CA
          |
          └── Issuing CA
                 |
                 └── End-entity certificate
```

## Root CA
The root is the trust anchor. It is normally highly protected and may be kept offline.

## Intermediate / Subordinate CA
Receives authority from a higher-level CA and can sign certificates or delegate further.

## Issuing CA
Responsible for operational certificate issuance to end entities.

## Why Hierarchies Matter
- Separation of trust levels
- Reduced exposure of the root
- Delegation
- Easier operational management
- Ability to replace subordinate components without replacing the root trust anchor

## Exam Trap
Do not assume the root CA should routinely issue end-entity certificates.
