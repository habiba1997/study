# Answer key — open after submitting answers

Correct answers with concise explanations. Options are fixed for this version. Do not grade against a remembered letter from an older exam. Accept semantically equivalent completions. A correct selection is recall evidence, not proof of full topic mastery.

## Exam 1

### E1-Q01 — Dispatch

**Answer: D.** Overridden instance methods dispatch dynamically; field access is resolved from the declared type.

### E1-Q02 — Composition

**Answer: C.** Composition provides a replaceable dependency with a narrow contract.

### E1-Q03 — Numeric conversion

**Answer: D.** int is 32-bit and long is 64-bit. Narrowing can truncate; wrapper types are distinct.

### E1-Q04 — Null unboxing

**Answer: False.** Null unboxing throws NullPointerException.

### E1-Q05 — BigDecimal

**Answer: A.** BigDecimal is immutable. equals also considers scale.

### E1-Q06 — Record immutability

**Answer: False.** Record component references are final, but referenced objects may be mutable.

### E1-Q07 — String mutation

**Answer: D.** String operations return values; both builders are mutable, and StringBuffer synchronizes its methods.

### E1-Q08 — Hashing

**Answer: D.** Hash collisions are legal; equals distinguishes keys in the relevant bucket.

### E1-Q09 — Set ordering

**Answer: D.** The three sets offer different ordering contracts.

### E1-Q10 — Comparator identity

**Answer: B.** TreeSet membership is based on comparison; include a tie-breaker when distinct employees must remain.

### E1-Q11 — Comparable and Comparator

**Answer: Comparable; Comparator.** Comparable belongs to the type; Comparator supplies another ordering.

### E1-Q12 — Comparator sign and tie-breaking

**Answer: C.** The return value encodes ordering, not an object or a distance.

### E1-Q13 — Streams vocabulary

**Answer: intermediate; terminal.** Intermediate operations build a pipeline; terminal operations consume it.

### E1-Q14 — Grouping

**Answer: B.** groupingBy normally produces a map from key to list of matching elements.

### E1-Q15 — Parallel reduction

**Answer: D.** Parallel partitions must combine consistently without unsafe shared state.

### E1-Q16 — Optional fallback

**Answer: True.** The supplier enables lazy fallback computation.

### E1-Q17 — Resource management

**Answer: AutoCloseable; reverse.** Cleanup follows reverse initialization order; close failures may be suppressed behind a primary exception.

### E1-Q18 — Checked exceptions

**Answer: B.** Checked refers to compile-time handling rules; the exception itself occurs at runtime.

### E1-Q19 — Heap diagnostics

**Answer: D.** Retained objects and paths to GC roots help identify leaks.

### E1-Q20 — GC reachability

**Answer: True.** Tracing garbage collectors can reclaim unreachable cycles.

### E1-Q21 — Visibility and atomicity

**Answer: C.** Visibility does not make read-modify-write atomic.

### E1-Q22 — Cross-pod concurrency

**Answer: B.** JVM-local locks and atomics do not coordinate independent processes.

### E1-Q23 — Executor saturation

**Answer: A.** A saturation policy limits resource use and defines overload behavior.

### E1-Q24 — Virtual threads

**Answer: C.** They improve concurrency for suitable workloads; downstream limits still need control.

### E1-Q25 — Java features

**Answer: D.** Both features retain Java static type checking.

### E1-Q26 — Dependency injection

**Answer: B.** Constructor injection exposes required collaborators and supports testing.

### E1-Q27 — Bean lifecycle

**Answer: C.** Dependency population precedes initialization callbacks in the typical lifecycle.

### E1-Q28 — Self-invocation

**Answer: D.** An external proxy boundary is needed for this advice; an existing outer transaction is a separate matter.

### E1-Q29 — Propagation

**Answer: B.** Independent transactions can commit or roll back independently and may need another connection.

### E1-Q30 — Rollback defaults

**Answer: False.** The usual default rolls back for RuntimeException and Error, not all checked exceptions.

### E1-Q31 — MVC and WebFlux

**Answer: D.** Blocking calls must be handled with an appropriate execution model or nonblocking driver.

### E1-Q32 — Auto-configuration

**Answer: B.** Auto-configuration is conditional and can back off when matching user configuration exists.

### E1-Q33 — Connection pool

**Answer: C.** A larger pool can worsen contention; diagnose the constrained resource.

### E1-Q34 — EAGER and N+1

**Answer: False.** Eager loading does not mandate a single join; fetch plans can still cause secondary selects.

### E1-Q35 — Projection and fetching

**Answer: A.** Select only the required result and verify SQL/query count.

### E1-Q36 — Fetch pagination

**Answer: A.** A two-step ID page then fetch, or a suitable projection, often avoids this issue.

### E1-Q37 — Testing layers

**Answer: B.** Different test layers validate persistence behavior and service expectations.

### E1-Q38 — Dependency mismatch

**Answer: B.** A binary linkage error often means runtime artifacts do not match the expected API.

### E1-Q39 — Migration rollback

**Answer: A.** Coexisting versions and rollback require compatible schema and message evolution.

### E1-Q40 — Conditional updates

**Answer: D.** The original client version must participate in the concurrency check.

## Exam 2

### E2-Q01 — CAP

**Answer: A.** CAP concerns the consistency/availability tradeoff under network partition.

### E2-Q02 — Resilience

**Answer: C.** A circuit breaker stops calls after configured failures; a bulkhead confines resource consumption.

### E2-Q03 — API composition

**Answer: C.** Runtime composition aggregates service responses without requiring an event-built read model.

### E2-Q04 — RabbitMQ confirms

**Answer: C.** Publisher confirms and consumer acknowledgements cover different boundaries.

### E2-Q05 — Kafka lag and idle traffic

**Answer: B.** Zero lag on an idle topic cannot prove the whole flow works.

### E2-Q06 — Kafka groups and order

**Answer: A.** Groups maintain independent consumption positions; partitions define order.

### E2-Q07 — Retries and DLQ

**Answer: C.** Poison messages need diagnosis and controlled replay; jitter spreads transient retries.

### E2-Q08 — Backpressure

**Answer: prefetch; backpressure.** Prefetch limits outstanding deliveries; broader admission and flow controls prevent overload.

### E2-Q09 — CQRS versus replication

**Answer: False.** CQRS separates command and query models; replica routing alone does not establish that design.

### E2-Q10 — Event sourcing and snapshots

**Answer: A.** Snapshots optimize reconstruction; replayed projections must avoid unintended external effects.

### E2-Q11 — Transactional outbox

**Answer: D.** The local atomic boundary includes business data and outbox; relay delivery still needs deduplication.

### E2-Q12 — Outbox crash window

**Answer: B.** Retry can republish an already accepted event.

### E2-Q13 — Consumer idempotency

**Answer: C.** The deduplication marker and effect must succeed or fail together; external side effects need their own strategy.

### E2-Q14 — Saga versus 2PC

**Answer: C.** Saga compensation is a business action, not a universal physical rollback.

### E2-Q15 — Concurrent outbox claiming

**Answer: C.** Shared coordination limits concurrent claims but does not eliminate the publish/mark-sent crash window.

### E2-Q16 — DDD boundaries

**Answer: D.** A bounded context is a model boundary and need not map one-to-one to a microservice.

### E2-Q17 — Aggregate

**Answer: B.** An aggregate protects invariants; boundaries should remain appropriately small.

### E2-Q18 — Cache-aside

**Answer: D.** The DB remains the source of truth; invalidating cache is not deleting business data.

### E2-Q19 — Cache stampede

**Answer: C.** Stampede prevention limits duplicate rebuild work; stale serving needs an explicit freshness policy.

### E2-Q20 — Batch and jobs

**Answer: B.** Scheduling determines when work starts; batch infrastructure supports progress and restart.

### E2-Q21 — Object storage

**Answer: C.** The browser uploads directly; the backend authorizes, validates completion, and records metadata.

### E2-Q22 — Container health

**Answer: A.** Probe responsibilities differ and require suitable thresholds.

### E2-Q23 — Release strategies

**Answer: C.** Canary exposes a limited cohort; monitoring determines progression.

### E2-Q24 — Blue-green and flags

**Answer: True.** Deployment topology and feature exposure are separate controls.

### E2-Q25 — Integrity

**Answer: C.** Including role_id would still allow several different roles for one worker/project.

### E2-Q26 — Normalization

**Answer: D.** Normalization protects integrity; denormalization trades maintenance cost for access efficiency.

### E2-Q27 — Window versus grouping

**Answer: D.** Window partitions are logical groups for calculation, not storage partitions.

### E2-Q28 — SQL concepts only

**Answer: D.** These distinctions matter without needing to write a query.

### E2-Q29 — B-tree and covering indexes

**Answer: B.** The visibility map can allow heap checks to be skipped; index coverage alone is not enough.

### E2-Q30 — Composite index

**Answer: D.** A tenant/date index may fit, but workload and planner evidence determine usefulness.

### E2-Q31 — Execution plans

**Answer: B.** Estimation errors and runtime evidence guide diagnosis; ANALYZE can have side effects for writes.

### E2-Q32 — Index scan tradeoff

**Answer: True.** Many random heap accesses may cost more than a sequential pass.

### E2-Q33 — Isolation vocabulary

**Answer: dirty; non-repeatable.** Phantoms instead concern changes to the matching row set.

### E2-Q34 — PostgreSQL isolation

**Answer: D.** PostgreSQL Repeatable Read is stronger than the standard minimum for phantoms, but not fully serializable.

### E2-Q35 — Locking and deadlocks

**Answer: D.** A consistent order reduces cycles; the aborted transaction must be restarted safely.

### E2-Q36 — Autocommit and row locks

**Answer: False.** Autocommit gives each statement a transaction. Row locks block conflicting modifications/locks, not all ordinary reads.

### E2-Q37 — Views

**Answer: C.** Materialization trades freshness/maintenance for faster reads.

### E2-Q38 — Partition pruning

**Answer: C.** Pruning uses constraints on partition keys; it does not replace all indexing.

### E2-Q39 — Sharding hotspots

**Answer: C.** Data volume and request distribution can differ greatly among tenants.

### E2-Q40 — Read-your-writes

**Answer: A.** An arbitrary delay is heuristic; a suitable replica-position protocol is another possible design.

### E2-Q41 — Scaling distinctions

**Answer: B.** These techniques solve different problems and can be combined.

### E2-Q42 — Recovery and WAL

**Answer: D.** Replication also copies mistakes; recovery requires retained recoverable history and restore testing.

### E2-Q43 — CDC and migration

**Answer: Change Data Capture; backfill.** Backfill and ongoing change capture must be reconciled without gaps or harmful duplicates.

### E2-Q44 — Strangler migration

**Answer: D.** The new system progressively takes over behavior at controlled boundaries.

## Exam 3

### E3-Q01 — REST and URI

**Answer: D.** Resource modeling, transport protection, and cache behavior are different design concerns.

### E3-Q02 — Pagination

**Answer: D.** Keyset pagination avoids offset shifting, but is not automatically a full snapshot.

### E3-Q03 — Idempotent API requests

**Answer: D.** Idempotency requires durable coordination and defined behavior for reuse with different payloads.

### E3-Q04 — Authentication and authorization

**Answer: authentication; authorization.** A valid login or token does not by itself grant access to every resource.

### E3-Q05 — JWT validation

**Answer: D.** Decoding is not verification. nbf is not-before, aud is intended audience, and exp is expiration.

### E3-Q06 — OAuth and OIDC

**Answer: C.** Token purpose and audience matter; public clients cannot keep embedded secrets.

### E3-Q07 — CORS versus authorization

**Answer: False.** CORS governs browser access to responses; it is not an API authorization boundary.

### E3-Q08 — CSRF and XSS

**Answer: D.** HttpOnly limits script access to cookies but does not stop all authenticated forged actions or all XSS impact.

### E3-Q09 — Passwords and XXE

**Answer: A.** Password storage and XML parsing need defenses tailored to their distinct threats.

### E3-Q10 — Strategy

**Answer: C.** Strategy encapsulates interchangeable algorithms; selection logic may still exist.

### E3-Q11 — Adapter

**Answer: C.** Adapter reconciles incompatible interfaces using translation/delegation.

### E3-Q12 — Proxy

**Answer: D.** Proxy stands in for an object and controls access; a wrapper alone does not determine the pattern.

### E3-Q13 — Decorator

**Answer: D.** Decorator adds composable behavior without changing the core interface.

### E3-Q14 — Facade

**Answer: A.** Facade simplifies access to a subsystem without necessarily changing its internals.

### E3-Q15 — Observer

**Answer: A.** Observer decouples the publisher from a changing set of subscribers; failure and lifecycle policies still matter.

### E3-Q16 — Command

**Answer: B.** Command packages a request; undo requires explicit reversible behavior or compensation.

### E3-Q17 — Factory Method and Abstract Factory

**Answer: A.** Factory Method focuses on a creation extension point; Abstract Factory abstracts a product family.

### E3-Q18 — Builder and Prototype

**Answer: B.** Builder controls construction; Prototype copies an existing instance, with copy-depth decisions.

### E3-Q19 — Singleton scope

**Answer: False.** Spring singleton scope is per bean definition per container, not distributed global uniqueness.

### E3-Q20 — Closures

**Answer: A.** A closure retains access to its lexical environment.

### E3-Q21 — Event loop

**Answer: A.** Asynchronous scheduling does not make synchronous main-thread work nonblocking.

### E3-Q22 — HTML semantics

**Answer: C.** Description lists and drawing surfaces have distinct semantics; titles and display direction do not rewrite stored text.

### E3-Q23 — CSS selectors

**Answer: D.** The child combinator > requires a direct parent-child relationship; a space matches descendants.

### E3-Q24 — URL and link semantics

**Answer: A.** A named target can be reused; rel describes the relationship.

### E3-Q25 — TypeScript runtime boundary

**Answer: False.** Type annotations are erased; validate untrusted runtime data when needed.

### E3-Q26 — Frontend structure

**Answer: B.** Structure should make dependencies explicit and localize changes.

### E3-Q27 — React state

**Answer: D.** Immutable update patterns support predictable rendering; stable keys identify items across changes.

### E3-Q28 — Angular and state

**Answer: B.** Dependency-injection scope controls lifetime and sharing, not automatic state safety.

### E3-Q29 — RxJS search

**Answer: D.** switchMap unsubscribes from the previous inner stream; it does not undo work already completed by a server.

### E3-Q30 — Routing and validation

**Answer: False.** Clients can be bypassed; the server must validate and authorize operations.

### E3-Q31 — Frontend bundles

**Answer: D.** Load only needed code initially; measure actual latency and caching behavior.

### E3-Q32 — Build tools

**Answer: A.** Bundling optimizations have constraints, and anything shipped to the browser may be inspectable.

### E3-Q33 — RAG and access control

**Answer: C.** Retrieval must respect authorization; retrieved text is also untrusted input.

### E3-Q34 — Agent tools

**Answer: A.** Prompt injection attempts cannot grant tool permissions.

### E3-Q35 — Vector retrieval

**Answer: A.** Similarity is not truth or authorization; hybrid search and reranking can improve retrieval.

### E3-Q36 — Go and Java

**Answer: D.** Concurrency abstractions do not remove synchronization requirements.

### E3-Q37 — C++ resources

**Answer: C.** RAII uses object lifetime to manage resources; it is broader than memory alone.

### E3-Q38 — Principal-level evidence

**Answer: B.** Accurate ownership stories distinguish evidence from inference and do not invent metrics.

### E3-Q39 — Technical decisions

**Answer: A.** Principal-level decisions connect technical choices to constraints and accountable follow-through.

### E3-Q40 — Operational signals

**Answer: C.** Tail latency describes slow-end experience and may be hidden by the average.

### E3-Q41 — Deque and complexity concepts

**Answer: B.** This is data-structure vocabulary and growth reasoning, not a coding exercise.

### E3-Q42 — Gateway and load balancer

**Answer: B.** Responsibilities can overlap by product, but the architectural purposes differ.

### E3-Q43 — SQL and NoSQL

**Answer: False.** Capabilities vary by product and topology; neither statement is a defining rule.

## Added questions — 30 November 2026

### E1-Q41 — Lost update

**Answer:** B. Both transactions overwrite the value computed from the same prior state; one decrement is lost.

### E1-Q42 — Coupon limit invariant

**Answer:** B. Enforce the limit at the database boundary, for example a conditional update with remaining_count > 0 or a transactionally protected unique/limit design. Application-only checks race across pods.

### E1-Q43 — Non-repeatable read

**Answer:** B. The same row is read twice and a concurrent committed update changes the value between reads.

### E1-Q44 — Visibility

**Answer:** B. Without a happens-before edge (for example volatile, synchronization, or an atomic), another thread is not guaranteed to observe the write.

### E1-Q45 — Deadlock

**Answer:** C. Each thread holds one lock and waits for the other; consistent lock ordering helps prevent this.

### E2-Q45 — Redelivery and idempotency

**Answer:** B. Offset commit and DB commit are separate unless deliberately coordinated. At-least-once processing can repeat; deduplicate within the business transaction.

### E2-Q46 — Transactional outbox

**Answer:** A. Store the business change and event intent in one DB transaction, then relay the event. Relay duplicates remain possible, so consumers are idempotent.

### E2-Q47 — Atomic scheduler claim

**Answer:** B. Separate read/remove/enqueue steps allow two schedulers to see the same due member. Use an atomic claim/transfer protocol and idempotent job IDs.

### E2-Q48 — ACK crash window

**Answer:** C. Processing may have succeeded while acknowledgement did not; redelivery is expected under at-least-once semantics.

### E2-Q49 — Redis Streams reclaim

**Answer:** B. XAUTOCLAIM transfers sufficiently idle pending entries to another consumer in the group.

### E2-Q50 — Fencing token

**Answer:** B. The protected resource rejects writes with an older fencing generation, even if a stale process resumes.

### E3-Q44 — Cache-aside

**Answer:** B. Application checks cache, reads source of truth on miss, then populates cache.

### E3-Q45 — Request coalescing

**Answer:** B. Concurrent misses for one key share a single in-flight load; others await the same result.

### E3-Q46 — Write-through

**Answer:** A. The write path updates cache and backing store together from the application's perspective; exact atomicity depends on implementation.

### E3-Q47 — Durable invalidation

**Answer:** B. A transactional outbox/change event survives process failure; versioning/ordering helps avoid stale refill races.

### E3-Q48 — Strangler Fig

**Answer:** A. Gradually route functionality from legacy to replacement while both coexist.

### E3-Q49 — Case-study reasoning

**Answer:** C. Treat the post as a lead; verify original sources and explain problem, constraints, evidence and trade-offs rather than asserting unverified internals.

## Optional GH-600

### GH-Q01 — Workflow artifacts

**Answer: B.** Artifacts preserve outputs; runs preserve execution records.

### GH-Q02 — Accountability

**Answer: False.** Human teams remain accountable for review and acceptance.

### GH-Q03 — Reviewable context

**Answer: D.** Reviewable reasoning artifacts do not require exposing private model reasoning.

### GH-Q04 — Contributor model

**Answer: C.** Judge the contribution and evidence; retain human accountability.

## Reference checks

Version-sensitive key distinctions were checked against primary documentation:

- [PostgreSQL 16 transaction isolation](https://www.postgresql.org/docs/16/transaction-iso.html) — E2-Q33, Q34.
- [Spring transaction annotations](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) — E1-Q28–Q30; explicit standard defaults, no custom global rollback rules.
- [Java 21 virtual threads](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html) — E1-Q24; concurrency is not additional database capacity.
- [RabbitMQ acknowledgements and confirms](https://www.rabbitmq.com/docs/confirms) — E2-Q04, Q08; broker acceptance and consumer processing are separate boundaries.

The remaining prompts use the repository index, reviewed gap notes, and stable foundational concepts. No original videos were available; the saved Valeo/Babelio question bank was used for that prior-exam coverage.
