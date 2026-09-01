# Logging, Monitoring, and SIEM

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Logs provide evidence about cloud activity.

## Important Log Sources
- Authentication events
- Administrative activity
- API calls
- Network flows
- Application events
- Operating-system events
- Database activity
- Security alerts
- Cloud control-plane events

## SIEM
Security Information and Event Management (SIEM) systems collect and correlate security information from multiple sources.

Typical functions:
- Centralized log collection
- Correlation
- Alerting
- Search
- Dashboards
- Incident investigation

## Cloud Challenges
Resources may disappear before investigators examine them. Logs should therefore be exported or centralized outside ephemeral workloads.

## Log Security
Protect:
- Integrity
- Availability
- Access
- Retention
- Time synchronization

## Exam Thinking
If a resource is ephemeral, **capture the evidence before the resource disappears**.
