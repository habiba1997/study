# Caching patterns A–Z — domain gap

**Status:** Explicitly reported learning gap. Habiba knows only some of these patterns and wants a full foundation-to-advanced discussion. This is not yet assessed.

## 1. Why cache?

A cache stores a reusable copy of data closer to the caller to reduce latency, database load or repeated computation. Every cache introduces questions of freshness, invalidation, memory bounds, consistency, failure behavior and observability. First define the source of truth and acceptable staleness.

## 2. Seven patterns from the supplied post

| Pattern | Flow | Use and trade-off |
|---|---|---|
| Cache-aside (lazy loading) | Application checks cache; on miss reads DB and populates cache. | Flexible and common; application owns load/invalidation. Cold misses and stampedes need handling. |
| Read-through | Application reads cache; cache loader fetches from source on miss. | Centralizes loading; requires cache/provider integration and careful loader behavior. |
| Write-through | Write path updates cache and backing store together. | Read-after-write freshness can improve; latency and cross-store atomicity are not automatically guaranteed. |
| Write-behind (write-back) | Write cache first; persistence happens asynchronously/later. | Can absorb write bursts; crash/data-loss and ordering risks require durable queueing and explicit recovery. |
| Write-around | Writes go to DB, bypass cache; later reads populate cache. | Avoids polluting cache with write-once data; first read after write misses. |
| Refresh-ahead | Refresh hot entries before expiry while serving current value. | Reduces expiry latency; can waste work or serve stale data if refresh fails. |
| Request coalescing (single-flight) | Concurrent misses for one key share one in-flight load. | Prevents cache stampede; requires timeout, cancellation and failure propagation rules. |

Terminology varies by product/library. For example, a library's loading cache may resemble read-through, but implementation semantics should be checked rather than assumed.

## 3. Cache placement and hierarchy

- **Client/browser cache:** HTTP Cache-Control, ETag, Last-Modified and CDN behavior; validate private versus public data.
- **CDN/edge cache:** geographically close static or cacheable responses; vary by headers/query and avoid leaking personalized content.
- **Reverse-proxy/API cache:** cache selected HTTP responses; key must include all representation dimensions.
- **Application/local cache:** in-process Caffeine; very fast but per-instance and not shared.
- **Distributed cache:** Redis or Memcached shared by service instances; network hop and operational failure become part of request path.
- **Multi-level cache:** L1 local plus L2 distributed; invalidation/version propagation is harder.

## 4. Cache policies and data structures

- **TTL:** time-to-live bounds how long an entry remains; expiration does not guarantee synchronized freshness.
- **Eviction:** LRU approximates recency, LFU frequency, FIFO insertion age; policies differ by engine.
- **Admission:** decide whether a new item deserves cache space; scan-resistant policies avoid one-off traffic evicting hot data.
- **Negative caching:** cache absence/not-found briefly; invalidate when the entity is created.
- **Stale-while-revalidate:** serve a bounded stale value while refreshing in background.
- **Jittered TTL:** randomize expiry to avoid synchronized expiration waves.
- **Cache key design:** include tenant, locale, authorization scope, query parameters and version where relevant; avoid sensitive data exposure.
- **Serialization:** JSON, binary or native structures trade readability, CPU and payload size.

## 5. Cache invalidation and consistency

Common strategies: explicit delete after successful DB commit; update cache after commit; versioned keys; TTL; event-driven invalidation via transactional outbox/CDC; write-through. No single strategy is universally correct.

A classic stale-refill race:
1. Reader misses cache and reads old DB value.
2. Writer commits new DB value and invalidates cache.
3. Reader finishes late and writes its old value into the now-empty cache.

Solutions include version-aware writes (reject older version), invalidation events with ordering/version, short TTL as a bound, request coalescing, or cache population guarded by source version. Deleting before DB commit can create another stale window. A direct best-effort cache delete after commit can be lost if the process crashes; durable outbox/event delivery improves reliability.

## 6. Stampede, penetration and avalanche

- **Stampede / thundering herd:** many callers recompute the same expired/missing key. Use single-flight, lock with fencing where necessary, stale-while-revalidate, refresh-ahead, jitter and bounded concurrency.
- **Cache penetration:** repeated requests for nonexistent keys hit DB. Use short negative cache, validation and rate limiting.
- **Cache avalanche:** many keys expire together or cache cluster fails. Use TTL jitter, staged warmup, fallback limits and load shedding.
- **Hot key:** one key overloads a node; replicate/read fanout, split key, local L1 or application-side coalescing may help.

## 7. Cache failure and operations

Decide fail-open versus fail-closed per data and operation. A cache outage can shift load to the database; protect the source with bulkheads, rate limits and bounded fallback. Monitor hit/miss ratio, eviction, memory, latency, hot keys, stale serves, load failures and DB fallback rate. Do not use cache as the only durable record for critical business data unless the persistence guarantees are deliberately designed.

## 8. Interview questions

1. Compare cache-aside and read-through.
2. When would you choose write-through, write-behind or write-around?
3. Why is write-behind dangerous for payments or inventory?
4. How does request coalescing prevent a cache stampede?
5. Explain stale-refill race after invalidation.
6. Why does TTL not prove consistency?
7. How do LRU and LFU differ?
8. How would you design cache keys for tenant-specific data?
9. What happens to DB load when Redis is unavailable?
10. How would you cache negative results safely?
11. What is stale-while-revalidate?
12. How do local L1 and distributed L2 caches complicate invalidation?
13. How do you avoid cache penetration and avalanche?
14. When should a cache be bypassed for read-your-writes?

## 9. Hands-on sequence

1. Implement Spring `@Cacheable` cache-aside with Caffeine; inspect cache keys and TTL.
2. Replace L1 with Redis; run two service instances and show shared cache state.
3. Implement write-through and write-around and measure DB/cache behavior.
4. Simulate 100 concurrent misses; add request coalescing and compare DB calls.
5. Reproduce stale-refill race with latches; add version-aware cache writes.
6. Simulate Redis outage and cache avalanche; protect DB with bulkhead and rate limit.
7. Add metrics for hit ratio, latency, evictions and fallback load.

## Source basis

The seven named patterns and brief descriptions are from the caching post supplied by Habiba. The remaining sections extend those source topics with general cache architecture, failure modes and practice scenarios.
