# RTO, RPO, and Recovery Objectives

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

## RTO — Recovery Time Objective
Maximum targeted time to restore a service after disruption.

Question:
> **How long can we be down?**

## RPO — Recovery Point Objective
Maximum targeted amount of data loss measured in time.

Question:
> **How much data can we afford to lose?**

## Example
If:
- RTO = 4 hours
- RPO = 30 minutes

The organization aims to restore the service within four hours and lose no more than approximately thirty minutes of data.

## Memory Aid

```text
RTO → TIME to restore
RPO → POINT in time to recover data to
```

## Exam Trap
RTO is about downtime. RPO is about acceptable data loss.
