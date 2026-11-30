# Exam 2 — Microservices, messaging and databases

44 questions · suggested time 35–50 minutes · no coding or SQL-writing exercises.

Answer without notes or the answer key. Each MCQ has one best answer. Use Sure when confident, Unsure when tentative or guessing, and DK when you do not know at all. DK needs no guessed answer. Confidence is recorded separately from correctness.

Reply in chat: `1-B-Sure, 2-False-Unsure, 3-DK`. For completion questions: `question number-your words-Sure`. Mention Exam 2 at the start. You may send any batch size, including 10 questions at a time. Short answers only; no explanations required.

If wording is unclear, say `question number-Clarify`; it will not be scored as a knowledge failure. A question is unassessed until answered. Java questions assume ordinary Java 21 semantics unless specified; Spring transaction questions use proxy mode and standard defaults unless specified; PostgreSQL-specific claims are explicitly named.

---

### 1. During a network partition, a replicated service must choose between serving every request and preserving linearizable reads/writes. Which interpretation is correct?

A. During the partition, full availability and this consistency guarantee cannot both be maintained  
B. Eventual consistency means every request fails  
C. Partition means splitting a database table  
D. CAP means always choose any two features, even without a partition

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 2. A slow dependency exhausts request threads. Which pairing limits calls during sustained failures and isolates resource usage?

A. B-tree and cache key  
B. Singleton and DTO  
C. Circuit breaker and bulkhead  
D. CQRS and normalization

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 3. A dashboard calls Orders and Payments and joins their responses on demand. What is this approach?

A. Database replication  
B. Two-phase commit  
C. API composition, with latency and partial-failure tradeoffs  
D. Event sourcing

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 4. A RabbitMQ publisher receives a positive publisher confirm. What does that establish?

A. The customer received an email  
B. The message will never be delivered twice  
C. The broker accepted responsibility for the publication under the configured semantics, not that a consumer completed business work  
D. Every queue consumer committed its DB transaction

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 5. A Kafka topic has no business events for a week and consumer lag is zero. Which conclusion is justified?

A. The consumer must be broken  
B. No backlog is visible; use independent health or synthetic signals to establish end-to-end health  
C. The consumer is definitely healthy  
D. The producer is definitely healthy

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 6. Notification and Audit must each receive the retained event stream independently. What fits a standard Kafka consumer-group design?

A. Separate consumer groups; ordering is per partition  
B. One group with more consumers guarantees global order  
C. One shared group and assume each member sees every record  
D. Delete records as soon as either service reads them

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 7. A payload is permanently invalid. Which policy is best?

A. Retry immediately forever  
B. Acknowledge before recording any evidence  
C. Record the failure and route to a dead-letter path; reserve bounded backoff with jitter for retryable failures  
D. Increase every consumer timeout

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 8. Complete: controlling RabbitMQ unacknowledged deliveries with consumer ______ helps limit in-flight work; the broader flow-control concept is ______.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 9. True or false: routing writes to a primary and reads to an identical replica is, by itself, proof that a system uses CQRS.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 10. In an event-sourced system, which statement is correct?

A. Events are the source of truth; snapshots can accelerate rehydration, and projections may lag  
B. Replaying events should always resend historical customer emails  
C. CQRS requires event sourcing in every case  
D. A snapshot replaces the need to retain the relevant event history by definition

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 11. An order must be saved and its event must not be lost if the process crashes after DB commit. What fits?

A. Publish first, then save the order without recovery  
B. Call the broker inside a local transaction and assume atomicity  
C. Use two unrelated writes and increase the timeout  
D. Save order and outbox row in one DB transaction; relay committed events with retries

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 12. A relay publishes successfully then crashes before marking the row sent. What should the design expect?

A. Exactly-once publication without further work  
B. Possible duplicate publication; stable event IDs and idempotent consumers  
C. Automatic rollback of the broker publication  
D. Guaranteed loss of the committed order

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 13. A consumer updates its DB and records event IDs. Which boundary prevents a duplicate DB effect reliably?

A. Check in memory only  
B. Commit the marker before attempting the update  
C. Use a unique event-ID constraint and commit marker plus business effect atomically  
D. Commit the effect then record the ID in a later transaction

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 14. Several services own separate databases and a completed reservation may need a business reversal after payment fails. Which statement is best?

A. A compensation erases all evidence that an action occurred  
B. Saga provides automatic isolation identical to one ACID transaction  
C. Saga coordinates local transactions and compensations; 2PC coordinates a distributed commit and has different coupling/availability costs  
D. 2PC means two HTTP calls

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 15. Two relay pods must divide pending work. What can coordinate claims?

A. A local boolean in each pod  
B. A different Java thread name per pod  
C. A DB-backed claim/lease or suitable row-locking protocol, while still allowing for redelivery  
D. Only a longer polling interval

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 16. Sales and Support use Customer with different meanings. What concept defines where a model and its language are consistent?

A. Thread pool  
B. Singleton  
C. Database index  
D. Bounded context

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 17. An order must preserve invariants among its line items when it changes. What is the primary role of an aggregate?

A. Replace database transactions everywhere  
B. Define a consistency boundary accessed through its aggregate root  
C. Share all entities across services  
D. Mirror every table in one object graph

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 18. A cache-aside entry is missing but the DB row exists. What should a normal read do?

A. Recreate the customer with a new ID  
B. Delete the DB row  
C. Return not found automatically  
D. Read the DB and optionally populate the cache

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 19. A popular cache entry expires and thousands of requests rebuild it simultaneously. Which mitigation fits?

A. Increase response payload size  
B. Synchronize on different monitors in every request  
C. Coalesce rebuilds or use a suitable distributed coordination strategy, with expiry jitter/stale serving where acceptable  
D. Remove all expiries forever

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 20. A large import needs checkpoints, restartability, and chunk processing. Which tool category fits most directly?

A. Only a cache provider  
B. Batch-processing framework; a scheduler alone does not supply all restart semantics  
C. Only an in-memory timer  
D. Only an HTTP load balancer

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 21. For large user-uploaded videos, which architecture reduces application-server bandwidth?

A. Proxy every byte through the app and call it a direct upload  
B. Store permanent cloud secret keys in the browser  
C. Authorize an upload session and issue scoped, short-lived presigned object-storage URLs  
D. Put video bytes into every API response

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 22. A pod is alive but cannot serve traffic during startup. Which distinction matters?

A. Readiness controls eligibility for traffic; liveness can trigger restart when unhealthy  
B. Readiness should always kill the process  
C. Liveness confirms every business event was processed  
D. Both probes guarantee zero downtime

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 23. A new version initially receives 5% of traffic, with expansion gated by metrics. Which strategy is this?

A. Recreate  
B. Backup restoration  
C. Canary  
D. Blue-green by definition

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 24. True or false: blue-green keeps two environments for traffic switching, while a feature flag can independently control whether deployed code is exposed.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 25. A worker may have exactly one role per project. Which uniqueness rule enforces that limit on assignment rows?

A. UNIQUE(role_id)  
B. UNIQUE(project_id)  
C. UNIQUE(worker_id, project_id)  
D. UNIQUE(worker_id, project_id, role_id)

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 26. Why normalize relational data, and when might denormalization be justified?

A. To guarantee every query is fast  
B. To eliminate all joins at any cost  
C. To make foreign keys unnecessary  
D. To reduce redundancy/anomalies; selectively duplicate for measured read needs with a consistency plan

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 27. What distinguishes a window function from ordinary GROUP BY aggregation?

A. A window function physically partitions the table  
B. Window functions require sharding  
C. GROUP BY always preserves all original rows  
D. It can compute over related rows while preserving individual result rows

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 28. Which statement is correct?

A. COUNT(column) and COUNT(*) are always identical with an outer join  
B. A CTE always stores a permanent table  
C. WHERE filters grouped aggregates after HAVING  
D. WHERE filters rows before grouping; HAVING filters groups; COUNT(column) ignores nulls

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 29. Which statement about PostgreSQL B-tree indexes is accurate?

A. Every query with an index must use it  
B. They maintain ordered keys and cost writes/storage; an index-only scan also depends on visibility information  
C. They have no write cost  
D. INCLUDE columns guarantee zero heap access in every case

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 30. A common query filters tenant_id by equality, then a created_at range and ordering. Which principle guides an initial B-tree candidate?

A. Column order never matters  
B. Always put the least used column first  
C. Add every column as a leading key  
D. Align leading keys with predicates/order, then verify the actual plan and write cost

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 31. A query is slow and estimated row counts differ greatly from actual counts. What is a useful next step?

A. Only increase Java heap  
B. Investigate statistics, selectivity, joins, buffers and waits; remember EXPLAIN ANALYZE executes the statement  
C. Assume any sequential scan is wrong  
D. Force every index blindly

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 32. True or false: a sequential scan can be cheaper than an index scan when a query needs a large fraction of a table.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 33. Complete: reading another transaction’s uncommitted data is a ______ read; seeing a changed value when rereading a row is a ______ read.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 34. Which PostgreSQL-specific statement is correct?

A. Repeatable Read prevents every serialization anomaly  
B. Read Uncommitted permits dirty reads  
C. Serializable never needs retries  
D. Read Uncommitted behaves as Read Committed; Repeatable Read prevents phantoms but can still allow serialization anomalies

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 35. Two transfers acquire the same account locks in opposite order. What reduces deadlocks and handles remaining ones?

A. Hold locks while waiting for user input  
B. Use synchronized in unrelated pods  
C. Retry only the final statement inside the aborted transaction  
D. Consistent lock ordering, short transactions, and bounded whole-transaction retry after a deadlock abort

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 36. True or false: in PostgreSQL, an UPDATE in autocommit mode runs outside any transaction, and SELECT FOR UPDATE blocks every ordinary MVCC read.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 37. Which distinction is correct?

A. A normal view always stores its query results  
B. A trigger is only client-side code  
C. A normal view stores a query definition; a materialized view stores results that need refreshing  
D. A materialized view is always fresh without maintenance

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 38. An events table is partitioned by month on event_time. Which query is best positioned to benefit from partition pruning?

A. A query with no date constraint  
B. Every query benefits equally  
C. A query whose date predicate lets the planner exclude irrelevant months  
D. Only queries that sort customer names

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 39. A tenant-based shard key creates one extremely hot tenant. What is the main lesson?

A. Hashing guarantees perfectly balanced workload for all key choices  
B. More replicas automatically distribute all primary writes  
C. Shard-key design must consider skew, large tenants, rebalancing, and cross-shard access  
D. Every tenant must share one JVM

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 40. A user saves data then immediately reads a lagging replica. Which approach provides the simplest reliable read-your-writes behavior for that read?

A. Route it to the primary that accepted the write  
B. Read any replica because commit means all replicas replayed  
C. Set a per-pod global boolean  
D. Sleep an arbitrary fixed duration and assume certainty

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 41. Which mapping is the most accurate?

A. Sharding only adds backups  
B. Read replicas can spread reads; partitioning organizes data; sharding distributes subsets across nodes  
C. Replication always splits unique data across primaries  
D. Partitioning always means multiple servers

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 42. An accidental delete has reached every replica. What is needed for recovery?

A. More consumer threads  
B. A cache restart  
C. Only switch to a replica  
D. A tested backup/recovery process, potentially base backup plus archived WAL for point-in-time recovery

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 43. Complete: CDC stands for ______. A live migration typically needs an initial ______, capture of ongoing changes, validation, and a controlled cutover.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 44. A legacy system is replaced route by route while both implementations coexist. Which approach fits?

A. A database deadlock  
B. A JVM garbage-collection strategy  
C. A required big-bang rewrite  
D. Strangler Fig, with explicit routing, compatibility, and rollback planning

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

## Additional distributed concurrency and messaging questions

### 45. A Kafka consumer commits its business database transaction, then crashes before committing the offset. On restart, the event is delivered again. What design expectation is correct?



A. Exactly-once execution is automatic  
B. Duplicate delivery is possible; make the consumer idempotent or deduplicate transactionally  
C. Kafka deletes the database row  
D. The producer confirm prevents redelivery

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 46. A database transaction updates an order and must publish OrderCreated without a dual-write loss window. Which pattern is most appropriate?



A. Transactional outbox  
B. Cache-aside  
C. Circuit breaker  
D. Read-through cache

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 47. Two scheduler instances query the same due jobs from a sorted set, then separately remove and enqueue them. What is the main risk?



A. A SQL phantom read only  
B. Both schedulers may enqueue the same job; claim and transfer need atomic coordination  
C. Redis automatically serializes the whole workflow  
D. The sorted set guarantees a single scheduler

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 48. A worker processes a message successfully but crashes before acknowledging it. What should an at-least-once queue design expect?



A. The job is permanently lost  
B. The broker always knows the external side effect committed  
C. The job may be delivered again, so the handler must be idempotent  
D. The broker rolls back the database automatically

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 49. A Redis Stream consumer group has delivered an entry, but the worker died before XACK. Which mechanism helps another worker recover the pending entry after it has been idle long enough?



A. XADD  
B. XAUTOCLAIM  
C. PUBLISH  
D. FLUSHALL

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 50. A former leader pauses, loses its lease, and resumes after another leader is elected. What helps prevent the stale leader from writing?



A. A longer client timeout  
B. A fencing token checked by the protected resource  
C. A local synchronized method  
D. A cache TTL alone

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

