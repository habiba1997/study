# System design and AI terminology — recall bank

A listed term is a recall or depth target, not evidence of a weakness or mastery. Circuit breakers and WebSockets are hands-on priorities; indexes and idempotency already have existing gap notes. Reuse the existing assessment history; do not duplicate broad topics or assign scores without an independent answer.

Hide the definition, recall the term or give a one-sentence explanation, then give an example. Rotate existing and new terms; record evidence only after independent recall. No new schedule is created here.

[52-topic index](../../interview-topic-index.md) · [Depth notes](../Domains/System-Design-and-AI-Concepts.md) · [Labs](../Hands-On/System-Design-Labs.md)

## System design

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

## Production engineering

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

## AI engineering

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

## Supporting vocabulary and existing recall terms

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

Existing notes: [JWT parts](JWT-Parts.md), [retry and precision](Interview-Precision-and-Retry.md), [Java comparators](Java-Comparators-and-Complexity.md), [backend recall](Backend-Recall-2026-10-27.md), [Notion terms](../../notion-revision/terms-339fc75c.md).


## Redis queue and scheduler terminology

| Term | Definition | Index areas |
|---|---|---|
| Redis job queue | Application pattern that stores work in Redis and lets workers claim and process it. | 15, 21, 22, 27 |
| Producer / consumer | Producer enqueues work; consumer or worker claims and executes it. | 22, 27 |
| Delayed job | Work that becomes eligible at a specified future timestamp. | 27 |
| Redis sorted set (ZSET) | Ordered collection of unique members scored numerically; useful for due-time indexes. | 15, 27 |
| Redis Stream | Append-only message log supporting range reads and consumer groups. | 22, 27 |
| Consumer group / PEL | Stream workers share entries; Pending Entries List tracks delivered but unacknowledged entries. | 22, 27 |
| XACK / XAUTOCLAIM | Acknowledge processed stream entries / reclaim sufficiently idle pending entries. | 22, 27 |
| Visibility timeout | Period after claim before an unacknowledged job can be reclaimed. | 22, 27 |
| Dead-letter queue (DLQ) | Separate destination for jobs that exceed retry policy or cannot be processed. | 22, 27 |
| Job idempotency | Ensures redelivery or retry does not repeat the business effect. | 09, 24, 27 |
| Scheduler lag | Difference between intended run time and actual time a job becomes eligible or starts. | 27, 28 |
| Poison message | Job that repeatedly fails due to its data or deterministic processing error. | 22, 27 |
| Fencing token | Monotonically increasing token that lets a resource reject stale lease holders. | 21, 27, 47 |
| Atomic claim | Single indivisible operation that claims due work and prevents competing schedulers from claiming it simultaneously. | 21, 27 |


## Concurrency, caching and microservices terminology

| Term | Definition | Index areas |
|---|---|---|
| Lost update | Concurrent writes based on the same prior value overwrite one another. | 07, 42, 43 |
| Dirty read / dirty write | Read uncommitted data / overwrite another uncommitted write. | 42, 43 |
| Non-repeatable / phantom read | Same row changes between reads / predicate query returns a changed row set. | 42, 43 |
| Write skew / read skew | Concurrent transactions jointly violate an invariant / observe values from inconsistent points in time. | 42, 43 |
| TOCTOU | Time-of-check to time-of-use race between validating a condition and acting on it. | 21, 42 |
| Data race | Conflicting unsynchronized memory accesses, at least one a write. | 07 |
| Happens-before | Memory-model ordering relationship that establishes visibility and ordering guarantees. | 07 |
| ABA problem | Compare-and-set sees the same value after an unnoticed A→B→A transition. | 07, 21 |
| Deadlock / livelock / starvation | Circular waiting / repeated activity without progress / unfair denial of resources. | 07, 42 |
| Request coalescing | Concurrent cache misses for one key share one in-flight load. | 15 |
| Read-through / write-through | Cache loads on read miss / write path updates cache and backing store. | 15 |
| Write-behind / write-around | Cache defers backing-store writes / write bypasses cache. | 15 |
| Refresh-ahead | Refreshes hot entries before expiration. | 15 |
| Cache penetration / avalanche | Repeated misses for absent keys / many expirations or cache failure causing a load surge. | 15, 21 |
| Stale-while-revalidate | Serves bounded stale data while refreshing in background. | 15 |
| Strangler Fig | Gradually replaces a legacy system by routing functionality to a new implementation. | 21, 29 |
| API composition | Aggregates data from multiple service APIs at request time. | 21 |
| Anti-corruption layer | Translates an external model so it does not contaminate a local domain model. | 21, 25 |
| Cell-based architecture | Partitions workload into bounded failure domains to limit blast radius. | 21, 28 |
| CQRS / event sourcing | Separate command and query models / persist state changes as an event history. | 21, 23, 24 |
| Read-your-writes | A client sees its own committed update on a subsequent read. | 21, 42 |
| Split brain | Multiple nodes act as authoritative leader at the same time. | 21, 47 |
| Priority inversion | High-priority work waits on a resource held by lower-priority work. | 07 |

## LangGraph recommendation workflow terms — 2026-12-01

- **Fan-out:** One starting task creates separate work items for each active provider. In Gapilytics, `Send('provider', {code})` schedules a provider-node run per configured provider, up to the graph concurrency limit.
- **Fan-in / collect:** Wait for those provider runs and combine their outputs before ranking. A failed provider can contribute zero candidates while healthy providers still contribute results.
- **Reducer:** A function that merges concurrent updates to one graph-state field. Here `runs` uses `(previous, incoming) => previous.concat(incoming)` so each provider's `WorkerResult[]` is added rather than overwriting another provider's result. It does not rank or validate resources.
- **MCP SDK:** A library implementing Model Context Protocol. The Learning Service client calls `listTools` to read tool names/descriptions/input schemas and `callTool` to execute an allowed tool. Learning Resources MCP runs the server-side handlers. The SDK handles protocol messages; the application still chooses and validates arguments.
- **Planning strategy:** Deterministic planning uses code to build known tool arguments. Model planning asks `learning.tool-planner` to choose arguments from discovered, allowed tool schemas. Both still require authorization, schema checks and grounded outputs.

Recall: If three provider nodes each return one `WorkerResult`, what does the `runs` reducer contain before ranking? Why does the tool schema being discovered not automatically repair a stale deterministic request builder?

## MCP tool calls — 2026-12-01

- **`listTools`:** An MCP client asks a server which tools it currently exposes. The response contains tool names, descriptions and argument schemas. Listing is discovery; it does not execute a search.
- **`callTool`:** An MCP client asks the server to run one named tool with an arguments object. The application must choose an allowed name and validate arguments first.
- **Fan-out in this project:** LangGraph schedules one provider worker for each active provider. Each worker discovers and calls that provider's allowed tools. Fan-out concerns parallel provider work; `listTools` and `callTool` occur inside a worker.

Recall: Does `listTools` return learning links? What extra information must be supplied to `callTool`?

## Test harness — 2026-12-01

A **test harness** is a program that sets up the system under test, supplies controlled inputs, runs it, and records outputs. In the Learning comparison, the harness starts an isolated application instance, submits the same search requests under deterministic and model-planned strategies, bypasses saved recommendations, and records results. It is not a user-facing feature or an MCP tool.

Recall: Who chooses the comparison strategy in the local experiment: the employee's UI request, LangGraph, or the test harness?
