# Domain 5 — Common Exam Traps

**Priority:** 🔴 Critical

## Trap 1 — Incident Response
Preparation occurs before detection, containment, eradication, and recovery.

## Trap 2 — Containment vs Eradication
**Containment:** stop spread/limit damage.  
**Eradication:** remove the cause.

## Trap 3 — RTO vs RPO
**RTO:** acceptable restoration time.  
**RPO:** acceptable data loss measured in time.

## Trap 4 — Backup vs Replication
Replication is not automatically a backup. Corruption can replicate too.

## Trap 5 — Backup Testing
Having backups does not prove they can be restored. Recovery must be tested.

## Trap 6 — Forensics
Preserve evidence and chain of custody. Avoid unnecessarily altering evidence.

## Trap 7 — Patch Responsibility
Patch responsibility depends on IaaS/PaaS/SaaS.

## Trap 8 — Configuration Drift
A running resource may no longer match its approved IaC template.

## Trap 9 — BC vs DR
BC keeps critical business functions operating. DR restores technology.

## Trap 10 — Shared Administrator Accounts
Shared credentials weaken accountability.

## Trap 11 — Cloud Evidence
Ephemeral systems may disappear. Centralized logs and snapshots are important.

## Trap 12 — Automation
Automation improves consistency but can magnify mistakes and compromise.
