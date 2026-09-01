# Domain 3 — High-Yield Review

## 🔴 Critical

| Concept | Priority | Exam Frequency |
|---|---|---|
| Virtualization & hypervisor security | 🔴 | ⭐⭐⭐⭐⭐ |
| Network segmentation | 🔴 | ⭐⭐⭐⭐⭐ |
| Control/Data/Management planes | 🔴 | ⭐⭐⭐⭐⭐ |
| Metastructure vs applistructure | 🔴 | ⭐⭐⭐⭐ |
| Traffic inspection | 🔴 | ⭐⭐⭐⭐ |
| IDS vs IPS | 🔴 | ⭐⭐⭐⭐ |
| Identity assurance | 🔴 | ⭐⭐⭐⭐ |
| Active-active vs active-passive | 🔴 | ⭐⭐⭐⭐ |
| Side-channel attacks | 🔴 | ⭐⭐⭐⭐ |
| Infrastructure hardening | 🔴 | ⭐⭐⭐⭐ |

## 🟡 Important
- Jumpboxes / bastion hosts
- Geofencing
- Management API security
- Location-aware access

## Must-Know Mental Models

### Planes
```text
Control Plane → Decides
Data Plane → Carries
Management Plane → Configures
```

### Architecture Layers
```text
Metastructure → Cloud foundation / management fabric
Applistructure → Applications / workloads
```

### Detection
```text
IDS → Detect + Alert
IPS → Detect + Block
```

### Availability
```text
Active-Active → Multiple nodes/sites serving
Active-Passive → One active, one standby
```

### Administrative Access
```text
Admin
  ↓
Jumpbox / Bastion
  ↓
Private workload
```

## Cross-Domain Connections
- Domain 1 → Shared responsibility, Zero Trust
- Domain 2 → Storage security, encryption, ephemeral data
- Domain 4 → Application/API security
- Domain 5 → Monitoring, logging, incident response, DR
- Domain 6 → Compliance and audit requirements
