# Control Plane, Data Plane, and Management Plane

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

## Control Plane
The control plane makes decisions about how services operate.

Examples:
- Routing decisions
- Policy decisions
- Orchestration logic
- Scheduling

Think:
> **Decides what should happen**

## Data Plane
The data plane handles the actual user or application traffic.

Examples:
- Forwarding packets
- Processing application requests
- Moving user data

Think:
> **Carries the actual workload traffic**

## Management Plane
The management plane is used by administrators and automation to configure and manage cloud resources.

Examples:
- Administrative portals
- Management APIs
- Configuration interfaces
- Automation tools

Think:
> **Configures and administers the environment**

## Why Separation Matters
Compromise of the management or control plane can have broad impact because those planes influence many resources.

## Exam Trap
Do not confuse traffic forwarding with administration:
- Forwarding/processing traffic → data plane
- Configuring resources → management plane
- Making operational control decisions → control plane
