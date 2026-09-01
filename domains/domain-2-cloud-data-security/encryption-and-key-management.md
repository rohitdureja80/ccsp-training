# Encryption and Key Management

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Encryption protects confidentiality by transforming plaintext into ciphertext using a cryptographic key.

## Data States
- **At rest:** stored data such as databases, object storage, volumes, and backups.
- **In transit:** data moving between systems, commonly protected with TLS.
- **In use:** actively processed data; specialized approaches such as confidential computing can be relevant.

## Key Management
Includes generation, distribution, storage, rotation, revocation, backup/recovery, and destruction.

## Key Escrow
A copy of an encryption key is held by a trusted recovery mechanism or third party.

**Benefit:** recoverability.  
**Risk:** escrow becomes a high-value target.

## BYOK / HYOK
**BYOK:** customer brings/imports key material into a cloud key-management environment.  
**HYOK:** customer retains control of the key outside the cloud provider's environment.

## Exam Thinking
Encryption is only as strong as the protection of the keys.
