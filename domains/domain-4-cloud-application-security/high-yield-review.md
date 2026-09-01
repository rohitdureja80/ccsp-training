# Domain 4 — High-Yield Review

## 🔴 Critical

| Concept | Priority | Exam Frequency |
|---|---|---|
| Secure SDLC | 🔴 | ⭐⭐⭐⭐⭐ |
| Threat modeling | 🔴 | ⭐⭐⭐⭐⭐ |
| STRIDE | 🔴 | ⭐⭐⭐⭐⭐ |
| SAST / DAST / IAST / SCA | 🔴 | ⭐⭐⭐⭐⭐ |
| API security | 🔴 | ⭐⭐⭐⭐⭐ |
| CI/CD & DevSecOps | 🔴 | ⭐⭐⭐⭐⭐ |
| SBOM | 🔴 | ⭐⭐⭐⭐ |
| Supply-chain security | 🔴 | ⭐⭐⭐⭐ |
| Secrets management | 🔴 | ⭐⭐⭐⭐ |
| Containers / serverless | 🔴 | ⭐⭐⭐⭐ |

## Must-Know Mental Models

### STRIDE
```text
Spoofing               → Authentication
Tampering               → Integrity
Repudiation             → Accountability
Information Disclosure  → Confidentiality
Denial of Service       → Availability
Elevation of Privilege  → Authorization
```

### Security Testing
```text
SAST → Source code
DAST → Running application
IAST → Instrumented runtime
SCA  → Third-party components
```

### SBOM
```text
SBOM → What components are present?
SCA  → Are those components vulnerable/risky?
```

### SDLC
```text
Requirements
   ↓
Design ← Threat modeling
   ↓
Development ← SAST / SCA
   ↓
Testing ← DAST / IAST
   ↓
Deployment
   ↓
Operations
```

### API Security
```text
Authentication → Who are you?
Authorization  → What may you do?
```

## CCSP Exam Mindset
Prefer:
- Preventing problems early
- Automating repeatable security controls
- Least privilege
- Secure defaults
- Defense in depth
- Protecting dependencies and pipelines
- Centralized secrets management

over relying only on post-deployment testing.

## Cross-Domain Connections
- Domain 1 → Architecture, shared responsibility, Zero Trust
- Domain 2 → Data protection and encryption
- Domain 3 → Infrastructure, APIs, containers, network security
- Domain 5 → Logging, monitoring, vulnerability management
- Domain 6 → Compliance, privacy, audit, software licensing
