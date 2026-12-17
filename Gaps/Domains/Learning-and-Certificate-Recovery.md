# Learning plans and certificate recovery — interview field guide

[Take B12 first](../../Interview-Exams/Tracks/B12.md) · [Project account](../../Gapilytics-Interview-Story.md)

This is a sanitized study case based on my Gapalytics Learning work. Examples use invented inputs. It distinguishes observed implementation, changes under review and proposed improvements. It makes no production availability claim. For every step, cover the next line and ask **what has committed, what can repeat, and who is allowed to act?**

## 1. A story I can tell in 90 seconds

An employee has five below-target topics. A synchronous request might wait on several providers and a model. If the browser closes, I still want a usable plan. We save the request and work durably, reuse suitable recommendations, and schedule only missing work. Each gap can finish independently. The last result triggers one plan decision. The employee chooses resources. For an official plan, the manager reviews the exact choice. For private practice, that manager must never see the plan.

A certificate taught me the same lesson from another direction. A file arriving successfully tells me nothing about whether it is safe. I need separate records of permission, storage, scanning and attachment. Every transition has to survive retries. The question I ask in a design review is what happens if the process dies **between** two successful operations.

Use “I” for choices and fixes you actually owned. Use “we” for the team design. Describe the evidence you have, such as a local scan, separately from what you would measure in production.

## 2. Two journeys through one service

| Decision | Official | Private Self |
|---|---|---|
| Starting evidence | Released Formal result and official below-target gaps | Employee’s own released Self result |
| Authority | Employee selects, current reporting manager decides | Employee selects and activates |
| Reuse | Eligible shared provider data | Owner and context scoped private lookup |
| Visibility | Authorized employee and manager according to plan state | Owner only, including history and certificates |
| Outcome | Approved active plan or feedback for changes | Private active plan |

1. Sign in. The browser calls a same-origin web backend (BFF). It forwards the session on allowed routes. Learning checks the actor and requested evidence. A disabled button is never the authorization check.
2. Resolve the released result, catalog and target levels. Treat a gap as a skill/topic pair. Keep identifiers for joins and names for retrieval. A met target is not a gap. Missing evidence is different from evidence of low proficiency.
3. Send the attempt reference, request key, gap identifiers and per-gap preferences. A 30-minute cap applies to **each** resource. Two 20-minute lectures can both qualify. When multiple categories are chosen, any selected category can match.
4. Store a snapshot of the request and organizer mode. Return acceptance with a plan ID. Acceptance means the request was recorded. It does not promise three recommendations or a successful model call.
5. After generation, notify the employee and let them reopen the saved plan. A missed notification warrants checking the saved state, notification event, delivery and recipient settings separately.
6. Select candidates. One course covering two gaps appears once in the selected path. Compute coverage from the union of selected gap associations. If an official gap remains uncovered, require an explanation and highlight it for review. A returned proposal can be edited and resubmitted. Reject stale approval and recheck the reporting relationship.
7. An active plan records progress independently of measured proficiency. Completing a course is an activity signal. A later reassessment is a separate decision.

**Why reuse the engine?** A second search stack would duplicate provider policy, retries and fixes. Sharing the engine does not imply sharing personal data. Self cache identity includes subject, origin, attempt, result revision, role, catalog, skill, topic, starting and target levels, time and type filters. Recheck access when opening a deep link. A cache key alone grants nothing.

## 3. Work through a five-gap request

| Gap | Valid cached options | Next action |
|---|---:|---|
| Collections | 3 | Complete from cache |
| Exceptions | 3 | Complete from cache |
| Streams | 2 | Carry eligible candidates into ranking with fresh results |
| Concurrency | 0 | Generate |
| Testing | 0 | Generate |

The request uses a bulk lookup so ten gaps do not require ten separate database round trips. Match inputs to eligible sets, preserve rank, check freshness and filter by criteria. A partial hit is insufficient for the three-option shortcut. Generation can still finish with one or two valid options. Never pad a list with duplicates. With five full hits the terminal decision must run during creation because no worker will arrive later.

```text
Employee → Web BFF → Learning Service → authorized assessment snapshot
                             ↓
                  bulk lookup → plan + gap states + dispatch intents
                             ↓ commit → accepted response
                  dispatcher → Redis / BullMQ → gap workers
                             ↓
                  task graph → recommendation graph → MCP and AI Gateway
                             ↓
                  lock plan → save gap → inspect all terminal states
                       ├─ unfinished → return
                       ├─ organizer off → save outcome and notification intent
                       └─ organizer on and eligible → queue organization
                                  ↓ validate → save outcome and notification intent
                  delivery → employee opens plan → selects → confirms
                       ├─ Formal → manager decision on confirmed revision
                       └─ Self → employee activation
```

### Which component knows the work is finished?

PostgreSQL holds plan state. A worker locks the parent record, verifies gap generation, writes its outcome and checks whether every gap is matched, no matches or unavailable. Pending and running both count as unfinished. The lock makes simultaneous finishers observe one another in sequence. Duplicate delivery must be harmless. A process-local counter can double-count a retry and disappears on restart. Merely counting successful jobs also misses cached and unsuccessful outcomes.

A transaction groups database writes so either they commit together or they roll back. An **outbox** saves a delivery instruction with the business change. A dispatcher sends it later. If Redis is down after commit, the instruction can be retried. If publishing succeeds but recording success fails, it can be sent twice. Stable job identity helps, but a database guard is still necessary after queue retention expires. Notification delivery has the same ambiguity. Do not promise exactly-once email.

### Promise, queue, graph or ordinary function?

- A Promise represents an eventual value. Awaiting network I/O frees the JavaScript event loop to do other work. It still consumes memory, connections and deadlines. CPU-heavy parsing can block the event loop.
- BullMQ supplies distributed scheduling, retries and backpressure. A consumer starts a graph. The graph is not a Redis listener. The reviewed configuration allows two gap jobs and one organizer per worker process, with three job attempts and exponential backoff starting at two seconds. These are implementation choices, not universal defaults.
- LangGraph represents resumable steps. The outer graph runs **per task**, including organization. It records load → generate → complete. A step ledger helps operators see failures. A checkpoint supplies execution state for resumption. Neither is the authoritative approval record.
- The inner graph prepares a search, dispatches provider workers, then ranks. The service wires the same durable search wrapper into direct search and plan generation. The wrapper identifies an execution by owner and request key, compares a fingerprint of the criteria and uses a PostgreSQL advisory lock to prevent simultaneous execution. A separate connection pool keeps long searches from occupying all request connections. The outer job and inner search have distinct checkpoints.
- An ordinary function is enough for deterministic URL normalization or coverage calculation. A single short request with no restart requirement may only need bounded Promises. A queue adds operational cost. Use it where survival and throttling matter.

**Capacity drill.** Two gap jobs × five simultaneous providers × three replicas gives up to 30 concurrent provider workers under those assumptions. This is neither requests per second nor a guarantee that 30 tools run. Include other search traffic, per-provider quotas, connection pools and retries. Measure queue age and saturation before adding replicas.

## 4. Inside recommendation search

1. Validate the request and check reusable saved results. Where identical in-flight work is shared, include identity and context. The plan worker can invoke generation in process after bulk lookup, avoiding a second HTTP request to its own service.
2. Distinguish catalog choices from runtime eligibility. A provider can advertise a category while disabled. Article-only search restricts eligible providers to active article-capable ones. A course can represent a playlist, a lecture a single video. Filter returned resources again because provider declarations cannot guarantee each result.
3. Resolve scope. Explicit preferences constrain retrieval. An unconstrained request may use a scope classifier. A changed search for one gap uses normal cache policy and can return the same result. An older worker must not overwrite a newer generation.
4. For ordinary MCP providers, discover tool names, descriptions and argument schemas. Keep eligible read tools. The planner proposes calls. Application code checks the name and arguments before execution. A rejected call can receive bounded repair. Validate the correction again. A retry of an unavailable provider and a correction of invalid arguments solve different problems.
5. Extract cards from successful tool output. Accept only grounded URLs. Treat provider text as untrusted data, even if it contains instructions. Internal documents use a dedicated knowledge search path with section references, retrieval and revision checks. A formerly valid article may have been replaced.
6. Combine provider results, normalize and deduplicate, enforce duration and category rules, rank by validated candidate indexes and map back to trusted records. A ranker must not invent a URL. Keep provider diversity where possible. Recheck internal references before persistence.
7. Search ranking answers “which resources fit this gap?” Optional organization answers “how might these resources fit together?” Separate model aliases allow independent tuning. Validate structured output against known IDs and associations. A recommendation never constitutes employee consent. Disabling organization still permits AI during retrieval and ranking.

**Crash drill.** Before fan-out, resume from prepared state if durable. During fan-out, completed worker writes can be available before the combined checkpoint. After the parallel step, the ranker can reuse results. After ranking, persistence can still fail. Planning, tool execution and extraction inside one node are not automatically three restart points. A crash after a paid call but before saving its output may incur another charge. Consider provider idempotency or durable result caching when the cost justifies it.

**Evaluation drill.** Use fixed cases and blinded relevance judgments. Compare valid links, useful choices per gap, coverage, diversity, time-limit violations, latency and cost. To isolate organizer quality, hold the candidate set fixed. A small sample with more links does not establish better teaching quality.

## 5. The certificate path, one boundary at a time

Think of three separate facts. The object store has bytes. The scanner has a verdict. The database links one accepted certificate to a resource. Being true at one boundary says little about the other two.

1. The employee saves Completed at 100%. The UI offers a certificate action. The server rechecks progress when attaching. Starting an upload is scoped to a plan, so hiding a picker cannot enforce one attachment per item.
2. The browser sends file metadata and a request key. The service checks ownership and returns a file identity and short-lived signed grant. A grant is permission for one operation on a particular file and revision. It is neither the file nor a permanent download URL.
3. The browser sends content through the web backend. Validate the grant, owner, state and file constraints. Atomically claim the open record as uploading **before** object storage. Do not hold a database transaction open throughout network I/O.
4. Store bytes privately under a server-controlled key. After storage succeeds, mark the file quarantined. Quarantine means the bytes are isolated and cannot be served. It says nothing about whether they are infected.
5. Claim the scan and increment the attempt number. Read the stored bytes and call the malware scanner. A clean result allows acceptance. An infected result causes rejection and cleanup. An unavailable scanner leaves the file quarantined. A timeout never implies safe.
6. Attach a clean file in a separate transaction. Lock the plan item, verify ownership and origin, check completion and evidence revision, and enforce the single-attachment rule. Record evidence, history and the attachment. If attachment fails, retry the attachment of the accepted file instead of uploading bytes again.
7. A download requires fresh authorization. Recheck the session, current relationship, attachment visibility, grant expiry and revision when serving bytes. For private plans, a manager has no access.
8. On confirmed removal, mark the record deleted logically first. This tombstone blocks new reads even if storage deletion fails. Retry physical cleanup independently. Keep progress and audit history. Only then offer a replacement on the resource.

The one-certificate rule, compact progress UI and removal of replacement creation were under review at the time of this case. One attached file per item does not imply one stored upload per plan.

### The race I want to remember

Two tabs owned by the same employee can submit one grant. A client timeout can also trigger a retry while the original request is alive. If both check “open” before writing, both checks pass. Request A can store and scan file A, then B can overwrite its key. The verdict no longer describes the bytes served.

**Fix** — one conditional database update from open to uploading for the expected revision. Only the winner may write. File name and byte count are weak identifiers. A mutex in one JavaScript process cannot coordinate replicas. A second race involves two *different* accepted files for one item. Solve that at attachment under the item lock. A database uniqueness constraint on live attachments is an additional option after checking historical data.

### Failure rehearsal

| Kill the process or dependency here | What survives and what to do |
|---|---|
| Response lost after opening | Retry the same intent with its original key. Check expiry before sending content. |
| After claiming upload, before storage | Startup recovery marks interrupted uploads failed and schedules cleanup. Start a fresh upload. There may be no object to delete. |
| After storage, before quarantine commit | Bytes can exist without a usable record. The interrupted upload follows the failure and cleanup path. Never infer a clean verdict from object existence. |
| After quarantine, before scanning | Safe to claim for scanning later. Keep download blocked. |
| During scanning | The reviewed timeout is 30 seconds. A scan becomes stale after 60 seconds. Cleanup runs about once a minute and returns stale scans to quarantine. This is not a guaranteed 60-second recovery deadline. |
| Scanner offline | Periodic retry runs hourly in batches of up to 50 eligible records. Manual recheck can run sooner. The observed limit is three attempts. Exhaustion can leave an unavailable file quarantined. Alert and define an operator path instead of claiming automatic rejection. |
| Earlier scanner responds late | Commit only if state and attempt still match. This fencing check prevents an old verdict from overriding a new attempt or deletion. |
| Accepted but attachment response lost | Reload item evidence. Replay the same command if necessary. A new upload could create an orphan. |
| Delete committed but object store down | Refuse downloads. Retry deletion. Monitor oldest pending cleanup and failure counts. |
| New replica starts during an upload | The reviewed startup sweep targets all uploading rows. It can mistake a live peer for a dead worker. This is a design risk, not a tested production incident. |

### What I would change before scaling

Give each claim an owner, expiry and monotonically increasing attempt. Renew long-running claims. Reclaim only expired work using database time and conditional updates. Use immutable per-attempt object keys so a delayed writer cannot overwrite the winner. Bind the verdict to the object version or digest. Reconcile old unreferenced objects after a grace period. Stop accepting new jobs before shutdown and drain with a deadline. Recovery still has to work after a hard kill.

For a low-volume single-instance demo, startup recovery plus a periodic sweeper is understandable. For rapid recovery, enqueue scanning after durable quarantine and retain a reconciliation job for missed messages. For large files, compare a direct private upload with a bounded proxy. Direct upload needs tightly scoped permissions, size enforcement, object verification and an explicit completion signal. A proxy centralizes checks but adds bandwidth and memory pressure.

## 6. Debugging stories to rehearse

| Symptom | First discriminating check | Lesson |
|---|---|---|
| Add resource returns route unavailable | Does the same method and path reach Learning? The web allowlist missed resource creation and ordering. | Test through the browser boundary. Keep the allowlist narrow. |
| Refined search rejected | Compare the payload with the strict command schema. A whole gap object carries display and state fields. | Build a command from allowed inputs. Distinguish validation failure from zero matches. |
| Changing criteria returns the same lecture | Check whether the same ranked item still qualifies. | Refresh is not a guarantee of novelty. |
| Local certificate storage unavailable | Verify runtime configuration, dedicated bucket, scanner health, then a safe upload and attachment. | A healthy HTTP process can have an optional feature disabled. |
| Manager access changes while the page is open | Recheck server access on each read and clear prior details after denial. | A previously rendered page is not continuing authorization. |
| Two preferences for one gap | Shared defaults and per-topic overrides duplicate controls when there is one topic. | Test one and many topics separately. |
| CI fails after a UI change | Tests targeted a select after plans became cards. A database fixture omitted percentage and expected the retired revision route. | Correct stale expectations while retaining behavior checks. Coverage can be incomplete because tests failed. |
| Generation stalls | Compare committed task, dispatch status, queue state, graph stage, provider outcome and notification record. | A missing email alone cannot locate the failure. |

## 7. Practice plan

- **Today** — Draw both graphs and the certificate state machine without notes. Mark every external call and commit.
- **Tomorrow** — Inject a duplicate job, an interrupted upload and a late scanner result into the drawing. Explain the safety property that survives each.
- **Day 3** — Translate to Spring Boot. Use a short transactional service method for each claim, a worker outside the transaction for I/O and a conditional transactional completion. Explain why an asynchronous method alone loses work on restart.
- **Day 7** — Defend two deployment options with queue age, scan latency, retry exhaustion, orphan count, cost per useful recommendation and access denial metrics.
- **Day 14** — Repeat missed questions with new numbers. Propose separate designs for a future coach, provider progress conflicts and reassessment. Treat these as future exercises, not delivered work.

[Queue practice](Redis-Queue-and-Scheduler.md) · [Race conditions](Concurrency-and-Race-Conditions.md) · [Deployment strategies](Deployment-Strategies.md) · [B12 exam](../../Interview-Exams/Tracks/B12.md)
