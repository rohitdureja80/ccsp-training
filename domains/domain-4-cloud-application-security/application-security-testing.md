# Application Security Testing

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐⭐

Application security uses different testing techniques depending on what is being examined and when.

## Major Techniques

| Technique | Examines | Application Running? |
|---|---|---|
| SAST | Source/binary code | No |
| DAST | Running application | Yes |
| IAST | Instrumented running application | Yes |
| SCA | Third-party dependencies | Usually no |

## Key Principle
No single testing technique finds every vulnerability.

A mature program combines multiple techniques throughout the SDLC.

## Exam Thinking
Identify what the question wants inspected:

- Source code → SAST
- Running application externally → DAST
- Runtime behavior with instrumentation → IAST
- Libraries/dependencies → SCA
