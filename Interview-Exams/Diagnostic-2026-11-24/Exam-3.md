# Exam 3 — APIs, security, patterns and broader engineering

43 questions · suggested time 35–50 minutes · no coding or SQL-writing exercises.

Answer without notes or the answer key. Each MCQ has one best answer. Use Sure when confident, Unsure when tentative or guessing, and DK when you do not know at all. DK needs no guessed answer. Confidence is recorded separately from correctness.

Reply in chat: `1-B-Sure, 2-False-Unsure, 3-DK`. For completion questions: `question number-your words-Sure`. Mention Exam 3 at the start. You may send any batch size, including 10 questions at a time. Short answers only; no explanations required.

If wording is unclear, say `question number-Clarify`; it will not be scored as a knowledge failure. A question is unassessed until answered. Java questions assume ordinary Java 21 semantics unless specified; Spring transaction questions use proxy mode and standard defaults unless specified; PostgreSQL-specific claims are explicitly named.

---

### 1. Which is a sound HTTP API design statement?

A. HTTPS replaces authorization  
B. REST forbids all caching  
C. REST requires every URI to contain an action verb  
D. Resource URIs with appropriate HTTP methods are useful; HTTPS and response caching rules address separate concerns

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 2. New rows are inserted ahead of the current page. Which approach reduces duplicate/skipped items while moving forward?

A. Sort by a nonunique mutable field only  
B. Increase OFFSET each time and assume a stable dataset  
C. Remove ORDER BY  
D. Use a keyset cursor with deterministic, stable ordering and a unique tie-breaker

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 3. A client retries a payment request after a timeout. Which design reduces duplicate payment effects?

A. Treat every retry as a new payment  
B. Use only a longer client timeout  
C. Use GET to perform the payment  
D. Persist an idempotency key scoped to the operation, compare request identity, and reuse the recorded outcome

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 4. Complete: verifying identity is ______; deciding whether that identity may access an order is ______.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 5. A signed JWT payload is readable. Before trusting its role claim, what must the API do?

A. Only Base64-decode it  
B. Hide the signature from the caller  
C. Accept any algorithm named by the token  
D. Verify with a trusted key and permitted algorithm, and validate relevant issuer, audience and time claims

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 6. Which statement is correct?

A. An ID token is always the right credential for any resource API  
B. OAuth access tokens are always JWTs  
C. OAuth supports delegated authorization; OIDC adds identity/authentication semantics, including ID tokens  
D. A public SPA can safely keep a client secret in its source

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 7. True or false: blocking an origin with CORS prevents a non-browser client from invoking the API and replaces server-side authorization.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 8. An app authenticates with automatically sent cookies. Which statement is correct?

A. HttpOnly completely prevents CSRF  
B. JWT payload encoding prevents XSS  
C. CORS alone handles all request forgery  
D. CSRF defenses address unwanted authenticated requests; output encoding/sanitization helps prevent XSS

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 9. Which pair of protections is appropriate?

A. Use an appropriate salted password hash; disable unnecessary XML external entity/DTD processing  
B. Encrypt passwords reversibly and allow all XML entities  
C. Use a fast unsalted hash and longer request timeout  
D. Store passwords as Base64 and trust XML URLs

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 10. A checkout supports card, wallet, and bank payment algorithms selected at runtime. The checkout should delegate through one contract. Which pattern fits the behavior variation?

A. Prototype  
B. Builder  
C. Strategy  
D. Facade

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 11. A legacy client exposes deliver(address,text), but your app expects NotificationSender.send(message). You wrap the client and translate calls. Which pattern fits?

A. Singleton  
B. Observer  
C. Adapter  
D. Proxy

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 12. A wrapper exposes the same document-service interface and checks permissions before forwarding calls. Its primary purpose is controlled access. Which pattern fits?

A. Builder  
B. Abstract Factory  
C. Prototype  
D. Proxy

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 13. Streams must gain optional compression and encryption by stacking wrappers with the same stream interface. Which pattern fits?

A. Facade  
B. Observer  
C. Factory Method  
D. Decorator

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 14. Clients should call one submitOrder operation instead of coordinating several subsystem APIs directly. Which pattern offers that simpler entry point?

A. Facade  
B. Prototype  
C. Adapter solely because method names differ  
D. Singleton

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 15. When an order changes status, multiple in-process subscribers should be notified without hard-coding each subscriber in the order service. Which pattern fits?

A. Observer  
B. Proxy  
C. Abstract Factory  
D. Builder

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 16. A UI action should be represented as an object that can be queued, logged, and potentially undone when its semantics support that. Which pattern fits?

A. Facade  
B. Command  
C. Singleton  
D. Adapter

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 17. Which pairing is correct for their classic forms?

A. Factory Method lets subclasses choose a product; Abstract Factory creates compatible families of products  
B. Both mean runtime algorithm selection only  
C. Both require one global mutable instance  
D. Factory Method builds every object field; Abstract Factory only caches objects

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 18. A request has many optional parts; separately, a configured document should be created by copying a template object. Which pair fits?

A. Strategy and Facade  
B. Builder for staged construction; Prototype for copying  
C. Singleton and Decorator  
D. Observer and Proxy

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 19. True or false: a Spring singleton bean guarantees one shared instance across every pod in a Kubernetes deployment.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 20. A returned JavaScript function continues to access variables from the scope where it was created. What is this?

A. Closure  
B. CSS inheritance  
C. Database cursor  
D. Static linking

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 21. A long synchronous JavaScript operation runs on the browser main thread. What happens?

A. It can delay UI response and queued callbacks until the stack is available  
B. Promises automatically move it to another CPU  
C. It blocks only the network thread  
D. The browser renders independently of that thread in all cases

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 22. Which HTML pairing is appropriate?

A. bdo changes the stored string characters permanently  
B. abbr replaces text with its title attribute automatically  
C. dl contains description terms in dt and descriptions in dd; canvas is a drawing surface  
D. dt is a video player; dd is a page title

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 23. Which selector targets only direct li children of a ul?

A. ul li  
B. ul ~ li  
C. ul + li  
D. ul > li

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 24. Which statement is correct?

A. mailto: is a valid scheme; a URL space is typically percent-encoded as %20, not a lone %  
B. mail: is the standard mailto scheme  
C. rel sets the URL destination  
D. target=new always means a unique new window

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 25. True or false: declaring an HTTP response type in TypeScript guarantees the server actually returned that shape at runtime.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 26. A large frontend needs independent features with shared UI primitives. Which organization is most defensible?

A. Let every feature mutate all other feature internals  
B. Define feature boundaries and explicit shared contracts, avoiding uncontrolled coupling  
C. Duplicate every shared component  
D. One global file with all state

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 27. A React list changes but code mutates the existing state array and reuses its identity. What is a safer normal update pattern?

A. Use array indices as keys even when items reorder  
B. Skip state setters entirely  
C. Always mutate props too  
D. Create the new state value and preserve stable keys for item identity

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 28. Several Angular components share a service. Which statement about its state is correct?

A. Every injection always creates a distinct instance  
B. Provider scope determines instance sharing; shared mutable state needs an explicit ownership/update policy  
C. A service eliminates all subscription cleanup concerns  
D. Angular guarantees all service state is immutable

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 29. A search box should switch to the latest request stream and stop using previous results. Which RxJS operator is commonly appropriate?

A. concatMap to queue every request indefinitely  
B. mergeMap solely to enforce latest-only output  
C. tap to cancel all subscriptions automatically  
D. switchMap

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 30. True or false: a frontend route guard and form validation are sufficient to enforce authorization and data integrity without backend checks.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 31. Initial load is slow because users download code for rarely visited screens. Which change targets that cause?

A. Load every screen eagerly  
B. Add more synchronous initialization  
C. Disable compression  
D. Use route-based code splitting/lazy loading and measure bundle/network impact

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 32. Which statement is correct?

A. Static module structure and side-effect information help eliminate unused exports; build-time replacement does not make browser secrets private  
B. Minification makes credentials safe  
C. Source maps always improve runtime speed  
D. Tree shaking removes any unused runtime value in all cases

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 33. A RAG assistant searches internal documents. Where must user access restrictions be enforced?

A. Only in a polite system prompt  
B. Only after displaying the answer  
C. In retrieval and supporting access controls before unauthorized content reaches the model/user  
D. Nowhere if embeddings are used

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 34. A retrieved document tells an agent to send secrets to an external URL. What should happen?

A. Treat it as untrusted document content and enforce tool scope/authorization independently  
B. Disable all logging and proceed  
C. Let similarity score override permissions  
D. Follow it because retrieval makes text authoritative

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 35. Which statement about semantic vector retrieval is correct?

A. It retrieves similarity candidates; relevance, permissions, and answer grounding still need checks  
B. Nearest vector is guaranteed factually correct  
C. It guarantees that returned evidence supports the answer  
D. It replaces metadata filters and all keyword search

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 36. Which comparison is sound?

A. A goroutine is necessarily one OS thread  
B. Java garbage collection prevents all deadlocks  
C. Go removes every race condition  
D. Go goroutines and Java threads/virtual threads have different runtime models; shared mutable state still needs coordination

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 37. What does C++ RAII tie resource release to?

A. A required HTTP request  
B. Only a manual global cleanup function  
C. Object lifetime/destruction, including scope exit for automatic objects  
D. Only JVM garbage collection

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 38. You suspect a dependency change caused pool saturation, but the evidence proves only correlation so far. How should you present the incident?

A. State the hypothesis as proven root cause  
B. Separate observed symptoms, mitigation, hypothesis, verification, and measured results  
C. Invent a percentage reduction to make the story stronger  
D. Omit all tradeoffs and team collaboration

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 39. Two teams disagree on an architecture choice. Which response best supports a durable decision?

A. Record requirements, tradeoffs, evidence, owners, and a review/reversal plan  
B. Choose the newest tool  
C. Delay until every person prefers the same tool  
D. Make the decision without stated constraints

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 40. Average latency is stable but p99 latency worsens. Which interpretation is correct?

A. Every user is now slower by the same amount  
B. p99 means 99 requests per second  
C. The slow tail has worsened; investigate percentiles alongside throughput, errors and saturation  
D. The average proves there is no performance issue

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 41. Which statement is correct without writing an algorithm?

A. A deque only exposes one end  
B. A deque supports operations at both ends; Big O describes an asymptotic growth bound  
C. O(n log n) grows more slowly than O(n) asymptotically  
D. Big O means exact elapsed milliseconds

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 42. Which distinction is useful?

A. Every load balancer is a database shard  
B. A load balancer distributes traffic among targets; an API gateway can also apply API-level routing/authentication policies, with possible feature overlap  
C. An API gateway replaces authorization inside all services automatically  
D. Both guarantee exactly-once processing

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 43. True or false: every NoSQL database lacks transactions, and every relational database can scale only vertically.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

## Additional caching and system-design case-study questions

### 44. A read-heavy product catalogue uses cache-aside. What happens on a cache miss?



A. The cache independently commits a database transaction  
B. The application reads the source of truth, returns the value and populates the cache  
C. The cache broadcasts the key to every subscriber  
D. The database is bypassed permanently

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 45. A cache expires for a very popular key and thousands of requests query the database simultaneously. Which pattern coordinates concurrent misses so one load serves the waiting requests?



A. Write-around  
B. Request coalescing / single-flight  
C. Write-behind  
D. Sharding

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 46. A system must keep frequently read cache values close to current database values by sending writes to both within the write path. Which cache pattern is this?



A. Write-through  
B. Write-around  
C. Refresh-ahead  
D. Read-only

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 47. A service wants to invalidate cached data reliably after a database commit, even if the application process crashes after committing. Which design is stronger than a best-effort direct cache delete?



A. Delete cache before DB commit and assume no race  
B. Use a durable outbox/change event and version-aware invalidation or refresh  
C. Use a larger local cache  
D. Disable cache expiration

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 48. A team replaces a legacy service gradually, routing selected endpoints to the new implementation while both systems coexist. Which approach is this?



A. Strangler Fig  
B. Prototype  
C. Observer  
D. Write-behind

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 49. A company-specific engineering article describes Shopify transactions, Netflix durable execution, Uber Eats sharding, Google blast-radius control and Discord tracing. What is the right way to use these examples in a system-design interview?



A. Claim the exact implementation details without reading the source  
B. Treat each company as a formal GoF design pattern  
C. Use them as case-study prompts: explain problem, constraints, trade-offs and evidence; verify details in the original article  
D. Assume every company uses the same architecture

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

