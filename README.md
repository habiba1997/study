# Study

Personal software engineering interview preparation: Java and Spring, frontend development, architecture patterns, project references, and principal-level self-assessment.

## Contents

- Java and Spring, frontend, and architecture cheat sheets
- Interview preparation notes and project discussion prompts
- A Java reference PDF and principal engineer self-assessment PDF

## Terminologies and interview recall

Start with the [52-topic interview index](interview-topic-index.md), [gap history](Gaps/README.md), [terminology recall bank](Gaps/Terminology/System-Design-and-AI-Recall.md), [detailed concept notes](Gaps/Domains/System-Design-and-AI-Concepts.md) and [hands-on labs](Gaps/Hands-On/System-Design-Labs.md). The tables below are a front-page recall list, not a list of confirmed weaknesses. Circuit breakers and WebSockets are practical priorities. Existing assessment evidence remains in its original notes.

### System design

| Term | Definition | Index areas |
|---|---|---|
| Rate limiting | Limits requests or work per identity and time window to protect capacity. | 09, 15, 21, 28 |
| Consistent hashing | Maps keys and nodes to a shared hash space so membership changes remap only a subset of keys. | 03, 46, 48 |
| CAP theorem | During a network partition, linearizable consistency and availability cannot both be guaranteed for all requests. | 21, 47, 48 |
| Database indexes | Auxiliary data structures that accelerate eligible queries at the cost of storage and write maintenance. | 13, 40, 41 |
| Idempotency | Repeating the same logical operation has the same intended effect as performing it once. | 09, 22, 24 |
| Circuit breaker | Stops calling a failing dependency temporarily, then allows controlled recovery probes. | 21, 28 |
| WebSockets | Persistent, full-duplex message channel between client and server. | 09, 12, 21, 33 |
| Publish/subscribe (pub/sub) | Publishers send events to topics independently of individual subscribers. | 15, 21, 22 |
| Saga | Coordinates local transactions across services using compensating business actions. | 24, 25 |
| Leader election | Selects an active leader among distributed participants. | 21, 28, 47 |

### Production engineering

| Term | Definition | Index areas |
|---|---|---|
| Transaction | A unit of database work that commits or rolls back together. | 11, 42, 43 |
| Lock contention | Waiting caused by incompatible locks on shared resources. | 42, 43 |
| Durable execution | Persists workflow progress so work can recover after process failure. | 27 |
| Sharding | Distributes subsets of a dataset across separate nodes. | 46, 48 |
| Query locality | Places related data together so common queries avoid remote shards or network hops. | 46, 48 |
| Blast radius | Scope of components, workloads or users affected by a failure or change. | 21, 28, 29 |
| Overload protection | Bounds demand or sheds work before resources become saturated. | 07, 21, 28 |
| Workload isolation | Separates resource pools or failure domains so workloads cannot easily starve one another. | 07, 21, 28 |
| Precomputation | Calculates results ahead of requests to reduce serving latency. | 27, 44, 48 |
| Capacity planning | Estimates resources needed for anticipated workload and performance objectives. | 28, 48 |
| Cache representation | Physical or logical encoding of cached entries affecting memory and access cost. | 06, 15 |
| Memory locality | Accessing nearby or recently used memory to exploit CPU caches. | 03, 06 |
| Batch processing | Processes bounded sets of data, often on a schedule. | 22, 27 |
| Stream processing | Continuously processes arriving events, often with state and windows. | 22, 27 |
| Distributed tracing | Correlates spans across services to follow an end-to-end request or event. | 28, 37 |
| Production workload replay | Replays representative recorded traffic in a controlled environment to validate changes. | 18, 28 |

### AI engineering

| Term | Definition | Index areas |
|---|---|---|
| Tokens | Units produced by a tokenizer; a token is not necessarily a word. | 35 |
| Embeddings | Numerical vectors encoding features or meaning of an item. | 35 |
| Attention | Weights information from other positions to compute contextual representations. | 35 |
| Transformer | Neural architecture built from attention and feed-forward layers. | 35 |
| Next-token prediction | Estimates probabilities of possible next tokens conditioned on context. | 35 |
| Temperature | Rescales logits before sampling; changes randomness rather than truthfulness. | 35 |
| Context window | Maximum token span available to a model invocation under its limits. | 35 |
| Training | Optimizes model parameters using examples and an objective. | 35 |
| Fine-tuning | Further trains a pretrained model or adapters for a target behavior. | 35 |
| RAG (retrieval-augmented generation) | Retrieves external evidence at inference time and supplies it to the model. | 35 |
| Vector search | Finds vectors close to a query vector under a chosen similarity metric. | 35 |
| Hallucination | Plausible but false or unsupported model output. | 35 |
| Tool calling | Model proposes a structured tool call; the application validates and executes it. | 35 |
| Gradient descent | Iteratively updates parameters in a direction that reduces the objective. | 35 |
| Quantization | Uses lower numerical precision for weights or activations to reduce resource cost. | 06, 28, 35 |

### Supporting terminology

| Term | Definition | Index areas |
|---|---|---|
| Token bucket / leaky bucket | Replenished credits allow bounded bursts; leaky-bucket shaping drains queued work at a controlled rate. | 09, 21 |
| Bulkhead | Separate pools or concurrency limits contain resource exhaustion. | 07, 21 |
| Backpressure | Feedback slows upstream producers or limits admission when consumers cannot keep up. | 07, 22 |
| Exponential backoff and jitter | Increasing randomized delays between bounded retries reduce retry synchronization. | 21, 22 |
| Load shedding | Rejects or drops selected work during overload to preserve critical capacity. | 21, 28 |
| Fencing token | Increasing leadership generation checked by the resource to reject stale writers. | 21, 47 |
| At-least-once delivery | Messages may arrive more than once; consumers must handle duplicates. | 22, 24 |
| Transactional outbox | Stores event intent atomically with business data and publishes asynchronously. | 24, 50 |
| Consumer lag | Distance between log progress and committed consumer position. | 22 |
| Trace / span | A trace links operations; a span describes one timed operation. | 28 |
| p95 / p99 latency | Latency thresholds at or below which 95% / 99% of observations finish. | 28 |
| WAL | Write-ahead log persists change records before corresponding dirty data pages; supports recovery and replication. | 42, 47, 49 |
| MVCC | Multi-version concurrency control uses row versions and snapshots for concurrency. | 42 |
| CQRS | Command Query Responsibility Segregation separates write and read models. | 23 |
| Cache-aside | Read cache first, load backing store on a miss, populate cache. | 15 |
| Cache stampede | Many concurrent requests regenerate the same missing or expired value. | 15 |
| JWT nbf | Not-before claim: do not accept token before specified time, allowing configured clock skew. | 16 |
| Comparator / Comparable | External ordering versus a type's natural ordering. | 03 |
| Intermediate / terminal stream operation | Intermediate operations build a lazy pipeline; terminal operations consume it. | 04 |
| Cosine similarity | Similarity based on vector angle; model and metric must be compatible. | 35 |
| ANN | Approximate nearest-neighbor search trades retrieval recall for speed. | 35 |
| MCP | Model Context Protocol standardizes connections between AI hosts and external tools/resources. | 35 |
| KV cache | Stores prior attention key/value representations to reduce repeated autoregressive inference computation. | 35 |

### Redis queue and scheduler terminology


| Redis job queue | Application pattern that stores work in Redis and lets workers claim and process it. | 15, 21, 22, 27 |
| Delayed job / scheduler lag | Work eligible at a future timestamp / delay between intended and actual execution. | 27, 28 |
| ZSET | Ordered Redis sorted set; score can represent a due timestamp. | 15, 27 |
| Redis Streams / consumer group | Append-only log and shared worker group with pending-entry tracking. | 22, 27 |
| PEL / XACK / XAUTOCLAIM | Pending Entries List, acknowledgement and reclaim of idle unacknowledged entries. | 22, 27 |
| Visibility timeout | Period after claim before unacknowledged work may be reclaimed. | 22, 27 |
| Dead-letter queue | Separate destination for jobs that exhaust retry policy. | 22, 27 |
| Poison message | Job that repeatedly fails due to data or deterministic processing error. | 22, 27 |
| Atomic claim | Indivisible due-job claim/transfer that prevents competing schedulers claiming the same occurrence. | 21, 27 |

Detailed learning path: [Redis as a queue and scheduler](Gaps/Domains/Redis-Queue-and-Scheduler.md). This is an explicitly requested depth gap; understanding and hands-on implementation have not yet been assessed.

### New large learning gaps

- [Concurrency and race conditions](Gaps/Domains/Concurrency-and-Race-Conditions.md)
- [Caching patterns A–Z](Gaps/Domains/Caching-Patterns-A-to-Z.md)
- [Microservices and system-design patterns](Gaps/Domains/Microservices-and-System-Design-Patterns.md)
- [Updated three-part diagnostic: 144 questions](Interview-Exams/Diagnostic-2026-11-24/README.md)

### Production case-study reading list

- Shopify — Transactions and lock contention
- Netflix — Durable execution
- Uber Eats — Sharding and query locality
- Google — Blast-radius control
- OpenAI — Overload protection and workload isolation
- Spotify — Precomputation and capacity planning
- Cloudflare — Cache representation and memory locality
- Pinterest — Batch and stream processing
- Discord — Distributed tracing
- Airbnb — Production workload replay

The [source notes](Gaps/Domains/System-Design-and-AI-Concepts.md#scope-and-evidence) distinguish verified screenshot headings, provisional case-study leads and four pending LinkedIn posts. Do not treat reading as evidence of mastery.

## Use

This is a reading and study collection, not a runnable software project. Open Markdown files in any Markdown editor and PDFs in a PDF reader. The notes cover Java/Spring, frontend development, architecture patterns, interview practice, and senior engineering topics.

Client-specific reference files, resumes, and unrelated practice exercises remain in the local source folder and are excluded from this public repository.

## Exam question banks

- [Valeo/Babelio exam questions and concise answers](Interview-Exams/Valeo-Babelio-2026-11-13.md) — 26 distinct prompts from the screenshots and recalled deque question. [Follow-up practice gaps](Gaps/Domains/Valeo-Exam-Follow-Up-2026-11-13.md).

- [Senior Java interview question bank](Interview-Exams/Accenture-Senior-Java-2026-12-08.md) — 35 unanswered prompts from supplied screenshots, with short answer checks; mix into future exams without changing the diagnostic's historical results.

## Frontend learning path · January 2027

[Backend-focused full-stack preparation](Frontend/README.md) · [Weekly plan](Frontend/Weekly-Study-Plan.md) · [Topic coverage](Frontend/Coverage-Matrix.md) · [Original Angular and React revision](Angular-React-Interview-Plan.md). Frontend exams remain deferred.
