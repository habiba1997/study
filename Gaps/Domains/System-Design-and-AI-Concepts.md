# System design and AI engineering — interview depth

## Scope and evidence

- System design screenshot (itsnextwork, Part 2): all ten headings.
- AI engineering screenshot (obsidiandiffusion, 15 Must-Know AI Concepts): all fifteen headings.
- [LinkedIn case-study list](https://lnkd.in/p/dgKxTsBE): ten headings recorded in the earlier study preparation; the direct link and public repost could not be reopened for this update. Treat these as provisional reading leads rather than verified company architecture. The individual articles have not been verified.
- Four other posts are pending readable URLs: [dSbijjNi](https://lnkd.in/p/dSbijjNi), [d3XmJKyn](https://lnkd.in/p/d3XmJKyn), [dnkqrx2K](https://lnkd.in/p/dnkqrx2K), [dhArfPbS](https://lnkd.in/p/dhArfPbS). No concepts are attributed to these inaccessible posts.

The explanations and scenarios below expand the source headings with general technical guidance. A listed term is a recall or depth target, not evidence of a weakness or mastery. Circuit breakers and WebSockets are hands-on priorities; indexes and idempotency already have existing gap notes. Reuse the existing assessment history; do not duplicate broad topics or assign scores without an independent answer.

[Recall bank](../Terminology/System-Design-and-AI-Recall.md) · [Hands-on labs](../Hands-On/System-Design-Labs.md) · [Original 52-topic index](../../interview-topic-index.md)

## System design

### 1. Rate limiting

**Definition:** Limits requests or work per identity and time window to protect capacity.

**Mechanism and trade-offs:** Token bucket allows bounded bursts; leaky bucket smooths traffic. Fixed windows can burst at boundaries; sliding windows improve accuracy. In a multi-pod service, use atomic shared counters or a gateway, decide fail-open versus fail-closed, and return HTTP 429 with Retry-After where appropriate.

**Interview prompt:** Design a per-tenant limiter across three Spring Boot instances; handle Redis failure and bursts.

**Related index areas:** 09, 15, 21, 28.

### 2. Consistent hashing

**Definition:** Maps keys and nodes to a shared hash space so membership changes remap only a subset of keys.

**Mechanism and trade-offs:** On a hash ring, select the next node clockwise; virtual nodes improve distribution. Unlike hash modulo N, adding a node need not move almost every key. Hot keys, replication and rebalancing still require separate design.

**Interview prompt:** Explain what changes when a fourth cache node joins, and why a hot key remains a problem.

**Related index areas:** 03, 46, 48.

### 3. CAP theorem

**Definition:** During a network partition, linearizable consistency and availability cannot both be guaranteed for all requests.

**Mechanism and trade-offs:** Consistency here is linearizability, not ACID consistency. Availability means each request to a non-failing node receives a response under the CAP model. Partition tolerance concerns communication failures. Decide which guarantee to relax for affected operations; PACELC also considers latency versus consistency outside partitions.

**Interview prompt:** Two replicas become disconnected. Which writes are rejected, or how are conflicts reconciled?

**Related index areas:** 21, 47, 48.

### 4. Database indexes

**Definition:** Auxiliary data structures that accelerate eligible queries at the cost of storage and write maintenance.

**Mechanism and trade-offs:** B-tree indexes support ordered access and ranges; composite key order and selectivity matter. A sequential scan can be cheaper. Use PostgreSQL EXPLAIN (ANALYZE, BUFFERS) on safe test queries; index-only scans can still require visibility checks.

**Interview prompt:** Design an index for tenant-filtered date ranges sorted by creation time, and justify the plan.

**Related index areas:** 13, 40, 41.

### 5. Idempotency

**Definition:** Repeating the same logical operation has the same intended effect as performing it once.

**Mechanism and trade-offs:** Use a stable idempotency key for retries; atomically claim it, validate the request fingerprint, record the outcome with the business operation and return the same outcome on compatible retries. Handle concurrent duplicates, retention and consumer deduplication.

**Interview prompt:** A payment succeeded but the response timed out. Prevent a duplicate charge during simultaneous retries.

**Related index areas:** 09, 22, 24.

### 6. Circuit breaker

**Definition:** Stops calling a failing dependency temporarily, then allows controlled recovery probes.

**Mechanism and trade-offs:** Closed permits calls and measures failures; open rejects calls; half-open permits limited probes. Tune thresholds, windows and minimum samples. Pair with timeouts, bounded retries, jitter and bulkheads. Do not report a failed payment as successful in a fallback. Resilience4j is a Java option.

**Interview prompt:** Explain state transitions and retry placement when a payment service becomes slow.

**Related index areas:** 21, 28.

### 7. WebSockets

**Definition:** Persistent, full-duplex message channel between client and server.

**Mechanism and trade-offs:** An HTTP/1.1 Upgrade handshake normally returns 101; wss uses TLS. Compare polling, long polling and SSE. Spring supports raw WebSocket handlers and STOMP messaging. Authorize destinations, handle heartbeat, reconnect, connection limits and cross-pod fanout. Reconnection does not automatically guarantee replay.

**Interview prompt:** Design notifications across two Spring Boot instances, including missed events and authentication.

**Related index areas:** 09, 12, 21, 33.

### 8. Publish/subscribe (pub/sub)

**Definition:** Publishers send events to topics independently of individual subscribers.

**Mechanism and trade-offs:** Redis Pub/Sub is ephemeral. Kafka retains records, orders within each partition and shares work within a consumer group. RabbitMQ exchanges route to queues; durability depends on configuration. Distinguish independent fanout from competing consumers; plan retry, acknowledgement and retention.

**Interview prompt:** Billing and email must each receive OrderCreated, including when one service is offline.

**Related index areas:** 15, 21, 22.

### 9. Saga

**Definition:** Coordinates local transactions across services using compensating business actions.

**Mechanism and trade-offs:** Orchestration uses a coordinator; choreography uses events. Compensation is a new operation, not a database rollback. Persist progress, use outbox/idempotency and plan reconciliation for irreversible effects. Compare with the coordination and blocking costs of 2PC.

**Interview prompt:** Design inventory reservation, payment authorization and shipping; compensate failures and handle a crash after a local commit.

**Related index areas:** 24, 25.

### 10. Leader election

**Definition:** Selects an active leader among distributed participants.

**Mechanism and trade-offs:** Consensus-backed elections (e.g. Raft terms and quorum) or lease mechanisms coordinate leadership. A paused stale leader can resume after lease expiration; use fencing tokens or resource-level checks. Consider split brain, availability and failover delay.

**Interview prompt:** A former leader resumes after a new leader takes over. Prevent both from updating the same resource.

**Related index areas:** 21, 28, 47.

## Production engineering

### 1. Transaction

**Definition:** A unit of database work that commits or rolls back together.

**Mechanism and trade-offs:** ACID, isolation, MVCC, short transactions and locking protect invariants; external network calls inside a transaction can extend lock holding.

**Interview prompt:** Explain how to avoid overselling inventory while limiting transaction duration.

**Related index areas:** 11, 42, 43.

### 2. Lock contention

**Definition:** Waiting caused by incompatible locks on shared resources.

**Mechanism and trade-offs:** Hot rows and long transactions cause queues. Use consistent lock order, appropriate indexes, short transactions or optimistic versioning; distinguish deadlocks from ordinary waits.

**Interview prompt:** Diagnose slow inventory updates and demonstrate a deadlock in two local sessions.

**Related index areas:** 42, 43.

### 3. Durable execution

**Definition:** Persists workflow progress so work can recover after process failure.

**Mechanism and trade-offs:** Workflow history/checkpoints and deterministic replay recover execution; external side effects need idempotency. Compare a durable workflow engine, queue worker and batch job.

**Interview prompt:** Restart a process after step two of a three-step workflow without repeating a charge.

**Related index areas:** 27.

### 4. Sharding

**Definition:** Distributes subsets of a dataset across separate nodes.

**Mechanism and trade-offs:** Choose a shard key from access patterns, balancing locality against skew; plan routing, rebalancing and cross-shard transactions.

**Interview prompt:** Choose a shard key for an orders application and explain hot tenants.

**Related index areas:** 46, 48.

### 5. Query locality

**Definition:** Places related data together so common queries avoid remote shards or network hops.

**Mechanism and trade-offs:** Colocation reduces fanout, but alternative access patterns can become expensive; secondary indexes or materialized views may help.

**Interview prompt:** Compare sharding by restaurant versus by customer for an order-history query.

**Related index areas:** 46, 48.

### 6. Blast radius

**Definition:** Scope of components, workloads or users affected by a failure or change.

**Mechanism and trade-offs:** Cells, bounded failure domains, canaries, scoped configuration and staged rollouts limit damage at an operational and capacity cost.

**Interview prompt:** Design a rollout that can affect at most one cell at a time.

**Related index areas:** 21, 28, 29.

### 7. Overload protection

**Definition:** Bounds demand or sheds work before resources become saturated.

**Mechanism and trade-offs:** Use admission control, bounded queues, concurrency limits, deadlines, backpressure and prioritized load shedding. Queueing under saturation increases tail latency.

**Interview prompt:** What would you reject when a dependency has finite concurrency and p99 grows?

**Related index areas:** 07, 21, 28.

### 8. Workload isolation

**Definition:** Separates resource pools or failure domains so workloads cannot easily starve one another.

**Mechanism and trade-offs:** Bulkheads, per-tenant limits and separate worker pools prevent noisy neighbors; isolation may reduce utilization.

**Interview prompt:** Separate low-latency traffic from long-running background jobs.

**Related index areas:** 07, 21, 28.

### 9. Precomputation

**Definition:** Calculates results ahead of requests to reduce serving latency.

**Mechanism and trade-offs:** Offline aggregates/materialized views and caches trade compute at request time for refresh cost, storage and potential staleness.

**Interview prompt:** Design a weekly recommendation summary with a freshness objective.

**Related index areas:** 27, 44, 48.

### 10. Capacity planning

**Definition:** Estimates resources needed for anticipated workload and performance objectives.

**Mechanism and trade-offs:** Measure service demand, throughput, latency, bottlenecks and peak patterns; provision headroom and validate with representative load tests.

**Interview prompt:** How would you prepare for a burst without assuming throughput scales linearly?

**Related index areas:** 28, 48.

### 11. Cache representation

**Definition:** Physical or logical encoding of cached entries affecting memory and access cost.

**Mechanism and trade-offs:** Compact encodings reduce overhead but may add serialization CPU; measure memory, hit ratio and p99 against alternatives.

**Interview prompt:** Compare storing object graphs with compact byte arrays.

**Related index areas:** 06, 15.

### 12. Memory locality

**Definition:** Accessing nearby or recently used memory to exploit CPU caches.

**Mechanism and trade-offs:** Contiguous arrays often have better spatial locality than pointer-heavy structures. Benchmark working-set sizes and actual access patterns instead of assuming.

**Interview prompt:** Why can traversing an ArrayList outperform a linked list despite the same Big O?

**Related index areas:** 03, 06.

### 13. Batch processing

**Definition:** Processes bounded sets of data, often on a schedule.

**Mechanism and trade-offs:** Batch jobs support predictable reprocessing and backfills, but results arrive later. Checkpoints, chunking and retry semantics matter.

**Interview prompt:** Design a restartable daily reconciliation job.

**Related index areas:** 22, 27.

### 14. Stream processing

**Definition:** Continuously processes arriving events, often with state and windows.

**Mechanism and trade-offs:** Event time, windows, watermarks, late arrivals, checkpoints and duplicate handling determine correctness. Compare latency and operational complexity with batch.

**Interview prompt:** Compute five-minute counts when events arrive out of order.

**Related index areas:** 22, 27.

### 15. Distributed tracing

**Definition:** Correlates spans across services to follow an end-to-end request or event.

**Mechanism and trade-offs:** Propagate trace context across HTTP and messaging; OpenTelemetry instrumentation records spans and attributes. Sampling trades visibility for overhead; do not log sensitive data.

**Interview prompt:** Trace an API request through a service, Kafka consumer and database.

**Related index areas:** 28, 37.

### 16. Production workload replay

**Definition:** Replays representative recorded traffic in a controlled environment to validate changes.

**Mechanism and trade-offs:** Sanitize data, isolate side effects, preserve relevant traffic distributions and compare correctness and latency. Contrast shadow traffic and synthetic load.

**Interview prompt:** How do you replay payments without making real charges or leaking sensitive information?

**Related index areas:** 18, 28.

## AI engineering

### 1. Tokens

**Definition:** Units produced by a tokenizer; a token is not necessarily a word.

**Mechanism and trade-offs:** Subwords, punctuation and whitespace may be units; input and generated output consume the context budget and influence cost and latency.

**Interview prompt:** Why does the same number of words sometimes produce different token counts?

**Related index areas:** 35.

### 2. Embeddings

**Definition:** Numerical vectors encoding features or meaning of an item.

**Mechanism and trade-offs:** The embedding model defines vector space; similar inputs can be nearby under a metric. Store original content or references separately. Use compatible query/document encoders.

**Interview prompt:** Why must embeddings from incompatible models not be mixed indiscriminately?

**Related index areas:** 35.

### 3. Attention

**Definition:** Weights information from other positions to compute contextual representations.

**Mechanism and trade-offs:** Queries and keys yield attention scores; weighted values provide information. Causal masks restrict future positions in autoregressive generation. Attention is not a guarantee of factual understanding.

**Interview prompt:** Explain the role of query, key and value in self-attention.

**Related index areas:** 35.

### 4. Transformer

**Definition:** Neural architecture built from attention and feed-forward layers.

**Mechanism and trade-offs:** Includes positional information, residual connections and normalization. Decoder-only models often use masked self-attention for autoregressive generation.

**Interview prompt:** What distinguishes a transformer block from an attention operation alone?

**Related index areas:** 35.

### 5. Next-token prediction

**Definition:** Estimates probabilities of possible next tokens conditioned on context.

**Mechanism and trade-offs:** Autoregressive generation repeatedly samples or selects a token from the output distribution. Training and inference are distinct; plausible continuations need not be true.

**Interview prompt:** Why does predicting a plausible next token sometimes produce incorrect answers?

**Related index areas:** 35.

### 6. Temperature

**Definition:** Rescales logits before sampling; changes randomness rather than truthfulness.

**Mechanism and trade-offs:** Lower positive temperature sharpens probabilities; higher flattens them. Greedy decoding chooses the maximum. Top-p and top-k are different sampling controls.

**Interview prompt:** Would lowering temperature eliminate hallucinations? Why not?

**Related index areas:** 35.

### 7. Context window

**Definition:** Maximum token span available to a model invocation under its limits.

**Mechanism and trade-offs:** System instructions, prompts, retrieved chunks, tool results and generated tokens may compete for budget. Long context is not persistent memory; use retrieval or summarization.

**Interview prompt:** Design a strategy for a document too long to fit in context.

**Related index areas:** 35.

### 8. Training

**Definition:** Optimizes model parameters using examples and an objective.

**Mechanism and trade-offs:** Compute loss and gradients, update weights with an optimizer; assess generalization on held-out data. Pretraining and post-training have different objectives.

**Interview prompt:** Distinguish training from inference and evaluation.

**Related index areas:** 35.

### 9. Fine-tuning

**Definition:** Further trains a pretrained model or adapters for a target behavior.

**Mechanism and trade-offs:** Fine-tuning changes parameters; prompting and RAG do not. LoRA adapts low-rank matrices. Use held-out evals; do not use fine-tuning as the sole way to keep changing facts current.

**Interview prompt:** When would fine-tuning be better than RAG, and when not?

**Related index areas:** 35.

### 10. RAG (retrieval-augmented generation)

**Definition:** Retrieves external evidence at inference time and supplies it to the model.

**Mechanism and trade-offs:** Ingest, chunk, embed/index, retrieve, filter, rerank and construct context. Enforce document authorization before exposure; cite sources, evaluate retrieval recall and groundedness.

**Interview prompt:** Design RAG for tenant-specific documents with stale and conflicting information.

**Related index areas:** 35.

### 11. Vector search

**Definition:** Finds vectors close to a query vector under a chosen similarity metric.

**Mechanism and trade-offs:** Use cosine similarity, dot product or Euclidean distance as appropriate. ANN indexes such as HNSW trade accuracy for speed. Metadata filters and hybrid lexical search can improve relevance.

**Interview prompt:** Compare exact search, ANN and keyword search for a large corpus.

**Related index areas:** 35.

### 12. Hallucination

**Definition:** Plausible but false or unsupported model output.

**Mechanism and trade-offs:** Grounding, retrieval, reliable tools, evidence checks and abstention can reduce risk; none alone eliminates it. Measure factuality and citation support.

**Interview prompt:** How would you detect unsupported answers from an internal knowledge assistant?

**Related index areas:** 35.

### 13. Tool calling

**Definition:** Model proposes a structured tool call; the application validates and executes it.

**Mechanism and trade-offs:** Host enforces schemas, authentication, authorization, timeouts and safe side effects; return results to the model. Treat external text as untrusted and require approval for sensitive operations.

**Interview prompt:** Design an agent that can read orders but cannot issue unauthorized refunds.

**Related index areas:** 35.

### 14. Gradient descent

**Definition:** Iteratively updates parameters in a direction that reduces the objective.

**Mechanism and trade-offs:** Gradient indicates local slope; learning rate controls step size. Backpropagation computes gradients; SGD/Adam perform updates. Nonconvex optimization has no general global-minimum guarantee.

**Interview prompt:** What happens with a learning rate that is too large or too small?

**Related index areas:** 35.

### 15. Quantization

**Definition:** Uses lower numerical precision for weights or activations to reduce resource cost.

**Mechanism and trade-offs:** INT8/INT4 or other reduced representations can reduce memory and bandwidth; hardware kernels, calibration and quality loss affect speed and accuracy. Compare with pruning and distillation.

**Interview prompt:** How do you evaluate whether a quantized model is suitable for production?

**Related index areas:** 06, 28, 35.

## Case-study reading leads (provisional)

The company/topic associations are from the prior preparation, not verified implementation claims. Read the original article before citing its architecture in an interview.

| Company | Reading topic | Index areas |
|---|---|---|
| Shopify | [Transactions and lock contention](https://lnkd.in/ed3DpYUR) | 42, 43 |
| Netflix | [Durable execution](https://lnkd.in/eKYWTw3D) | 27 |
| Uber Eats | [Sharding and query locality](https://lnkd.in/enJneTWH) | 46, 48 |
| Google | [Blast-radius control](https://lnkd.in/exU4HWTw) | 21, 28, 29 |
| OpenAI | [Overload protection and workload isolation](https://lnkd.in/eaNUR9W3) | 07, 21, 28 |
| Spotify | [Precomputation and capacity planning](https://lnkd.in/ecQmp6bm) | 27, 28, 44, 48 |
| Cloudflare | [Cache representation and memory locality](https://lnkd.in/e7p6Uh9d) | 06, 15 |
| Pinterest | [Batch and stream processing](https://lnkd.in/e3et69HH) | 22, 27 |
| Discord | [Distributed tracing](https://lnkd.in/eNQTR_Hy) | 28 |
| Airbnb | [Production workload replay](https://lnkd.in/eef7Cebk) | 18, 28 |

For each case study, explain the original problem, bottleneck, rejected alternatives, failure behavior, measurable outcomes, and trade-offs. Do not claim personal production experience from reading.

## Existing related notes

- [Database indexes and query plans](Database-Indexes-and-Query-Plans.md) and [PostgreSQL lab](../Hands-On/PostgreSQL-Explain-Index-Lab.md)
- [Cache-aside and invalidation](Cache-aside-invalidation.md)
- [Deployment strategies](Deployment-Strategies.md)
- [DDD](DDD.md)
- [Idempotency and retry terminology](../Terminology/Interview-Precision-and-Retry.md)
- [Backend recall](../Terminology/Backend-Recall-2026-10-27.md)

## Study method

Start with short recall, then scenario reasoning, then independent implementation where relevant. Mark explanations heard separately from independently recalled or demonstrated. Preserve existing scores and do not infer mastery from completion of this reading.

## 2026-12-17 · DeepEval

Urgent, self-reported, unassessed. Start from scratch with B03-10 and B03-27. Design supported, contradictory and missing-context examples. Predict each metric separately, compare repeated evaluations with human labels and justify how to handle noisy release decisions. Keep synthetic fixtures and actual execution evidence separate.
