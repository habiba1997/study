# Exam 1 — Java, Spring and persistence

40 questions · suggested time 35–50 minutes · no coding or SQL-writing exercises.

Answer without notes or the answer key. Each MCQ has one best answer. Use Sure when confident, Unsure when tentative or guessing, and DK when you do not know at all. DK needs no guessed answer. Confidence is recorded separately from correctness.

Reply in chat: `1-B-Sure, 2-False-Unsure, 3-DK`. For completion questions: `question number-your words-Sure`. Mention Exam 1 at the start. You may send any batch size, including 10 questions at a time. Short answers only; no explanations required.

If wording is unclear, say `question number-Clarify`; it will not be scored as a knowledge failure. A question is unassessed until answered. Java questions assume ordinary Java 21 semantics unless specified; Spring transaction questions use proxy mode and standard defaults unless specified; PostgreSQL-specific claims are explicitly named.

---

### 1. A Parent reference holds a Child object. Child overrides an instance method and hides a field. Which types determine the method and field selected?

A. Object type for both  
B. Reference type for both  
C. Reference type for the method; object type for the field  
D. Object type for the method; reference type for the field

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 2. A notification service must swap email providers without exposing provider-specific methods. Which design best fits?

A. Put all provider methods on the service interface  
B. Extend each provider SDK  
C. Hold a collaborator implementing a small sending interface  
D. Use a global mutable provider variable

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 3. Which Java statement about primitive numeric conversion is correct?

A. Integer can always be assigned directly to Long  
B. Casting long to int throws automatically on overflow  
C. long is 32-bit  
D. int to long widens automatically; long to int can lose data

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 4. True or false: unboxing a null Integer into an int produces zero.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 5. A money calculation must retain the result of BigDecimal.add. Which statement is correct?

A. add returns a value; compareTo compares numerical value without requiring equal scale  
B. add mutates the receiver  
C. equals always ignores scale  
D. double represents every decimal amount exactly

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 6. True or false: a record containing an ArrayList is deeply immutable without defensive copying.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 7. Which statement is correct?

A. String.concat modifies the original String object  
B. StringBuilder is immutable  
C. StringBuffer never synchronizes methods  
D. String is immutable; StringBuilder and StringBuffer are mutable

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 8. Two unequal keys have the same hash code. What must a HashMap do?

A. Sort the whole map  
B. Reject the second key  
C. Treat them as the same key  
D. Use equality as well as hashing to distinguish keys

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 9. Which combination describes iteration order?

A. LinkedHashSet randomly reorders on every read  
B. All three preserve insertion order  
C. HashSet sorted; TreeSet insertion order  
D. HashSet unspecified; LinkedHashSet insertion order; TreeSet comparator order

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 10. A TreeSet comparator compares only salary. Two different employees have the same salary. What happens when both are added?

A. A runtime exception is mandatory  
B. The set treats comparison result zero as a duplicate  
C. Both always remain because equals is false  
D. The second replaces the first employee object

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 11. Complete: natural ordering is defined by ______.compareTo; an external ordering rule implements ______.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 12. A comparator returns a negative result for compare(a,b). What does this mean?

A. a comes after b  
B. a and b must be equal  
C. a comes before b; a later thenComparing rule applies only if the earlier comparison is zero  
D. The comparator returns the smaller object

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 13. Complete: filter and sorted are ______ operations; collect and min are ______ operations.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 14. You need all orders grouped by customer, retaining multiple orders per customer. Which collector matches that result shape?

A. joining  
B. groupingBy(customerId)  
C. toMap(customerId, order) without a merge function  
D. counting alone

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 15. Which property is essential for a parallel reduction to combine partial results correctly?

A. At least one database call per element  
B. A random identity per worker  
C. A mutable global accumulator shared without coordination  
D. An associative accumulator/combiner and a valid neutral identity

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 16. True or false: orElseGet can defer fallback computation until an Optional is empty, whereas the argument passed to orElse is evaluated before the call.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 17. Complete: a Java resource used by try-with-resources implements ______. Multiple declared resources close in ______ declaration order.

**Your answer:** fill the blank(s)  
**Confidence:** Sure / Unsure / DK

### 18. Which statement about a checked exception is correct?

A. It always terminates the JVM  
B. The compiler requires it to be caught or declared when applicable  
C. It cannot be caught  
D. It happens at compile time, never runtime

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 19. Heap use grows steadily after repeated requests. Which evidence most directly identifies objects retaining memory?

A. Only CPU core count  
B. Only a restart timestamp  
C. Only access-log line count  
D. Heap dump with retained-size and reference-path analysis

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 20. True or false: two objects referencing each other can be garbage-collected when neither is reachable from a GC root.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 21. Several threads increment one volatile int using count++. Which statement is correct?

A. volatile prevents all reordering and all race conditions  
B. volatile creates a distributed lock  
C. Updates can be lost; use an appropriate atomic operation or lock  
D. volatile makes the compound increment atomic

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 22. Two application pods update the same database row. Which mechanism can coordinate them?

A. A larger Java heap  
B. A database concurrency mechanism such as a version check or row lock  
C. synchronized on a separate object in each pod  
D. A static AtomicInteger in each pod

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 23. A bounded executor is full and its queue is full. What needs an explicit policy?

A. Rejecting, slowing, or otherwise handling new work without unbounded accumulation  
B. Increasing the queue forever  
C. Only thread names  
D. Only garbage-collector selection

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 24. For many independent blocking I/O tasks, what is a realistic benefit of virtual threads?

A. They make CPU calculations intrinsically faster  
B. They eliminate locks  
C. They allow many blocking tasks with fewer platform threads, but do not expand database capacity  
D. They make every library operation nonblocking

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 25. Which pairing is correct?

A. sealed: automatic singleton; var: no static checking  
B. Record: automatic deep immutability; sealed: unlimited subclasses  
C. var: runtime dynamic typing; record: mutable fields  
D. var: local type inference; sealed type: restricts permitted direct subtypes

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 26. Why prefer constructor injection for required dependencies?

A. It removes all circular dependencies automatically  
B. Dependencies are explicit and the object can be constructed in tests with substitutes  
C. It creates a new singleton per method call  
D. It guarantees database isolation

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 27. Which order is valid for a typical Spring bean?

A. Destroy, inject, instantiate, initialize  
B. Call application methods before construction  
C. Instantiate, populate dependencies, run initialization callbacks  
D. Initialize before any construction

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 28. With default proxy-based Spring transactions, a nontransactional method calls this.save(), and save is annotated @Transactional. What is the key caveat?

A. The annotation starts a transaction only after save returns  
B. save always opens REQUIRES_NEW  
C. All self-invocation fails compilation  
D. The internal call bypasses the proxy, so its annotation does not start a transaction

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 29. An already transactional service invokes a different proxied bean with REQUIRES_NEW. What normally happens?

A. It disables rollback in both transactions  
B. The outer transaction is suspended and an independent transaction is started  
C. It joins the same physical transaction  
D. It necessarily commits the outer transaction first

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 30. True or false: under standard Spring declarative transaction defaults with no custom rollback rules, every checked exception triggers rollback.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 31. A reactive request handler performs a slow blocking JDBC call on an event-loop thread. What is the concern?

A. JDBC becomes nonblocking automatically  
B. Only JSON serialization is affected  
C. Reactive means blocking work cannot happen  
D. It can block unrelated work on that event loop

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 32. What best describes Spring Boot auto-configuration?

A. It is compile-time generation of every service  
B. It conditionally configures components based on classpath, properties, and existing beans  
C. It always chooses identical beans regardless of dependencies  
D. It ignores all application-defined beans

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 33. Requests wait for DB connections while the database is already overloaded. What is the best first step?

A. Double the pool without measurement  
B. Create a new pool per request  
C. Inspect pool waits, active connections, transaction duration, and DB bottlenecks  
D. Disable all timeouts

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 34. True or false: marking a JPA relationship EAGER guarantees that a JPQL entity query loads all required data in one SQL statement.

**Your answer:** True / False  
**Confidence:** Sure / Unsure / DK

### 35. An endpoint needs only customer ID and order count. Which approach best avoids loading entire object graphs?

A. Use an aggregate query with a DTO/interface projection and inspect generated SQL  
B. Fetch every entity eagerly and count in Java  
C. Enable query cache and ignore SQL shape  
D. Initialize every lazy relationship

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 36. Why is paging a query that fetch-joins a to-many collection risky?

A. Joined rows multiply root entities, making correct database paging difficult  
B. JPA forbids all joins  
C. Pagination always becomes faster  
D. A fetch join removes all duplicates before every SQL LIMIT

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 37. Which combination most directly checks actual SQL mappings and an external API contract?

A. Only a linter  
B. A DB integration test and a consumer/provider contract test  
C. Two mocked repository tests  
D. Only unit tests of getters

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 38. Tests fail with NoSuchMethodError after upgrading one JUnit component. What should you investigate first?

A. HTTP cache headers  
B. Resolved dependency versions and incompatible JUnit artifacts  
C. CPU frequency  
D. Business indexes

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 39. A rolling upgrade will temporarily run old and new services together. Which schema approach is safest?

A. Use expand/contract with compatibility and validation before destructive cleanup  
B. Change every message field incompatibly in one step  
C. Rename and drop old columns before new code starts  
D. Assume rollback only means reverting a container

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 40. A browser edits version 7, while another request saves version 8. What prevents silently overwriting version 8?

A. Use synchronized in each pod  
B. Use a longer HTTP timeout  
C. Reload version 8 and ignore the browser version  
D. Require the original version or If-Match and reject the stale write

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

## Additional concurrency and database race-condition questions

### 41. Two transactions read stock = 1. Both calculate stock - 1 and write the result without a version check or row lock. Which anomaly can occur?



A. Dirty read  
B. Lost update  
C. Phantom read  
D. Write skew

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 42. A transaction checks that a coupon has fewer than 100 redemptions, then inserts a redemption. Two requests can both pass the check at 99. What is the strongest direct protection?



A. A Java synchronized block in each pod  
B. A database constraint or atomic conditional update enforcing the limit  
C. A longer HTTP timeout  
D. Read the count twice without a transaction

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 43. A transaction reads two account rows and another transaction changes one row before the first transaction reads it again. The first transaction sees different committed values. What is this?



A. Dirty write  
B. Non-repeatable read  
C. Lost response  
D. Dead letter

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 44. A Java thread writes a non-volatile shared flag while another thread loops reading it. What guarantee is missing?



A. A database transaction  
B. A happens-before/visibility guarantee  
C. A unique index  
D. A distributed quorum

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

### 45. Two threads acquire locks A and B in opposite order and each waits for the other. Which condition describes the result?



A. Livelock  
B. Starvation  
C. Deadlock  
D. Cache stampede

**Your answer:** A / B / C / D  
**Confidence:** Sure / Unsure / DK

