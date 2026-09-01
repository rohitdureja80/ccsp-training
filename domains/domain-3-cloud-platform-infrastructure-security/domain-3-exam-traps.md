# Domain 3 — Common Exam Traps

**Priority:** 🔴 Critical

## Trap 1 — Control vs Data vs Management Plane
- Control plane → decisions
- Data plane → actual traffic/workload
- Management plane → administration/configuration

## Trap 2 — Metastructure vs Applistructure
Metastructure is the cloud management/foundation layer. Applistructure is the application/workload layer.

## Trap 3 — IDS vs IPS
IDS alerts. IPS can block.

## Trap 4 — Jumpbox
A jumpbox is a hardened administrative gateway, not simply another general-purpose server.

## Trap 5 — IaaS OS Responsibility
In IaaS, the customer generally manages and patches the guest OS.

## Trap 6 — Hypervisor Responsibility
In public cloud, the CSP generally manages the hypervisor and host infrastructure.

## Trap 7 — Geofencing
Location is contextual evidence, not proof of identity.

## Trap 8 — Side Channel
The attacker may infer information without directly reading protected data.

## Trap 9 — Active-Active vs Active-Passive
Active-active serves from multiple nodes/sites at once. Active-passive uses standby capacity.
