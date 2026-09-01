# Infrastructure as Code and Configuration Drift

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

Infrastructure as Code (IaC) defines infrastructure through version-controlled configuration.

## Benefits
- Repeatability
- Consistency
- Version history
- Peer review
- Automated testing
- Faster recovery

## Configuration Drift
Configuration drift occurs when deployed resources no longer match the approved configuration.

Examples:
- Administrator manually opens a firewall port
- Security setting is disabled
- IAM permissions are changed outside the approved template

## Controls
- Continuous configuration monitoring
- Policy as Code
- Automated remediation
- Version-controlled templates
- Immutable infrastructure

## Immutable Infrastructure
Rather than manually modifying a server, a corrected image/template is created and the old resource is replaced.

## Exam Thinking
In cloud environments, **replace and redeploy** may be safer and more consistent than manually repairing individual systems.
