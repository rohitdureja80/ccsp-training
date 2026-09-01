# Domain 6 — High-Yield Review

## 🔴 Critical

| Concept | Priority | Exam Frequency |
|---|---|---|
| Legal/regulatory requirements | 🔴 | ⭐⭐⭐⭐⭐ |
| Privacy / PII | 🔴 | ⭐⭐⭐⭐⭐ |
| Data sovereignty/jurisdiction | 🔴 | ⭐⭐⭐⭐⭐ |
| Contracts | 🔴 | ⭐⭐⭐⭐⭐ |
| Risk management | 🔴 | ⭐⭐⭐⭐⭐ |
| Governance vs management | 🔴 | ⭐⭐⭐⭐⭐ |
| Cloud auditing | 🔴 | ⭐⭐⭐⭐⭐ |
| SOC reports | 🔴 | ⭐⭐⭐⭐ |
| ISO/IEC standards | 🔴 | ⭐⭐⭐⭐ |
| eDiscovery/legal hold | 🔴 | ⭐⭐⭐⭐ |
| Vendor risk | 🔴 | ⭐⭐⭐⭐ |
| Privacy roles | 🔴 | ⭐⭐⭐⭐ |

## Must-Know Mental Models

### Risk Treatment
```text
Avoid    → Stop the risky activity
Mitigate → Reduce likelihood/impact
Transfer → Shift some consequences
Accept   → Consciously retain risk
```

### Governance
```text
Governance → Direction / oversight
Management → Execution
```

### Documents
```text
Policy    → High-level direction
Standard  → Mandatory requirements
Procedure → Step-by-step instructions
Guideline → Recommended practice
```

### SOC
```text
Type I  → Point in time
Type II → Operating effectiveness over time
```

### ISO/IEC
```text
27001 → ISMS
27002 → Security controls
27005 → Risk management
27017 → Cloud security controls
27018 → Cloud PII protection
27701 → Privacy management
```

### Privacy Roles
```text
Controller → Determines purpose/means
Processor  → Processes on behalf of controller
Subprocessor → Processes for the processor
```

### Cloud Audit
```text
Traditional → Inspect server

Cloud → Inspect evidence:
        logs
        IaC
        configurations
        CI/CD records
        CSP assurance reports
```

## High-Yield Exam Rules
- Compliance responsibility cannot simply be outsourced.
- Know where data is stored and which jurisdictions apply.
- Put critical provider obligations into contracts.
- Preserve data subject to legal hold.
- Distinguish RISK transfer from outsourcing an activity.
- Prefer evidence of operating effectiveness when assurance over time is required.
- Cloud audits rely heavily on logs, configurations, IaC, and independent reports.
- Provider certification does not automatically make the customer's environment compliant.
- Perform due diligence before provider selection and due care throughout the relationship.

## Cross-Domain Connections
- Domain 1 → Governance, shared responsibility, risk
- Domain 2 → Data location, privacy, retention
- Domain 3 → Infrastructure controls and CSP responsibility
- Domain 4 → Software licensing, supply-chain risk
- Domain 5 → Audit evidence, incident response, BC/DR
