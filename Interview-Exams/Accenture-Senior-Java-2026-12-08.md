# Senior Java interview questions — supplied post, 8 December 2026

Source: two screenshots supplied by Habiba of a LinkedIn post describing an Accenture Senior Software Engineer interview. The short LinkedIn URL was inaccessible, so the screenshots are the source. These are **unanswered practice prompts**, not observed weaknesses or verified interview questions. Use alongside the existing [diagnostic](Diagnostic-2026-11-24/README.md); do not alter its 144-question count or historical scores.

**Exam use:** mix 3–5 questions per session across categories. Answer each with Sure / Unsure / DK, then compare with the checks below. Rotate SQL with other subjects. For S1–S7, ask for a short real example, not just a definition. D1 is a hands-on coding prompt; let Habiba write the solution herself.

## Maven, delivery and testing

- **B1** What does a Maven build do, and how is a lifecycle phase different from a plugin goal?
- **B2** What does `mvn clean install` do? Which lifecycle phases run, and where is the artifact installed?
- **B3** Walk through how a code change reaches production in your actual team, from commit through review, CI, artifact, deployment, checks and rollback. Distinguish your contribution from the team process.
- **B4** What do line, branch and overall code coverage measure? What can high coverage fail to prove?
- **B5** A coverage threshold fails the build. How do you find the uncovered behavior and improve meaningful tests?
- **T1** How do you verify a collaborator method was called twice with Mockito?
- **T2** In what legacy situations was PowerMock used? How would you approach static, final or constructor-bound code in a modern Java/JUnit 5 project?

## Core Java and concurrency

- **J1** What does `final` mean on a local variable, field, method and class? Can the object referred to by a final variable change?
- **J2** What is garbage collection in Java, and how are reachability and memory reclamation related?
- **J3** How would you investigate an `OutOfMemoryError` in production? What would you inspect before increasing heap size?
- **J4** What do `AtomicInteger` and compare-and-set provide? When is one atomic variable insufficient?
- **J5** What guarantees does `volatile` give? Why is `counter++` unsafe on a volatile int?
- **J6** Compare `volatile` and `synchronized` for visibility, atomicity and mutual exclusion.
- **J7** How would you reduce lock contention without breaking a shared-state invariant? What would you measure?
- **J8** What is a `BlockingQueue`? Give one in-process producer/consumer use and explain bounded-queue backpressure.
- **J9** What changes might be needed when moving a Java 7 application to Java 8? Separate required compatibility work from optional language/API features. Relate this to your own Java 8→17→21→25 migration experience without claiming a Java 7 migration.
- **J10** Give several ways to make Java code thread-safe, and choose an approach for a shared counter versus an immutable configuration object.
- **J11** What is `ThreadLocal` used for? How can values leak between requests on reused worker threads?

## Collections

- **C1** Compare `HashMap` and `Hashtable` in null handling, synchronization and current practical use.
- **C2** Why does `Hashtable` reject null keys and values? Explain the ambiguity of `get(key) == null`.
- **C3** What is a HashMap load factor? How does capacity relate to the resize threshold?
- **C4** For default load factor 0.75 and capacity 16, when is resize triggered? Does 0.75 mean 75% of all possible keys or an exact guarantee of 75% occupied buckets?

## SQL (PostgreSQL examples)

- **S1** Compare `UNION` and `UNION ALL` for duplicates, compatibility of result columns and work performed.
- **S2** Compare `LEFT JOIN` and `RIGHT JOIN`. Show how rewriting table order can express the same outer join.
- **S3** When would you use `LEFT JOIN`? What happens if you put a right-table filter in `WHERE` instead of `ON`?
- **S4** Find customers without orders. Write both a `NOT EXISTS` query and a `LEFT JOIN ... IS NULL` query. Why must the null check use a non-nullable right-side key?
- **S5** How do `IS NULL`, `COALESCE` and `CASE` differ? Why does `column = NULL` not match nulls?
- **S6** Map codes A→Apple and B→Banana using `CASE`; what should other codes return? When is a mapping table preferable?
- **S7** Distinguish `SELECT DISTINCT` in a result from deleting duplicate stored rows. For deletion, define duplicate criteria and which row to keep before writing SQL.

## Hibernate/JPA and Spring

- **H1** Show a JPA one-to-many / many-to-one relationship: which side owns the foreign key, and what do `mappedBy` and `@JoinColumn` mean?
- **H2** Name `@OneToOne`, `@OneToMany`, `@ManyToOne` and `@ManyToMany`. How do you choose fetch strategy and model the join table?
- **P1** Compare constructor and setter injection for required and optional dependencies.
- **P2** What happens when `@Autowired` is absent? Contrast a single constructor on a Spring bean with multiple constructors and a class instantiated by `new`.
- **P3** Write a Spring bean with one constructor that receives a dependency without `@Autowired`. What must be true for Spring to provide that dependency?

## Hands-on problem

- **D1** Implement longest substring without repeating characters in Java. Explain the moving window, examples `abba`, empty input and Unicode assumptions, and time/space complexity. Write your own code before opening the [existing solution](../Solving/src/main/java/com/test/LongestSubstringWithoutRepeatingCharacters.java).

## Short answer checks (open after answering)

- **B1–B5:** A build follows lifecycle phases and invokes bound plugin goals; `clean` deletes prior output, `install` runs the default lifecycle through install and publishes to the local Maven repository. CI/deployment varies by team. Line coverage measures executed lines; branch coverage measures decisions; neither proves assertions or edge cases are sound. Add tests for meaningful missing behavior rather than gaming a threshold.
- **T1–T2:** `verify(mock, times(2)).method(...)`. PowerMock was often used for hard-to-test static/final/constructor code in legacy tests; prefer injectable design and supported Mockito features for modern JUnit 5 projects. Do not assume PowerMock is required for static mocking.
- **J1–J3:** A final reference cannot be reassigned, but its referent may be mutable; final methods cannot be overridden and final classes cannot be subclassed. GC reclaims unreachable objects, including cycles. Inspect the precise OOME subtype, trends, GC logs, heap dump/retainers and non-heap/native limits as appropriate.
- **J4–J8:** Atomics perform individual operations such as CAS safely; several fields requiring one invariant need stronger coordination. Volatile provides visibility/ordering, not atomic increment. Synchronized also provides mutual exclusion. Keep critical sections short, partition state or use suitable concurrent structures and measure contention. BlockingQueue supports waiting producers/consumers; bounded capacity constrains in-process work.
- **J9–J11:** First check dependencies, build plugins and runtime compatibility; Java 8 adds lambdas, streams, default methods and `java.time` as optional adoption. Thread safety can use immutability, confinement, locks, atomics or concurrent collections. Remove ThreadLocal values in `finally` for pooled threads; consider context propagation explicitly for async work.
- **C1–C4:** HashMap permits one null key and null values and is unsynchronized; Hashtable synchronizes individual methods and rejects null. With null values forbidden, `get(key) == null` clearly signals absence. Resize threshold is approximately capacity × load factor; for capacity 16 and 0.75 it is 12 and resizing occurs when the next insertion exceeds threshold (subject to implementation details). Collisions can occur before resize.
- **S1–S7:** UNION deduplicates, UNION ALL retains duplicates. Outer joins preserve unmatched rows from the selected side; a `WHERE` predicate on right-side columns can discard null-extended rows. For missing relationships, `NOT EXISTS` avoids some join/null pitfalls. `IS NULL` tests null; COALESCE selects first non-null; CASE branches; `= NULL` yields unknown. CASE handles small code mappings; a lookup table scales better. DISTINCT changes a query result, not stored records; delete with a deterministic survivor and constraints to prevent recurrence.
- **H1–H2:** The owning side controls the FK mapping, commonly `@ManyToOne @JoinColumn`; `mappedBy` denotes inverse side. Fetch deliberately to avoid N+1 or unnecessary data. A many-to-many join table can become an explicit entity when it has its own fields.
- **P1–P3:** Constructor injection makes required dependencies explicit; setter injection can express optional/reconfigurable dependencies. Spring injects the sole constructor of a managed bean without `@Autowired`, provided it can resolve arguments. Multiple constructors may need an explicit choice; `new` bypasses container injection.
- **D1:** Track the last position of each character; on a repeat move left to `max(left, lastIndex + 1)`, then update maximum length. `abba` → 2. Complexity O(n) time and O(k) space for distinct symbols; Java `char` iterates UTF-16 code units, so specify whether Unicode code points are required.
