# Domain 5 — High-Yield Review

## 🔴 Critical

| Concept | Priority | Exam Frequency |
|---|---|---|
| Incident response lifecycle | 🔴 | ⭐⭐⭐⭐⭐ |
| Logging / SIEM | 🔴 | ⭐⭐⭐⭐⭐ |
| Vulnerability management | 🔴 | ⭐⭐⭐⭐⭐ |
| Configuration/change management | 🔴 | ⭐⭐⭐⭐⭐ |
| Backup & recovery | 🔴 | ⭐⭐⭐⭐⭐ |
| BC/DR | 🔴 | ⭐⭐⭐⭐⭐ |
| RTO vs RPO | 🔴 | ⭐⭐⭐⭐⭐ |
| Digital forensics | 🔴 | ⭐⭐⭐⭐ |
| Chain of custody | 🔴 | ⭐⭐⭐⭐ |
| Patch management | 🔴 | ⭐⭐⭐⭐ |
| Privileged access | 🔴 | ⭐⭐⭐⭐ |
| Continuous monitoring | 🔴 | ⭐⭐⭐⭐ |

## Must-Know Mental Models

### Incident Response
```text
Preparation
    ↓
Detection & Analysis
    ↓
Containment
    ↓
Eradication
    ↓
Recovery
    ↓
Lessons Learned
```

### Recovery Objectives
```text
RTO → How long can we be down?
RPO → How much data can we lose?
```

### BC vs DR
```text
Business Continuity
        ↓
Keep critical business functions operating

Disaster Recovery
        ↓
Restore technology and systems
```

### Vulnerability Management
```text
Discover
  ↓
Assess
  ↓
Prioritize
  ↓
Remediate
  ↓
Validate
```

### Cloud Forensics
```text
Ephemeral workload
      ↓
Centralized logs + snapshots
      ↓
Preserve integrity
      ↓
Chain of custody
```

### Operations Mindset
```text
Manual / Ad hoc
      ↓
Standardize
      ↓
Automate
      ↓
Monitor
      ↓
Audit
```

## High-Yield Exam Rules
- Prepare incident-response procedures before an incident.
- Preserve evidence before ephemeral resources disappear.
- Centralize logs.
- Test backups and recovery.
- Use BIA to establish business recovery requirements.
- RTO concerns downtime; RPO concerns data loss.
- Know which party patches which layer.
- Prevent and detect configuration drift.
- Avoid shared privileged credentials.
- Treat automation systems as privileged assets.

## Cross-Domain Connections
- Domain 1 → Shared responsibility and architecture
- Domain 2 → Backup data, retention, encryption
- Domain 3 → Infrastructure monitoring and resilience
- Domain 4 → DevSecOps and vulnerability remediation
- Domain 6 → Audit evidence, compliance, legal requirements
