# Cloud Auditing and Assurance

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Cloud audits provide assurance that security and compliance controls are appropriately designed and operating.

## Traditional vs Cloud Audit

```text
Traditional:
Inspect the server

Cloud:
Inspect the evidence proving it was securely
built, configured, and operated
```

## Why Cloud Auditing Is Different
Cloud resources can be:
- Ephemeral
- Dynamically created
- Automatically configured
- Distributed
- Provider controlled

Evidence may therefore include:
- Logs
- Infrastructure-as-Code templates
- Configuration repositories
- CI/CD records
- Container images
- Deployment history
- CSP attestations

## CSP Restrictions
Customers may not be permitted to:
- Enter data centers
- Inspect physical hardware
- Scan shared infrastructure

Independent assurance reports can therefore be important.

## Shared Responsibility
The CSP provides evidence for provider-operated controls. The customer remains responsible for auditing customer-operated controls.

## Exam Thinking
Cloud audit assurance depends heavily on **evidence**, not physical inspection alone.
