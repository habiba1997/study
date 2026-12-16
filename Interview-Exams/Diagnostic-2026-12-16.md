# Six-exam interview diagnostic • 16 December 2026

[Original exams 1–3](Diagnostic-2026-11-24/README.md) contain 45, 50 and 49 questions respectively, including the November additions. Count numbered items, ignoring stale header counts. This supplement adds 36 MCQs and three applied sections. Keep historical results separate. Certification material is on hold.

## How to take it

Show one unanswered question at a time, with no key. Accept a letter, true/false, or completion as appropriate. Optional confidence: Sure / Unsure / DK (no guess). Independent tags: New term / Forgot term / Need practice / Clarify. Any free comment is allowed. Example: B — Unsure — New term: fencing — I understand locks. Bare letters leave confidence unspecified. Clarify rephrases without a score. Mark the answer immediately, explain in two sentences and offer the next item. Shuffle alternatives together with their keys if retesting.

## Assessment record

Use one row per attempt in the study conversation. Keep original responses. Separate incorrect answers from DK. Do not infer confidence from a bare letter.

| Date | ID | Topic | Response | Correctness | Confidence | Term or comment | Applied evidence | Next check |
|---|---|---|---|---|---|---|---|---|

At each break provide a portable checkpoint with next ID, answered IDs, topic outcomes, confidence, comments and pending retests. Resume from the last verified checkpoint. Never treat delivery as completion.

## Exam 4 — Java, SQL and test engineering

### E4-Q1

Which phase includes verify and copies the artifact to the local repository?

- A. package
- B. deploy only to a remote repository
- C. install

### E4-Q2

A mock must receive exactly two send calls. Which check catches a third?

- A. times(2)
- B. atLeast(2)
- C. never()

### E4-Q3

A one-line conditional ran only with true. What may still be missing?

- A. Compilation
- B. Line execution
- C. False branch

### E4-Q4

A final ArrayList starts empty. What can the method legally do?

- A. Neither
- B. Reassign it
- C. Add an item

### E4-Q5

A stream builds a filter pipeline without a terminal operation. How many elements pass through the predicate now?

- A. Zero
- B. All
- C. One

### E4-Q6

Sorted ascending pair sum is too small. Which pointer moves inward?

- A. Right
- B. Both unconditionally
- C. Left

### E4-Q7

A TreeSet comparator compares salary only. Two different people have the same salary. What happens on second add?

- A. Exception required
- B. Both stored
- C. Second rejected

### E4-Q8

Keep customers with zero paid orders. Where should the paid condition go?

- A. In the join ON clause
- B. WHERE orders.paid=true
- C. HAVING count(*)>0

### E4-Q9

For a read-only two-column view which most directly expresses intent?

- A. Fetch the full graph
- B. Select a DTO with the two values
- C. Flush the persistence context

### E4-Q10

Live heap grows after repeated full collections. What best identifies retained objects?

- A. Thread count alone
- B. SQL execution plans
- C. Heap dominators and paths to GC roots

### E4-Q11

A save confirmation appears asynchronously. Which assertion retries?

- A. await expect(locator).toBeVisible()
- B. Always wait five seconds
- C. Assert a captured boolean

### E4-Q12

What enables a fair comparison between two recommendation strategies?

- A. Different queries per strategy
- B. Same inputs and isolated runs with captured outcomes
- C. Use saved results only

### E4-Lab

Write a Playwright test for a delayed confirmation and implement sorted pair sum independently.

## Exam 5 — Distributed systems and production terminology

### E5-Q1

What should the score encode for earliest-due job lookup?

- A. Worker hostname
- B. Retry reason
- C. Due timestamp

### E5-Q2

Two workers read the same due job before removal. What prevents duplicate claims?

- A. Atomically check due time and move to processing
- B. Two GETs
- C. Shorter polls

### E5-Q3

A Redis Streams consumer receives a message without acknowledging it. Where is delivery tracked?

- A. Pending entries list
- B. Pub/Sub history
- C. Dead-letter queue automatically

### E5-Q4

A worker dies with pending entries. Which operation transfers eligible idle entries?

- A. XAUTOCLAIM
- B. XACK
- C. PUBLISH

### E5-Q5

A job was due at 10:00, started 10:03 and ended 10:08. What was start lag?

- A. 5 min
- B. 3 min
- C. 8 min

### E5-Q6

An expired lock holder resumes late. What can stop its stale write?

- A. Resource rejects older monotonic tokens
- B. JVM synchronized on a different pod
- C. Longer sleep

### E5-Q7

Two doctors each see another on call and update different rows, leaving nobody on call. Which anomaly?

- A. Write skew
- B. Dirty read
- C. Lost update on one row

### E5-Q8

A popular key expires and 500 requests rebuild it. What limits duplicate rebuilds?

- A. Longer request timeout
- B. Coalesce concurrent misses per key
- C. More replicas alone

### E5-Q9

Repeated lookups of absent IDs hit the DB. What directly helps?

- A. Short negative caching
- B. Refresh popular present keys
- C. Trace sampling

### E5-Q10

Where should a service first persist an event intent to survive a crash after business commit?

- A. In a later independent request
- B. In memory
- C. Same database transaction as the business write

### E5-Q11

A downstream worker is saturated. What directly signals reduced demand upstream?

- A. Unbounded buffering
- B. More retries
- C. Bound in-flight requests through demand or credits

### E5-Q12

A write succeeded but the replica is behind. What can provide immediate read-your-writes?

- A. Read the primary after commit
- B. Increase cache TTL
- C. Choose a random replica

### E5-Lab

Sketch a due-job worker. Simulate a crash after the business write and before acknowledgement.

## Exam 6 — Frontend, AI and integration

### E6-Q1

The doctor manifest says ~8.1.2 and lockfile says 8.1.3. Which records the resolved version?

- A. Manifest range
- B. Lockfile
- C. Ionic version

### E6-Q2

A cached page must refresh on every return. Which hook fits?

- A. ionViewWillEnter
- B. Constructor
- C. ngOnInit alone

### E6-Q3

Only the newest search response should update results. Which operator fits?

- A. concatMap
- B. switchMap
- C. mergeMap

### E6-Q4

A total is derived from a cart signal. Which API expresses this directly?

- A. HttpClient
- B. computed
- C. Router

### E6-Q5

What should happen before replacing a subscription when a dependency changes?

- A. Subscribe again without cleanup
- B. Mutate props
- C. Run previous effect cleanup

### E6-Q6

Rows are reordered and contain editable state. Which key preserves row identity?

- A. Stable record ID
- B. Array position
- C. Random value each render

### E6-Q7

A cookie carries an opaque session ID. What is the cookie here?

- A. Proof the value is JWT
- B. Storage and HTTP transport mechanism
- C. A signing algorithm

### E6-Q8

Which operation obtains available tool names and input schemas?

- A. listTools
- B. callTool
- C. Graph checkpoint

### E6-Q9

Three independent providers should run concurrently. What does fan-out mean?

- A. Schedule a worker per provider
- B. Call one provider three times sequentially
- C. Increase the model temperature

### E6-Q10

Relevant documents never appear among retrieved candidates. What should you inspect first?

- A. Chunking, embeddings, filters and retrieval recall
- B. Response punctuation
- C. Token streaming speed

### E6-Q11

Which change directly reduces the bits used to represent model weights?

- A. Lower numerical precision
- B. Larger context
- C. More documents

### E6-Q12

An AI integration passed local experiments only. What can you claim?

- A. Guaranteed customer impact
- B. The measured local outcome and its limitations
- C. Production reliability

### E6-Lab

Implement a patient search in Angular or React and explain the equivalent in the other framework. Then sketch a partial failure in a multi-provider recommendation flow.

## Coverage and follow-up

Use the [original mapping](Diagnostic-2026-11-24/Coverage.md) and [topic index](../interview-topic-index.md). Each listed point starts unassessed. Mark only the precise concept tested. After the baseline, ask one fresh question for each untouched point, grouped by area, and a changed scenario for each uncertain or incorrect answer. For every flagged term ask meaning, nearest confusing alternative and one use case on a later day. Do not report a whole domain as mastered from one MCQ.

- Exam 4 follow-ups: [35 December prompts](Accenture-Senior-Java-2026-12-08.md), B1–B5, T1–T2, J1–J11, C1–C4, S1–S7, H1–H2, P1–P3, D1. Use the bank's checks, asking only remaining points. Include [Valeo](Valeo-Babelio-2026-11-13.md), Playwright and pair-sum labs as relevant.
- Exam 5 follow-ups: [domain notes](../Gaps/README.md), especially race conditions, cache policies, job scheduling, overload, tracing and the database labs. Ask for a real migration or messaging example without client identifiers.
- Exam 6 follow-ups: [frontend plan](../Angular-React-Interview-Plan.md), [AI and systems vocabulary](../Gaps/Terminology/System-Design-and-AI-Recall.md), [recommendation story](../Gapilytics-Interview-Story.md). Cover model vocabulary, retrieval, workflow state and provider failures separately.

After all six, report by point: unknown (explicit DK), conceptual gap (wrong reasoning, prioritize confident errors), hands-on needed (cannot apply or requested practice), refresh (partial or tentative recall), terminology (new or forgotten), strong (correct in two different contexts with explanation), and unassessed or pending confirmation. Allow overlapping tags. Cite question IDs, report attempted/available and accuracy on attempted answers separately from DK and labs. Give the three highest-priority next actions and a seven-day retest plan.

### Area checklist

- [ ] 01 Java foundations and OOP
- [ ] 02 Strings, equality, and immutability
- [ ] 03 Collections, hashing, and trees
- [ ] 04 Functional Java and streams
- [ ] 05 Exceptions and resources
- [ ] 06 Hardware, memory, JVM, and diagnostics
- [ ] 07 Concurrency and asynchronous Java
- [ ] 08 Java versions and tooling
- [ ] 09 HTTP, REST, and API design
- [ ] 10 Spring container and dependency injection
- [ ] 11 AOP and transactions
- [ ] 12 Spring web and Boot
- [ ] 13 SQL, JDBC, and query performance
- [ ] 14 JPA, Hibernate, and Spring Data
- [ ] 15 Caching
- [ ] 16 Security, JWT, OAuth, and OIDC
- [ ] 17 Browser security and cryptography
- [ ] 18 Testing and verification
- [ ] 19 Maven and dependency management
- [ ] 20 Modernization and migration
- [ ] 21 Distributed systems and service integration
- [ ] 22 Events, messaging, and delivery
- [ ] 23 CQRS, event sourcing, and snapshots
- [ ] 24 Saga, 2PC, outbox, and idempotency
- [ ] 25 DDD and architectural boundaries
- [ ] 26 Object-oriented design patterns
- [ ] 27 Batch processing and background jobs
- [ ] 28 Containers, cloud, delivery, and operations
- [ ] 29 Deployment and release strategies
- [ ] 30 JavaScript and browser fundamentals
- [ ] 31 TypeScript and frontend structure
- [ ] 32 React, Angular, and state management
- [ ] 33 Frontend routing, forms, HTTP, and RxJS
- [ ] 34 Frontend build tools and performance
- [ ] 35 AI, RAG, agents, and retrieval security
- [ ] 36 Go, C++, and platform comparisons
- [ ] 37 Project scenarios and engineering leadership
- [ ] 38 Relational modeling, normalization, and integrity
- [ ] 39 Advanced SQL, CTEs, and window functions
- [ ] 40 Index design and storage structures
- [ ] 41 Query plans, statistics, and database tuning
- [ ] 42 Database transactions, isolation, and MVCC
- [ ] 43 Locking, contention, and deadlocks
- [ ] 44 Views, materialized views, and database programming
- [ ] 45 Table partitioning and data lifecycle
- [ ] 46 Sharding and distributed data placement
- [ ] 47 Replication, read replicas, and failover
- [ ] 48 Database scaling and system-design tradeoffs
- [ ] 49 Backup, recovery, and database operations
- [ ] 50 Schema evolution, data migration, and CDC
- [ ] 51 Creational and structural design patterns
- [ ] 52 Behavioral patterns and pattern selection

<details>
<summary>Grading notes for exams 4–6 • open after answering</summary>

- E4-Q1 • Maven • C — install follows verify. A plugin goal is an individual task.
- E4-Q2 • Mockito • A — An exact count fails on both too few and too many calls.
- E4-Q3 • Coverage • C — Executing a line need not exercise every decision outcome.
- E4-Q4 • Java 8 mutability • C — final fixes the reference, not the contents.
- E4-Q5 • Stream laziness • A — Creating an intermediate stage does not traverse the source.
- E4-Q6 • Two pointers • C — Even the largest remaining partner is too small for the current minimum.
- E4-Q7 • Comparator • C — Zero comparison means the same sorted-set key. Add a unique tie breaker.
- E4-Q8 • LEFT JOIN • A — Filtering the nullable side in WHERE removes unmatched rows.
- E4-Q9 • JPA projections • B — A constructor projection can fetch just the requested values.
- E4-Q10 • JVM retention • C — Retention paths describe why reachable objects cannot be reclaimed.
- E4-Q11 • Playwright • A — A web-first assertion rechecks until success or timeout.
- E4-Q12 • Test harness • B — Control inputs and cache state so the strategy is the variable.
- E4-Lab — Check stable locator, awaited retrying assertion, failed case, distinct indices, negative values, no match and linear traversal.
- E5-Q1 • Redis ZSET • C — Sorted scores order jobs by their due time.
- E5-Q2 • Atomic claim • A — A single atomic operation closes the read-then-act race. Execution still needs idempotency.
- E5-Q3 • PEL • A — The group tracks pending delivery until acknowledgement or other cleanup.
- E5-Q4 • XAUTOCLAIM • A — Claim idle pending work. Acknowledge after processing.
- E5-Q5 • Scheduler lag • B — Subtract due time from actual start.
- E5-Q6 • Fencing • A — The protected resource must enforce token order.
- E5-Q7 • Write skew • A — The writes are disjoint but jointly break an invariant.
- E5-Q8 • Cache stampede • B — One request loads while others share its result.
- E5-Q9 • Cache penetration • A — Briefly cache misses and handle later creations.
- E5-Q10 • Outbox • C — A relay can retry publication. Consumers still handle duplicates.
- E5-Q11 • Backpressure • C — A bulkhead isolates resources. Backpressure controls input rate.
- E5-Q12 • WAL and replicas • A — An asynchronous replica may not have replayed the commit.
- E5-Lab — Look for atomic claim, pending recovery, durable idempotency, bounded retries and a lag metric.
- E6-Q1 • Angular versions • B — A compatible range permits several patches.
- E6-Q2 • Ionic lifecycle • A — The cached component may survive navigation.
- E6-Q3 • RxJS search • B — It unsubscribes the previous inner stream. It does not undo committed writes.
- E6-Q4 • Angular signals • B — Derived state tracks signal dependencies.
- E6-Q5 • React effects • C — Release the previous external subscription.
- E6-Q6 • React identity • A — Keys identify siblings between renders.
- E6-Q7 • Cookie terminology • B — A cookie can carry an opaque token or a JWT.
- E6-Q8 • MCP discovery • A — Discovery describes capabilities. Invocation requires a name and arguments.
- E6-Q9 • LangGraph fan-out • A — Workers can run independently before results are combined.
- E6-Q10 • RAG • A — Generation cannot reliably use context that never arrives.
- E6-Q11 • Quantization • A — Precision reduction can save memory at an accuracy cost.
- E6-Q12 • Production evidence • B — Separate personal contribution, test evidence and deployment status.
- E6-Lab — Check stale results, cleanup, loading/empty/error states, validated tool inputs, provider isolation and honest partial results.

</details>
