# Concurrency and race conditions — domain gap

**Status:** Explicit study target from the supplied Arabic post and Java interview material. The repository already has introductory concurrency questions; this file expands the subject into a structured A-to-Z domain. Do not mark a subtopic mastered from reading alone.

## Core mental model

Concurrency means multiple operations make progress during overlapping periods. Parallelism means operations execute at the same instant on different execution resources. A race condition occurs when correctness depends on timing/interleaving. A data race is the narrower memory-model case of conflicting unsynchronized accesses with at least one write. Not every concurrency defect is a race condition.

Start by identifying: shared resource, invariant, competing actors, interleaving, visibility/atomicity assumptions, failure boundary, and the layer that can enforce the invariant.

## Database concurrency anomalies

| Term | What happens | Typical controls |
|---|---|---|
| Lost update | Two transactions read the same old value and one overwrites the other's change. | Atomic SQL update, version predicate/optimistic lock, row lock. |
| Dirty read | A transaction reads another transaction's uncommitted data. | Isolation level; engine-specific behavior. |
| Dirty write | One uncommitted write overwrites another uncommitted write. | Database write locking/transaction rules. |
| Non-repeatable read | Re-reading one row returns a different committed value. | Repeatable-read/serializable semantics or explicit locking. |
| Phantom read | Repeating a predicate query yields a changed set of rows. | Predicate/range locking or serializable isolation; engine behavior matters. |
| Write skew | Concurrent transactions read overlapping state and write different rows, jointly violating an invariant. | Serializable isolation, explicit lock of shared guard row, schema constraint where possible. |
| Read skew | A transaction observes values from different logical points in time. | Snapshot-consistent reads/appropriate isolation. |

Do not assume isolation-level names mean identical behavior in every database. Know the chosen engine's implementation. PostgreSQL's Repeatable Read is snapshot isolation and prevents more anomalies than the SQL minimum, but write skew can still be possible; Serializable uses SSI and can abort transactions that must be retried.

## Business-logic races

Overselling, double spending, duplicate insert, double submit, coupon-limit bypass and TOCTOU are business manifestations. A transaction alone is insufficient if the invariant is not protected by its isolation/locking/constraint strategy.

Prefer atomic conditional updates (for example decrement stock only where stock > 0 and check affected row count), unique constraints, version columns, idempotency keys, and transactionally stored business state. A check-then-act sequence is unsafe if another actor can change the checked condition before the action.

## JVM and Java memory concurrency

- **Data race:** conflicting shared-memory access without a happens-before relationship.
- **Atomicity violation:** a multi-step operation is interleaved so its invariant breaks.
- **Order violation:** operations occur in an order different from the required logical order.
- **Visibility issue:** one thread does not reliably observe another thread's write.
- **Safe publication:** publish initialized state through final fields, volatile, synchronization, static initialization or concurrency utilities.
- **Lazy initialization race:** multiple threads initialize a supposedly single instance; use correct synchronization, holder idiom or enum singleton as appropriate.
- **ABA:** a value changes A→B→A, so a compare-and-set sees A and misses the intermediate change; stamped/versioned references can help.
- **wait/notify:** call while holding the object's monitor; wait in a condition loop because wakeups do not guarantee the predicate; notifyAll may be safer where several conditions share a monitor.
- **ReentrantLock:** explicit lock/unlock (unlock in finally), optional fairness, interruptible/timed acquisition and multiple Conditions; use only when intrinsic synchronized is insufficient.
- **ReentrantReadWriteLock:** concurrent readers, exclusive writer; measure whether read-heavy workload benefits and beware upgrade/deadlock patterns.
- **Future / CompletableFuture:** blocking result retrieval versus composable async stages; executor choice and exception handling matter.

## Distributed-system races

| Scenario | Failure mode | Design response |
|---|---|---|
| Duplicate message processing | Handler repeats after redelivery or ACK loss. | Idempotent handler, inbox/dedup record in same DB transaction. |
| Message ordering | Concurrent workers finish events out of order. | Partition/key by entity, single writer, sequence/version checks. |
| Cache stampede | Many misses regenerate one hot value. | Request coalescing, refresh-ahead, jittered TTL, stale-while-revalidate. |
| Cache invalidation race | A stale in-flight reader repopulates cache after invalidation. | Versioned cache entries, commit-aware invalidation, outbox/change stream, TTL as bound not correctness proof. |
| Distributed lock race | Lease expires while old holder still runs. | Fencing token checked by protected resource; lock alone is not enough. |
| Split brain | Two nodes believe they are leader/primary. | Quorum/consensus, epochs/terms, fencing and safe failover. |
| Leader-election race | Former leader resumes after a new leader is elected. | Monotonic term/fencing token enforced at write target. |
| Stale reads / replication lag | Read replica has not applied latest write. | Read-your-writes route, consistency token/LSN, primary read for critical flow. |
| Dual write | DB commit succeeds but message publish fails, or vice versa. | Transactional outbox and idempotent relay/consumer. |

## Related concurrency hazards (not all race conditions)

- **Deadlock:** actors wait in a cycle; prevent with consistent lock ordering, short transactions and bounded scope; detect and retry whole transaction where safe.
- **Livelock:** actors keep reacting but make no progress; add randomized backoff or change protocol.
- **Starvation:** one actor is repeatedly denied resources; fairness and bounded waits may help.
- **Lock contention:** many actors wait for one lock; reduce critical-section length, partition state or use optimistic concurrency.
- **Priority inversion:** high-priority work waits on a resource held by lower-priority work; priority inheritance/ceiling where supported.

## Choosing the right control

| Control | Best fit | Limits / cautions |
|---|---|---|
| Atomic operation / conditional update | Single-resource invariant | Check affected-row count; encode invariant in predicate. |
| Optimistic locking | Conflicts are relatively rare | Detect conflict and retry safely. |
| Pessimistic locking | High contention or must serialize | Lock duration, deadlocks and throughput cost. |
| Unique/check constraints | Invariant expressible in schema | Must model scope correctly; handle constraint violations. |
| Isolation / Serializable | Multi-row transactional invariants | Serialization failures require bounded whole-transaction retry. |
| Idempotency key | Client retry / duplicate request | Scope, payload fingerprint and retention policy matter. |
| Distributed lock | Coordinate work across nodes | Lease expiry and stale holder require fencing. |
| Outbox/inbox | Reliable DB-to-message boundary | Usually at-least-once; deduplication and ordering still needed. |
| Consensus | Agree on leader/configuration under failures | Quorum, latency and availability trade-offs; not a generic lock replacement. |
| Backoff + jitter | Retry transient contention/failure | Bound attempts and total deadline; do not retry permanent errors. |

## Interview prompts

1. Explain lost update versus write skew with two transactions.
2. Why does a transaction not automatically prevent overselling?
3. Compare optimistic version check and SELECT FOR UPDATE.
4. How can a unique index prevent duplicate submit across application pods?
5. Explain TOCTOU using coupon redemption or inventory reservation.
6. What is the difference between a data race and a race condition?
7. Why is volatile not enough for count++?
8. Explain happens-before and safe publication.
9. What is ABA and when does it matter?
10. Why can a Redis lease expire while its former owner still runs?
11. How do fencing tokens protect the resource?
12. How do outbox and inbox patterns address dual writes and duplicate delivery?
13. Why can deadlocks occur even when each transaction is individually valid?
14. When is Serializable preferable, and what must the application do after a serialization failure?

## Hands-on sequence

1. Reproduce lost update with two SQL sessions; fix with an atomic update and inspect affected-row count.
2. Reproduce optimistic-lock conflict with JPA `@Version`; handle stale update cleanly.
3. Create a coupon limit race; enforce it with a DB invariant and concurrent integration test.
4. Demonstrate Java visibility and atomicity with a shared counter; compare plain int, volatile, AtomicInteger and synchronized.
5. Create a duplicate Kafka/Streams delivery window; implement inbox deduplication.
6. Simulate expired distributed lease and stale worker; enforce fencing at the write target.
7. Add concurrency tests with barriers/latches to control interleavings; do not rely on sleep-only tests.

## Source basis

The scenario inventory follows the Arabic text supplied by Habiba: database anomalies, business-logic races, memory/thread issues, distributed races and related liveness/locking hazards. The Java/Spring interview questions in the supplied posts add wait/notify, ReentrantLock, ReentrantReadWriteLock and CompletableFuture. Explanations and control choices are expanded study guidance; exact isolation semantics must be checked for the selected database.

## 2026-12-17 · Java follow-up

[B01 evidence](../B01-2026-12-17.md). B01-11 correctly rejected atomic increment by guess. Visibility intuition is present. Retest the indivisible operation boundary. B01-05 correctly identified synchronized calls. Implementation depth remains self-reported as urgent. Trace the receiver monitor and test a bounded append across two callers. For the separate concurrent collections gap, test an update to a shared key and a mutable value inside a concurrent map. No implementation score yet.
