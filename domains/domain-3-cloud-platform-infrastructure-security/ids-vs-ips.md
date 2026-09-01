# IDS vs IPS

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

## IDS — Intrusion Detection System
- Detects suspicious activity
- Generates alerts
- Typically does not block traffic
- Often out-of-band

Think:
> **Detect and alert**

## IPS — Intrusion Prevention System
- Detects suspicious activity
- Can block or stop malicious traffic
- Typically sits inline

Think:
> **Detect and prevent**

## Detection Methods
### Signature-based
Matches known attack patterns.

### Anomaly-based
Detects unusual behavior.

## Exam Trap
If the requirement is visibility with minimal traffic disruption, IDS may be preferred.  
If the requirement is automatic blocking, think IPS.
