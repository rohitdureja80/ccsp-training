# SAST, DAST, IAST, and SCA

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

## SAST — Static Application Security Testing
Analyzes application code without executing the application.

### Finds
- Unsafe coding patterns
- Injection risks
- Coding weaknesses
- Potential logic/security flaws

Think:
> **Inside the code**

## DAST — Dynamic Application Security Testing
Tests a running application from the outside.

### Finds
- Runtime vulnerabilities
- Authentication problems
- Input-validation issues
- Exposed application behavior

Think:
> **Attack the running application**

## IAST — Interactive Application Security Testing
Uses instrumentation inside a running application while tests execute.

It combines aspects of static and dynamic analysis.

Think:
> **Observe the application from inside while it runs**

## SCA — Software Composition Analysis
Analyzes third-party and open-source components.

### Finds
- Vulnerable libraries
- Outdated dependencies
- Licensing issues
- Component inventory

SCA is commonly used to help create an **SBOM**.

## Memory Aid

```text
SAST → Source
DAST → Deployed/running
IAST → Instrumented runtime
SCA  → Components/dependencies
```

## Exam Trap
If the question asks which tool is best for identifying a vulnerable open-source library, the answer is generally **SCA**, not SAST.
