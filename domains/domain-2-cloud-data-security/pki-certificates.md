# PKI and Digital Certificates

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Public Key Infrastructure (PKI) provides mechanisms for managing digital certificates and public-key trust.

## Digital Certificates
A certificate binds an identity to a public key and is digitally signed by a trusted certificate authority.

Common information includes:
- Subject/identity
- Public key
- Issuer
- Validity period
- Serial number
- Signature
- Extensions

## Certificate Validation
A relying party generally verifies:
1. The chain leads to a trusted root.
2. The certificate is within its validity period.
3. It is appropriate for the intended use.
4. The identity matches.
5. It has not been revoked, where applicable.

## Exam Mental Model
**Private key → secret**  
**Public key → distributed**  
**CA → establishes trust by signing certificates**
