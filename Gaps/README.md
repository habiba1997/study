# Interview gaps and recall

This folder records gaps observed in interview answers or explicitly reported by Habiba.

- [Terminology](Terminology/): Small recall gaps. Ask a one-sentence or one-word question in the middle of a different topic, without giving the answer first.
- [Domains](Domains/): Larger subjects that need explanation, scenarios, and later retesting. Interleave these with new interview topics; do not stay in one domain for too long.

In live interviews (updated 2026-10-15): send batches of 2–3 discussion questions, or 8–10 short/MCQ questions, across different topics. Evaluate briefly, explain gaps immediately, update the relevant notes, then rotate. Explain an unclear scenario before scoring it. Problem-solving practice is handled in another chat. Assess confidence separately and avoid assuming every conversational hedge signals low confidence. Revisit small terms often and larger domains periodically. Mark a gap as improved when answered correctly on a later recall; do not silently delete its history. LangChain/LangGraph are future study topics, not yet assessed.

## 2026-10-21 interview follow-up

- [Java comparators and complexity](Terminology/Java-Comparators-and-Complexity.md): syntax, ordering signs, method references, sorting versus minimum selection.
- [Worker assignment and scheduling](Domains/Worker-Assignment-and-Scheduling.md): recalled requirements, explicit reconstruction, cost versus day-count objectives, and Java 8 practice code.
- Main worked notes: [notes.md](../notes.md).
- The 2026-10-21 pause is historical; check the current schedule before referring to reminders. No new score is inferred from reading an explanation.

## 2026-10-25 follow-up

- [Hands-on gaps](Hands-On/): one manual lab at a time. [PostgreSQL EXPLAIN/index](Hands-On/PostgreSQL-Explain-Index-Lab.md) and [JVM heap diagnostics](Hands-On/JVM-Heap-Diagnostics-Lab.md).
- [Database indexes and query plans](Domains/Database-Indexes-and-Query-Plans.md): index fundamentals, composite key, planner evidence.
- [Java records and JPA projections](Domains/Java-Records-and-JPA-Projections.md): shallow immutability and count-only query shape.
- [Interview precision and retry terminology](Terminology/Interview-Precision-and-Retry.md): nbf, idempotency key, concise technical phrasing.
- Revisit object-oriented design patterns (including Strategy) and microservice patterns (Saga, outbox) through short scenario questions. Do not mark them mastered from an explanation.
- Historical checkpoint superseded by the 27 October review below. Questions 11–19 have since been discussed; explanations are not proof of independent recall.

## 2026-10-27 follow-up

- [Questions 15–24 review](Domains/Interview-Review-2026-10-27.md): answers, corrections, confidence and retests; sentinel ambiguity, sets, comparators, Strategy, negative maximum, lost updates/isolation, direct uploads, pagination and per-project numbering.
- [Migration ownership story](Domains/Migration-Ownership-Story.md): concise draft with evidence limits and technical corrections to the supplied wiki.
- [Backend terminology recall](Terminology/Backend-Recall-2026-10-27.md): small MCQ recall targets.
- Current scheduled format: four Cairo prompts daily; 08:00/16:00 MCQ recall, 12:00/20:00 discussion; morning email exam retained with more MCQs. Include new topics alongside retests. MCQ was the user's correction, not MCP.
- Correct prior assessment: Habiba's HashSet first-repeat algorithm is valid under the stated contract; ambiguity concerns using -1 both as data and absence. Her earlier JPA answer intended a native aggregate projection, not fetching all tasks.

## 2026-10-29 grouped review

- [Concurrency, streams, uploads, pagination and messaging review](Domains/Interview-Review-2026-10-29.md): Q25–32 evidence and concrete worked examples; no mastery percentages from teaching.
- [Vocabulary and recall updates](Terminology/Backend-Recall-2026-10-27.md): include precise English incident phrases and Kafka/RabbitMQ terms; revisit every 2–3 days within existing sessions.
- Vary across all 52 topics, especially Java versions, Spring Boot/beans/lifecycle, OOP, and the technical interview scope. Prefer Kafka in upcoming messaging examples while teaching RabbitMQ distinctions.

## 2026-11-06 hands-on sorting gap

- [Comparable, Comparator and streams lab](Hands-On/Java-Sorting-Comparable-Comparator-Streams.md): important, open hands-on gap. Comparable is understood from the explanation but needs independent implementation; external comparators, comparing/comparingInt, reversed, sort and sorted need repeated coding practice. Complete one task at a time, both without and with streams; do not mark mastered from reading.

## 2026-11-13 Valeo exam follow-up

- [Valeo exam practice gaps](Domains/Valeo-Exam-Follow-Up-2026-11-13.md): unassessed topic targets plus observed FizzBuzz and SQL errors; retest before scoring.
- [Complete exam question bank and answer key](../Interview-Exams/Valeo-Babelio-2026-11-13.md): 26 distinct prompts with short explanations. Repeated screenshots are combined.

## 2026-11-29 system design and AI revision

- [Terminology recall bank](Terminology/System-Design-and-AI-Recall.md): 64 terms covering the two screenshots, provisional production engineering reading leads and supporting vocabulary; use existing recall history for known gaps.
- [Detailed domain notes](Domains/System-Design-and-AI-Concepts.md): mechanisms, trade-offs, interview scenarios and source limitations.
- [Hands-on system design labs](Hands-On/System-Design-Labs.md): circuit breakers and WebSockets are priority practice; additional topics are unassessed until demonstrated.
- [Original 52-topic index](../interview-topic-index.md) retained. Four LinkedIn posts still need readable sources. No new schedule or mastery scores are established.

## 2026-11-30 Redis queue and scheduler gap

- [Redis as a queue and scheduler](Domains/Redis-Queue-and-Scheduler.md): requested in-depth learning topic covering Redis data structures, queue/scheduler architecture, Lists versus Streams versus Pub/Sub, sorted-set delayed jobs, consumer groups, ACK/reclaim, retries/DLQ, idempotency, persistence, failover, Spring Boot integration and hands-on progression.
- [Redis queue terminology](Terminology/System-Design-and-AI-Recall.md#redis-queue-and-scheduler-terminology): short recall definitions. This is an explicitly requested learning gap; practical understanding remains to be assessed.

## 2026-11-30 topics from supplied interview and system-design posts

- [Concurrency and race conditions](Domains/Concurrency-and-Race-Conditions.md): database anomalies, business-logic races, JVM visibility/atomicity, distributed races, deadlocks/livelocks/starvation, and choosing the correct control. Added screening questions to Exams 1 and 2.
- [Caching patterns A–Z](Domains/Caching-Patterns-A-to-Z.md): explicit large learning gap covering the seven supplied patterns, cache hierarchy, invalidation, stampedes, TTL/eviction, consistency and hands-on labs. Added assessment questions to Exam 3.
- [Microservices and system-design patterns](Domains/Microservices-and-System-Design-Patterns.md): explicit large learning gap covering service boundaries, integration, resilience, data/consistency, operations and the ten supplied company case-study topics. The ten are case studies, not ten formal design patterns. Added assessment questions to Exams 2 and 3.
- The three existing diagnostic exams now contain 144 core questions total. Added questions are available and unanswered; no scores or mastery statuses have been changed.

## 2026-11-30 cookie and token distinction

- [Cookie, token, JWT and opaque session token](Terminology/JWT-Parts.md#2026-11-30-cookie-token-jwt-and-opaque-session-token): small requested gap; distinguish cookie transport from token format, and signature validation from a server-side session lookup. Extends the existing JWT note to avoid duplicate tracking.

## 2026-12-01 LangGraph and MCP terminology

- [AI workflow terms](Terminology/System-Design-and-AI-Recall.md#langgraph-recommendation-workflow-terms--2026-12-01): fan-out, fan-in, reducer, MCP SDK and planning strategy. The [interview account](../Gapilytics-Interview-Story.md) records the recommendation flow and evidence limits.

## 2026-12-08 supplied senior Java interview questions

- [35-question practice bank](../Interview-Exams/Accenture-Senior-Java-2026-12-08.md): Maven/build, testing, core Java, collections, SQL, JPA, Spring and a hands-on substring problem. Several concepts already have broad coverage; this bank adds exact recall and practical prompts. These questions have not been answered or scored. Mix categories in future exams; keep the coding prompt hands-on.

## 2026-12-07 follow-up

- [Frontier models](Terminology/Frontier-Models.md): meaning of the term and what evidence a resume benchmarking claim requires.

## Learning and certificate recovery practice

[Worked journeys and failure scenarios](Domains/Learning-and-Certificate-Recovery.md) · [36 interview questions](../Interview-Exams/Tracks/B12.md)

## 2026-12-17 · Backend diagnostic

[Adapted B01 Part 1 evidence, ranked gaps and retests](B01-2026-12-17.md) · 15 scorable attempts, four explicit unknowns and one pending clarification. The first independent implementation review is still open.

Prioritize concurrent collections and DeepEval (both self-reported), string identity and buffer locking, database plans and atomicity. Keep confidence separate from successful recall. Continue the existing labs and use the original B01-21 through B01-23 acceptance criteria. For new drills ask one decision at a time in plain English. Ask for a prediction before offering options.

## Dynamic backend learning · 17 December 2026

[Current priority queue](Knowledge-Gaps.md) · [Learning progress](Learning-Progress.md) · [Exam history](Exam-History.md) · [Data format and workflow](Tracker-Guide.md)

This queue replaces the earlier fixed lesson plan. Java comes first. DeepEval is last. Coding remains separate.
