# Geofencing and Location-Aware Access

**Priority:** 🟡 Important  
**Exam Frequency:** ⭐⭐⭐

Geofencing applies security policies based on geographic location.

## Uses
- Allow or block access from selected countries/regions
- Trigger MFA
- Raise risk scores
- Detect impossible travel
- Restrict administrative access

## Location Signals
Possible signals include:
- IP geolocation
- GPS
- Mobile network data
- Known corporate locations

## Corroboration
Multiple location signals can be compared to increase confidence. Exact matching is not always appropriate because IP geolocation can be approximate.

## Limitation
VPNs, proxies, Tor, and location spoofing can reduce reliability.

## Exam Thinking
Location should be treated as one contextual signal, not proof of identity.
