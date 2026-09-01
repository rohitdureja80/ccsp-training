# Ephemeral Storage

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

Ephemeral storage is temporary storage associated with a compute resource. Its contents may be lost when the underlying instance or host is stopped, terminated, or otherwise removed, depending on the service.

## Security Concerns
- Data persistence
- Confidential data exposure
- Secure cleanup
- Backup requirements
- Recovery requirements

## Uses
- Temporary files
- Caches
- Scratch data
- Processing workloads

## Exam Trap
If data must survive termination of a compute instance, ephemeral storage is generally not the appropriate authoritative storage location.
