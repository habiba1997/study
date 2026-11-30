# Redis as a queue and scheduler — technical study gap

**Status:** Requested learning gap; conceptual and hands-on depth not yet assessed. This is a substantial backend topic, not just a Redis command list.

## 1. Start with the mental model

Redis is an in-memory data-structure server. It is not intrinsically a job scheduler or a full message broker with one built-in queue abstraction. Applications compose Redis primitives into queue and scheduling patterns, or use a job library (for example BullMQ, Sidekiq, Celery, RQ, Asynq, Redisson) that implements those patterns.

A typical flow:

1. An API receives a request and validates it.
2. The producer stores a job payload or job ID in Redis.
3. One or more worker processes wait for or claim work.
4. A worker executes the task outside the Redis command itself.
5. The worker records success/failure and acknowledges or removes the queue entry.
6. A retry/recovery process handles jobs abandoned by crashed workers; a scheduler moves delayed jobs to a ready queue when due.

Redis stores coordination and job state. It does **not** execute Java code, wake a Spring method by itself, or guarantee exactly-once business effects.

## 2. Queue fundamentals

A queue separates the producer (creates work) from the consumer/worker (executes work). This smooths bursts, limits concurrent processing, reduces request latency and decouples services.

Core vocabulary:
- **Producer / enqueue:** writes a job.
- **Consumer / worker / dequeue:** claims a job for execution.
- **Ready / pending queue:** jobs waiting to be claimed.
- **In-flight / processing:** jobs claimed but not yet acknowledged.
- **Acknowledgement (ACK):** confirms successful handling.
- **Visibility timeout / lease:** period after claim during which a job is considered owned; expired work can be reclaimed.
- **At-most-once:** a job may be lost but is not redelivered.
- **At-least-once:** a job is retried/re-delivered until acknowledged; duplicates are possible.
- **Exactly-once effect:** usually an application-level outcome built with idempotency/transactions, not a guarantee that the worker executes once.
- **Dead-letter queue (DLQ):** stores jobs that exhausted retry policy for inspection or replay.
- **Poison message:** repeatedly fails due to its payload or deterministic bug.
- **Backpressure:** limits production/admission when workers cannot keep up.
- **Concurrency / prefetch:** how many jobs a worker may hold or execute simultaneously.

A queue is not the same as pub/sub broadcast: a work item is normally assigned to one worker in a worker pool, while pub/sub sends an ephemeral notification to currently connected subscribers.

## 3. Redis data structures used to build queues

### Lists — simple FIFO queue

- `LPUSH queue job` adds at one end.
- `BRPOP queue 0` blocks until a job is available at the other end.
- Pairing left-push with right-pop gives FIFO behavior.
- `BRPOPLPUSH` (older pattern) or `BLMOVE` can atomically move a job from ready to processing, avoiding the gap between pop and recording that it is in flight.

A naïve `RPOP`/ `LPOP` removes a job before work completes. If the worker crashes after dequeue, the job can disappear. A processing list plus visibility timeout/reclaimer improves recovery, but the application must implement ownership, timestamps, retry count, cleanup and atomic transitions. Lists are useful for simple queues, but become more involved for multiple consumers, acknowledgements and operational visibility.

### Streams — durable event log and consumer groups

Important commands:
- `XADD jobs * type email jobId 123`: append an entry to a stream.
- `XGROUP CREATE jobs workers $ MKSTREAM`: create a consumer group.
- `XREADGROUP GROUP workers worker-1 COUNT 10 BLOCK 5000 STREAMS jobs >`: read new entries as this consumer.
- `XACK jobs workers <entry-id>`: acknowledge after successful processing.
- `XPENDING jobs workers`: inspect in-flight, unacknowledged entries.
- `XAUTOCLAIM jobs workers worker-2 60000 0-0 COUNT 10`: claim sufficiently idle pending entries from a failed/slow consumer.
- `XRANGE` / `XREVRANGE`: inspect or replay ranges; `XTRIM` bounds retention.

A consumer group distributes entries among workers in that group. A different consumer group can independently receive the same stream for a separate purpose. The Pending Entries List (PEL) tracks delivered but unacknowledged messages. ACK only after the business operation has succeeded and its state is safely recorded.

Streams support at-least-once processing patterns, not exactly-once side effects. A worker may finish a payment and crash before `XACK`; another worker can reclaim and retry it. The payment operation therefore needs an idempotency key or durable deduplication record.

### Sorted sets — delayed jobs and due-time scheduling

A sorted set (`ZSET`) stores a member with a numeric score and keeps members ordered by score. For scheduling, use a Unix epoch timestamp in milliseconds as the score:

- `ZADD delayed 1790000000000 job-123`: schedule a job for a due timestamp.
- A scheduler polls for scores less than or equal to the current time using `ZRANGEBYSCORE delayed -inf now LIMIT 0 100`.
- Due jobs are transferred to a ready queue/stream.

**Critical race:** reading due members and then removing them in a separate command can let two scheduler instances enqueue the same job. Claim/removal and enqueue must be atomic (for example, a carefully designed Lua script or Redis Function), or use a mature queue library. The transfer should be idempotent because retries and failover can still produce duplicates.

A sorted set is an ordered index, not an executing timer. A scheduler worker must wake/poll, identify due entries, claim them safely and enqueue them. Poll interval controls scheduling latency versus Redis load.

### Hashes / strings — job metadata and coordination

Store a job record separately from the queue entry, for example:
- `job:{id}`: status, payload reference, attempts, createdAt, runAt, startedAt, completedAt, lastError.
- `SET lock:job:{id} worker-1 NX PX 30000`: acquire a time-bounded lock if absent.
- `EXPIRE job:{id} 604800`: expire retained metadata after a chosen period.

A lock needs safe release: delete only if the stored owner token still matches. A lease can expire while a paused worker is still running; for critical writes, use fencing tokens or a database-side conditional update. A lock alone does not make external side effects exactly once.

## 4. How a delayed scheduler works end to end

Example: send a reminder at a user-selected time.

1. API validates the requested time and creates a unique job ID.
2. Persist the job metadata and add its ID to a `scheduled` sorted set with `runAtEpochMillis` as score.
3. A scheduler process blocks/sleeps until next poll (or uses a notification as a wake-up hint), then queries due IDs.
4. Atomically claim each due ID and transfer it to a ready list/stream. Avoid a separate read-then-delete race.
5. Worker consumes the ready job, checks cancellation and idempotency, executes the reminder and records the result.
6. On success, mark complete and acknowledge/remove the queue entry.
7. On transient failure, schedule a retry with bounded exponential backoff and jitter; on permanent failure or exhausted attempts, move to a DLQ.
8. A cleanup policy expires old job payloads and metadata only after the required audit/replay period.

The scheduler and worker are separate responsibilities:
- **Scheduler:** decides *when* a job becomes eligible.
- **Queue:** holds work that is ready to be processed.
- **Worker:** decides *how* the task is executed and reports its outcome.

For recurring work, store the recurrence rule/time zone and calculate the next occurrence after each run. Decide what happens after downtime: skip missed runs, run once, or catch up all missed occurrences. Handle daylight-saving transitions and prevent two scheduler nodes from creating the same occurrence. A cron expression is a rule, not itself a durable execution record.

## 5. Redis queue versus Redis Streams versus Pub/Sub

| Requirement | Candidate | Important caveat |
|---|---|---|
| Simple transient work queue | List + blocking pop | Recovery/ACK/retry must be designed |
| Multiple workers, ACK and reclaim | Streams + consumer group | PEL, retention, idempotency and recovery need operations |
| Delayed execution / due-time index | Sorted set + atomic transfer | Sorted set alone does not execute tasks |
| Ephemeral broadcast / cache invalidation | Pub/Sub | At-most-once; disconnected subscriber misses message |
| Reliable background jobs with retry, repeat, priority and UI | Mature queue library on Redis | Understand its storage, lock, retry and version semantics |

Do not confuse Redis Pub/Sub with Streams. Pub/Sub is at-most-once and has no message history or consumer acknowledgement. Streams persist entries and support consumer groups, ACK, pending entries and reclaim. A work queue typically assigns each job to one worker; a stream can also fan out the same history to independent consumer groups.

## 6. Reliability: the interview-level questions

### What if the worker crashes?
The job must remain discoverable as in-flight/pending and become eligible for reclaim after a visibility timeout/idle threshold. The timeout must exceed normal processing time or be extended by a heartbeat. Reclaim may cause concurrent duplicate work if a slow worker is still alive.

### What if it succeeds but crashes before ACK?
The message is delivered again. Make the handler idempotent: persist a unique job/event ID with the business result, use a unique constraint or conditional state transition, and return the prior result for a duplicate.

### What if the scheduler crashes?
Scheduled entries should remain in Redis until atomically claimed/transferred. Another scheduler instance must resume. A due-job scan must be repeatable and safe.

### What if Redis restarts or fails over?
Redis is in-memory first, so durability depends on persistence and replication configuration. RDB snapshots and AOF have different recovery/performance trade-offs. Replication is normally asynchronous; failover can lose acknowledged writes in some failure scenarios. Define acceptable loss and recovery objectives, configure persistence appropriately, test restore/failover, and do not claim Redis alone guarantees zero data loss.

### What if Redis is unavailable?
Decide whether producers reject requests, persist to a database/outbox for later enqueue, or degrade a non-critical feature. Avoid unbounded in-process fallback queues. Monitor queue depth and age, worker throughput, pending count, reclaim count, retry rate, DLQ size, scheduler lag, Redis memory and persistence health.

### What about ordering?
FIFO enqueue order does not imply global completion order with multiple workers: a later job can finish first. Partition/serialize by business key when per-entity order is required. Retries and delayed jobs can also change observed order.

### What about memory growth?
Set retention for completed metadata and stream history; bound payload size and queue depth; use references to object storage for large payloads. Monitor memory and eviction policy. Do not allow an eviction policy to silently remove work that must be processed.

### What about locks?
Use owner tokens and compare-and-delete release; renew leases where needed; account for pauses and network partitions. For correctness-critical resource updates, use fencing tokens or a database condition/version rather than trusting a Redis lock alone.

## 7. Spring Boot / Java implementation map

Study these layers separately:
1. **Redis client:** Spring Data Redis with Lettuce (common Spring Boot integration) or Jedis. Understand connection factory, serializer, template and transaction/script execution.
2. **Producer service:** validates command, creates a job ID, persists business intent (often an outbox in the relational database) and enqueues.
3. **Scheduler component:** periodically claims due ZSET members using an atomic script/function and moves them to a ready stream/list.
4. **Worker:** a managed background loop or listener consumes jobs, invokes a handler, records result, acknowledges only after success.
5. **Retry/DLQ policy:** classifies transient versus permanent failures; max attempts, backoff, jitter, alerting and replay tooling.
6. **Observability:** structured job ID logs, trace propagation, queue age/depth, processing duration and failure metrics.
7. **Shutdown:** stop accepting new work, finish or safely relinquish in-flight work, close Redis connections.

Spring `@Scheduled` is a local trigger that runs code in each application instance unless coordinated. It is not a distributed scheduler by itself. Multiple app replicas can all execute the same scheduled method. Use a distributed claim/lease or a scheduler framework with clustering/persistence if exactly one scheduled trigger is required. Spring scheduling can wake a Redis poller, but Redis data structures provide the shared schedule/queue state.

## 8. Redis scheduler versus other choices

- **Spring `@Scheduled`:** simple periodic trigger inside an application; no durable job queue, retries or cluster coordination by itself.
- **Quartz clustered JDBC job store:** persistent job/trigger scheduling and clustering; more scheduler-specific infrastructure.
- **Database table + worker / transactional outbox:** useful when the job must be committed atomically with relational business data.
- **Redis + queue library:** fast queueing, delayed/retry/repeat jobs with low operational friction when Redis is already operated; library semantics and Redis durability matter.
- **RabbitMQ:** broker-oriented routing, acknowledgements and queue semantics.
- **Kafka:** retained partitioned event log and replay; usually not a simple per-job delayed scheduler without additional design.
- **Cloud queue/scheduler services:** managed delivery/retry/timer infrastructure, at the cost of provider coupling and service-specific semantics.

Choose based on durability, ordering, throughput, delay precision, retry policy, operational skills, persistence, replay, and whether job creation must be atomic with a database transaction.

## 9. Hands-on learning path

Build progressively; do not jump directly to a framework abstraction.

1. **Redis basics:** run Redis locally; use `redis-cli`; inspect `TYPE`, `GET`, `HGETALL`, `LRANGE`, `ZRANGE`, `TTL`; understand key naming and expiration.
2. **List queue:** producer pushes job IDs; two Java workers block-pop; observe FIFO and worker distribution.
3. **Crash window:** kill a worker after it claims a job. Add a processing list and a reclaimer; prove work can be recovered.
4. **Streams:** create a stream and consumer group; run two named consumers; inspect `XPENDING`; ACK successful work; kill a consumer and reclaim with `XAUTOCLAIM`.
5. **Delayed scheduler:** store jobs in a ZSET scored by run time; atomically claim and transfer due jobs. Run two scheduler instances and prove one schedule occurrence is not enqueued twice.
6. **Retries and DLQ:** add attempt count, transient/permanent classification, exponential backoff with jitter, max attempts and dead-letter replay.
7. **Spring Boot integration:** expose POST /jobs and GET /jobs/{id}; add workers and job status; test shutdown, Redis outage and duplicate delivery.
8. **Reliability test:** crash Redis/worker at different points, restart, inspect persistence/failover behavior, and document what can be lost or duplicated.
9. **Operational dashboard:** expose queue depth, oldest-job age, pending entries, retry count, DLQ count, processing latency and scheduler lag.

**Completion criteria:** explain each Redis structure and command, draw producer → scheduled/delayed → ready → processing → ACK/retry/DLQ, demonstrate duplicate delivery safely, and compare Redis with Quartz, database outbox, RabbitMQ and Kafka.

## 10. Interview questions to answer independently

1. Is Redis itself a scheduler? What component checks due timestamps?
2. How would you implement a FIFO queue with Redis Lists?
3. Why is pop-then-process unsafe if a worker crashes?
4. How do Streams consumer groups, PEL, `XACK` and `XAUTOCLAIM` work together?
5. How would you implement delayed and recurring jobs with a sorted set?
6. Why must due-job claim and transfer be atomic?
7. What delivery guarantee do Redis Streams provide in a worker pattern? Why can duplicates happen?
8. How do you make a payment/email handler idempotent?
9. What happens if a worker completes work but crashes before ACK?
10. How do you prevent two scheduler instances from enqueueing the same occurrence?
11. Why is Pub/Sub not a reliable job queue?
12. What are the implications of AOF, RDB and asynchronous replication?
13. How do visibility timeout, heartbeat and reclaim interact?
14. When would you choose Quartz, a database outbox, RabbitMQ or Kafka instead?

## References

- [Redis official: Job queue use case](https://redis.io/docs/latest/develop/use-cases/job-queue/)
- [Redis official: Streams use case](https://redis.io/docs/latest/develop/use-cases/streaming/)
- [Redis official: Streams data type and consumer groups](https://redis.io/docs/latest/develop/data-types/streams/)
- [Redis official: Pub/Sub delivery semantics](https://redis.io/docs/latest/develop/pubsub/)
- [Redis official: delayed tasks and queue patterns](https://redis.io/glossary/redis-queue/)
- [Redis official: use-case catalogue](https://redis.io/docs/latest/develop/use-cases/)

The references describe Redis capabilities and example patterns. The application architecture, failure analysis and learning exercises above are study guidance built on those capabilities; validate exact command behavior and library APIs against the Redis version and library version used in the lab.
