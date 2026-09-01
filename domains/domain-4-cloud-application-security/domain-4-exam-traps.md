# Domain 4 — Common Exam Traps

**Priority:** 🔴 Critical

## Trap 1 — SAST vs DAST
**SAST:** analyze code without running it.  
**DAST:** test a running application externally.

## Trap 2 — SCA
Third-party/open-source dependencies → **SCA**.

## Trap 3 — SBOM
SBOM is an inventory of software components. It is not itself a vulnerability scanner.

## Trap 4 — Threat Modeling
Threat modeling belongs primarily in **design**, before deployment.

## Trap 5 — STRIDE
```text
Spoofing → Authentication
Tampering → Integrity
Repudiation → Accountability
Information Disclosure → Confidentiality
Denial of Service → Availability
Elevation of Privilege → Authorization
```

## Trap 6 — Authentication vs Authorization
Authentication proves identity. Authorization determines permitted actions.

## Trap 7 — DevSecOps
DevSecOps does not mean a separate security phase. Security is integrated throughout development and operations.

## Trap 8 — Serverless
Serverless does not mean security responsibility disappears.

## Trap 9 — Secrets
Do not hardcode credentials or API keys into application code or repositories.

## Trap 10 — CI/CD
Automation pipelines can become high-value privileged attack targets.
