# System design and AI — hands-on labs

Work locally in disposable environments. Complete one lab independently at a time, record observations, then retest; reading the steps does not establish proficiency.

## Circuit breaker

**Priority:** hands-on implementation. Build two Spring Boot services, caller and dependency. Configure Resilience4j circuit breaker with a small sliding window, minimum calls, failure threshold, open wait and limited half-open probes. Set explicit HTTP timeouts. Use a harmless GET as the fallback exercise.
1. Send successful calls; record CLOSED state.
2. Make the dependency return 503 or delay past the timeout. Observe the threshold and OPEN state, and verify rejected calls never reach the dependency.
3. Restore the dependency. Observe HALF_OPEN probes and return to CLOSED; repeat with an unhealthy probe.
4. Add a bounded retry and bulkhead; explain the ordering and inspect metrics. Never return false success for a failed write.

**Acceptance:** independently explain transition criteria, observe all three states and show a test proving calls are rejected while open.

## WebSocket

**Priority:** hands-on implementation. Build a Spring Boot WebSocket or STOMP notification server and two clients. Compare with SSE for one-way delivery.
1. Connect, subscribe, send a message, observe bidirectional messages and disconnect.
2. Authenticate the connection and authorize subscription/destination; test unauthorized access.
3. Add heartbeat, reconnect and a message ID/cursor; simulate loss and recover missed events from durable storage.
4. Run two server instances and route clients to different instances. Add broker-backed fanout or another explicit distribution mechanism. Test that a message produced on instance A reaches clients on B.

**Acceptance:** demonstrate the connection, fanout, reconnect and security; explain why an open socket does not guarantee durable delivery.

## Other recommended labs

| Topic | Exercise | Acceptance |
|---|---|---|
| Rate limiting | Implement local token bucket, then atomic shared Redis rate limiting across two instances. | Measure allowed vs rejected requests, bursts and failure policy. |
| Consistent hashing | Implement a hash ring with virtual nodes and add/remove nodes. | Compare remapped keys with modulo N and inspect skew. |
| Database indexes | Use the existing [PostgreSQL EXPLAIN lab](PostgreSQL-Explain-Index-Lab.md). | Compare actual plans and write/storage trade-off. |
| Idempotency / Saga | Implement a unique request key and local order workflow with compensation and outbox; inject failures. | Duplicate requests and consumer retries do not duplicate business effects. |
| Pub/sub | Use Kafka groups or RabbitMQ queues to demonstrate independent subscribers and competing consumers. | Demonstrate independent delivery, redelivery and deduplication. |
| Leader election | Use a local lease-backed job with increasing fencing tokens; pause one worker beyond lease expiry. | Old worker cannot write after leadership changes. |
| Durable execution | Persist step state for a small workflow; kill and restart worker after a completed step. | Resume without repeating unsafe side effects. |
| Distributed tracing | Instrument local Spring services with OpenTelemetry and propagate trace context. | Follow a request and an async hop in trace output. |
| Workload isolation | Load-test a bounded executor and separate interactive/background pools. | Interactive traffic remains protected; track p95/p99 and rejects. |
| RAG / vector search | Build a small local document corpus and retrieve via embeddings plus access filters. | Compare retrieval results, test denied docs, cite evidence and abstain when missing. |
| Tool calling | Define a read-only order lookup tool with schema validation and fake local data. | Invalid or unauthorized requests are rejected by host code. |
| Quantization | Compare supported local model precision variants with fixed test inputs. | Record memory, latency and quality differences without assuming universal speedup. |

No production credentials, company systems or real customer data are required. The additional exercises are study targets, not confirmed experience gaps.
