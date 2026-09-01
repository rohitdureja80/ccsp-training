# Domain 2 — Common Exam Traps

**Priority:** 🔴 Critical

## Owner vs Custodian
**Owner:** accountable; determines classification/protection requirements.  
**Custodian:** implements and manages controls.

## HMAC vs Encryption
**HMAC:** integrity + authentication using a shared secret.  
**Encryption:** confidentiality.

## Anonymization vs De-identification
Do not treat them as identical. Anonymization aims to prevent re-identification; de-identification reduces identifying information and may retain residual risk.

## Encryption Does Not Solve Everything
Encryption does not replace IAM, classification, DLP, key management, or retention controls.

## Ephemeral Storage
Temporary storage should not be assumed to provide durable persistence.

## Cloud Provider vs Customer
The provider may operate storage infrastructure, but the customer remains responsible for appropriate data classification, access, configuration, and governance under shared responsibility.

## Data Location
Cloud data can be replicated. Consider residency, sovereignty, jurisdiction, backups, and replicas.

## IRM
IRM goes beyond simply granting access; it can control what an authorized user can do with information.
