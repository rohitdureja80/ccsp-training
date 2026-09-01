# Resilience and Failover

**Priority:** 🔴 Critical  
**Exam Frequency:** ⭐⭐⭐⭐

## Active-Active
Multiple systems or sites simultaneously serve workloads.

Benefits:
- High availability
- Fast failover
- Load distribution

Challenges:
- Cost
- Complexity
- Data consistency

## Active-Passive
One system/site serves workloads while another remains on standby.

Benefits:
- Simpler architecture
- Lower cost

Challenges:
- Slower failover
- Standby capacity may be unused

## Cloud Resilience Techniques
- Multiple availability zones
- Multiple regions
- Load balancing
- Auto scaling
- Replication
- Health checks
- Automated failover

## Exam Thinking
Resilience should be designed according to business RTO/RPO requirements, not simply by choosing the most expensive architecture.
