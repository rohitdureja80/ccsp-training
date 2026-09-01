# Domain 2 — High-Yield Review

## 🔴 Critical

| Concept | Priority | Exam Frequency |
|---|---|---|
| Data classification | 🔴 | ⭐⭐⭐⭐⭐ |
| Data lifecycle | 🔴 | ⭐⭐⭐⭐⭐ |
| Encryption & key management | 🔴 | ⭐⭐⭐⭐⭐ |
| PKI & certificates | 🔴 | ⭐⭐⭐⭐⭐ |
| Certificate hierarchy | 🔴 | ⭐⭐⭐⭐⭐ |
| HMAC | 🔴 | ⭐⭐⭐⭐ |
| Anonymization vs de-identification | 🔴 | ⭐⭐⭐⭐ |
| Cloud storage security | 🔴 | ⭐⭐⭐⭐ |
| DLP | 🔴 | ⭐⭐⭐⭐ |
| Ephemeral storage | 🔴 | ⭐⭐⭐⭐ |

## 🟡 Important
- Data discovery
- Data residency and sovereignty
- Data masking
- Information Rights Management
- Retention and destruction

## Must-Know Mental Models

### Data Roles
```text
Owner
  ↓
Accountable / classification / requirements

Custodian
  ↓
Implements / manages controls
```

### Cryptography
```text
Encryption → Confidentiality
Hash → Integrity / fingerprint
HMAC → Integrity + message authentication
Digital signature → Integrity + authentication/non-repudiation
PKI → Certificate-based trust
```

### Data Transformation
```text
Masking → Obscure data
Tokenization → Replace value with token
De-identification → Reduce linkage to identity
Anonymization → Aim to prevent re-identification
```

## Cross-Domain Connections
- Domain 1 → Shared responsibility and cloud architecture
- Domain 3 → Storage infrastructure, virtualization, network security
- Domain 4 → Application/API handling of data
- Domain 5 → Backup, recovery, incident response
- Domain 6 → Privacy, contracts, regulatory requirements
