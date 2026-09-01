# Infrastructure as Code (IaC) Security

**Priority:** 🟡 Important  
**Exam Frequency:** ⭐⭐⭐⭐

Infrastructure as Code defines infrastructure through machine-readable configuration.

Examples include templates that create:
- Networks
- VMs
- Storage
- IAM policies
- Security groups
- Cloud services

## Benefits
- Repeatability
- Version control
- Peer review
- Automated testing
- Reduced manual configuration

## Risks
A bad template can reproduce a security mistake at scale.

Examples:
- Public storage
- Open firewall rules
- Excessive IAM permissions
- Embedded secrets

## Controls
- IaC scanning
- Peer review
- Policy as Code
- Version control
- Automated security gates

## Exam Thinking
Cloud security increasingly involves reviewing **configuration and code as evidence**, not just inspecting long-lived servers.
