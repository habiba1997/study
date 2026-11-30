# Microservices and system-design patterns — domain gap

**Status:** Explicitly requested A-to-Z learning topic. This file separates reusable patterns from the ten company case-study headings supplied in the system-design post. The case studies are prompts for research and reasoning, not a canonical list of design patterns.

## 1. Core microservice patterns

### Service decomposition and boundaries
- **Bounded context:** model and language are consistent within a domain boundary.
- **Decompose by business capability/domain:** avoid splitting solely by technical layer.
- **Database per service:** service owns its data; sharing a database schema couples deployments and invariants.
- **API composition:** aggregate responses from multiple services; simple but adds runtime fanout and latency.
- **CQRS:** separate command model from query model when their needs differ; adds synchronization complexity.
- **Event sourcing:** persist state changes as events; supports history/replay but requires schema evolution and projections.
- **Strangler Fig:** migrate legacy functionality route by route while old and new systems coexist.

### Communication and integration
- **Synchronous request/response:** straightforward response semantics, but caller inherits latency and availability dependency.
- **Pub/Sub:** broadcast events to subscribers; distinguish ephemeral Redis Pub/Sub from retained logs/queues.
- **Message queue / competing consumers:** each work item normally handled by one worker in a group.
- **Transactional outbox:** atomically store business state and event intent; relay later, usually at least once.
- **Inbox/idempotent consumer:** record processed message IDs in the same transaction as business effect.
- **Saga:** coordinate local transactions with compensating actions; orchestration versus choreography.
- **Anti-corruption layer:** translate external model into local domain model.
- **CDC:** capture committed DB changes for downstream integration; avoid treating raw table changes as stable domain contracts without design.

### Resilience and traffic
- **Timeout and deadline:** bound waiting; propagate remaining budget.
- **Retry with exponential backoff and jitter:** retry transient errors only, with bounded attempts and idempotent operation.
- **Circuit breaker:** closed/open/half-open; stops calls to failing dependency and probes recovery.
- **Bulkhead:** isolate pools/concurrency to contain failures.
- **Rate limiting/admission control:** bound request rate and queue growth.
- **Load shedding/backpressure:** reject or slow work before saturation.
- **Fallback:** provide degraded behavior only if semantically safe; never claim a failed write succeeded.
- **Health/readiness/liveness:** distinguish process alive from ready to receive traffic.

### Data and consistency
- **Saga vs 2PC:** compensation and eventual consistency versus coordinated distributed commit.
- **Read replicas:** scale reads but may lag; design read-your-writes.
- **Sharding/partitioning:** distribute data and workload; choose shard key based on access patterns and skew.
- **Consistent hashing:** limit remapping when nodes change; virtual nodes improve balance.
- **Leader election/consensus:** agree on active coordinator/leader; use epochs and fencing to reject stale leaders.
- **Distributed lock:** coordination primitive with lease and failure assumptions; not a substitute for resource-side fencing.
- **Idempotency key:** deduplicate repeated client commands and retries.
- **Outbox/inbox:** solve dual-write and duplicate-consumption boundaries.
- **Cache-aside and invalidation:** freshness and stale-refill races must be explicit.

### Operations and deployment
- **Observability:** logs, metrics and traces; correlate across HTTP and messaging.
- **Distributed tracing:** trace context propagation, spans and sampling.
- **Canary:** gradually expose a new version and gate rollout on metrics.
- **Blue-green:** two environments with controlled traffic switch.
- **Feature flag:** control behavior exposure independently of deployment.
- **Cell-based architecture / blast-radius control:** partition tenants/workloads into bounded failure domains.
- **Capacity planning and overload protection:** estimate throughput, concurrency, tail latency and headroom.
- **Durable execution:** persist workflow progress and recover after worker/process failure.
- **Batch versus stream processing:** bounded scheduled work versus continuous event processing.
- **Production traffic replay/shadowing:** validate with sanitized representative traffic and isolated side effects.

## 2. Ten case-study topics from the supplied post

These are the exact topic labels supplied, not claims that the companies use one specific implementation. Read the original linked article before quoting architectural details.

| Company | Case-study topic | Questions to investigate |
|---|---|---|
| Shopify | Transactions and lock contention | What invariant is protected? Which lock/transaction boundary? How are deadlocks and hot rows handled? |
| Netflix | Durable execution | How is workflow progress persisted? What happens after worker restart? How are side effects idempotent? |
| Uber Eats | Sharding and query locality | What is the shard key? Which reads are colocated? How are hot tenants and cross-shard queries handled? |
| Google | Blast-radius control | What is the failure domain? How do cells, staged rollout and isolation limit impact? |
| OpenAI | Overload protection and workload isolation | How are queues, concurrency, admission and priorities bounded? What is shed under overload? |
| Spotify | Precomputation and capacity planning | What is computed ahead? How fresh must it be? How are peak demand and capacity estimated? |
| Cloudflare | Cache representation and memory locality | What data representation reduces memory/CPU cost? What are cache locality and hit-rate trade-offs? |
| Pinterest | Batch and stream processing | Which work is batch versus streaming? How are late events, retries and checkpoints handled? |
| Discord | Distributed tracing | How is context propagated across services? How do traces diagnose tail latency? |
| Airbnb | Production workload replay | How is traffic captured/sanitized/replayed? How are side effects isolated and correctness compared? |

## 3. Architecture interview method

For every design, state:
1. Functional requirements and explicit non-goals.
2. Scale assumptions: users, RPS, payload, read/write ratio, peak, growth.
3. API and data model, ownership and invariants.
4. High-level components and request/event flows.
5. Storage, indexes, partitioning and cache policy.
6. Consistency, ordering, idempotency and transaction boundaries.
7. Failure modes, retries, timeouts, overload and recovery.
8. Security, tenancy and data isolation.
9. Observability, SLOs, capacity and cost.
10. Alternatives and trade-offs; explain what changes if assumptions change.

## 4. Interview questions

1. How do you choose a microservice boundary?
2. Why should each service own its data?
3. Compare API composition and CQRS.
4. When is event sourcing justified?
5. Explain Saga orchestration versus choreography.
6. Why does the outbox still allow duplicate publishing?
7. Compare queue, pub/sub and retained event log.
8. Design rate limiting across multiple service instances.
9. How do circuit breaker, retry and bulkhead complement one another?
10. How do you prevent a stale leader from writing?
11. How do you select a shard key and handle a hot partition?
12. Design read-your-writes with replica lag.
13. Compare canary, blue-green and feature flags.
14. How do you limit blast radius?
15. Explain one of the ten case studies with verified evidence and explicit trade-offs.

## 5. Hands-on sequence

1. Build two Spring Boot services with REST and a timeout; add circuit breaker, retry and bulkhead.
2. Add Kafka or RabbitMQ event flow with outbox and idempotent inbox consumer.
3. Implement Saga orchestration for reservation/payment with compensations.
4. Build cache-aside Redis integration and test stale-refill race.
5. Add tenant-aware rate limiting across two instances.
6. Add OpenTelemetry trace propagation across HTTP and message consumer.
7. Simulate replica lag, duplicate delivery and worker crash.
8. Write a design document for one case study only after reading the original article; separate article facts from your own assumptions.

## Source basis

The ten company/topic pairs follow the system-design post supplied by Habiba. The post presents these as real-world case studies, not ten named design patterns. The broader reusable pattern catalogue is additional study guidance and should be evaluated against requirements rather than memorized as a universal checklist.
