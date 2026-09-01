# HMAC and Data Integrity

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

HMAC stands for **Hash-based Message Authentication Code**.

It combines a cryptographic hash function with a shared secret key.

## What HMAC Provides
- Integrity
- Authentication of the message source for parties sharing the secret

It does **not** provide confidentiality.

## Conceptual Flow

```text
Message + Shared Secret
          ↓
      HMAC function
          ↓
     Authentication tag
```

The recipient independently calculates the expected HMAC and compares it with the received value.

## HMAC vs Hash
**Hash:** detects changes when the expected hash is trusted.  
**HMAC:** uses a shared secret, providing message authentication as well as integrity.

## Exam Trap
For confidentiality, think **encryption**, not HMAC.
