# Frontend interview dictionary

Use alongside the [existing cheat sheet](../../frontend-cheatsheet.md). Hide the answer and term, read the example and name the concept. Then answer the question in one sentence. Mark **named**, **explained** and **applied** separately with dates. A missing Java parallel means no close analogy is needed. The misconception column contains deliberately incorrect statements.


## Browser and JavaScript

| Term | Definition and problem solved | Example | Java or Spring analogy | Misconception | Interview question | Short answer | Related | Revision |
|---|---|---|---|---|---|---|---|---|
| DOM | Browser object tree for reading and changing a document | Focus an invalid field | — | Identical to original HTML | What can change the tree? | Scripts can add nodes after parsing. | hydration | Not assessed |
| Semantic HTML | Elements that convey meaning to browsers and assistive tools | Use button for booking | — | A clickable div is equivalent | Why use a button? | It already supports keyboard activation. | accessibility | Not assessed |
| Specificity | Selector weight that resolves competing styles at the same cascade priority | Compare .error to input | — | Always beats source order and layers | When does order decide? | Later declarations win an otherwise tied cascade. | cascade | Not assessed |
| Flexbox | Layout along a main axis for distributing space | Align form controls | — | Always horizontal | What sets direction? | flex-direction selects the main axis. | Grid | Not assessed |
| Grid | Layout with row and column tracks for aligned cells | Weekly slot calendar | — | Only for tables | Why Grid here? | Slots share tracks across rows and columns. | Flexbox | Not assessed |
| Reflow | Layout calculation to position and size elements | Resize a patient panel | — | Every paint changes layout | What can force layout? | Reading geometry after changing styles can force a synchronous layout. | paint | Not assessed |
| CORS | Browser protocol controlling cross-origin response sharing | Allow the UI origin at Spring | Spring CorsConfiguration | Protects API from direct calls | Who enforces CORS? | The browser checks server response headers. | preflight | Not assessed |
| CSRF | Unwanted request made with credentials a browser attaches automatically | Cross-site form posts a booking | Spring Security CSRF filter | CORS alone prevents it | How to reduce risk? | Validate CSRF tokens and choose suitable SameSite settings. | cookies | Not assessed |
| XSS | Untrusted input executing as page code | Patient name inserted as raw HTML | — | Only affects stored text | What protects a plain label? | Render as text and avoid unsafe HTML sinks. | escaping | Not assessed |
| HttpOnly | Cookie flag limiting script access to session credentials | Session cookie | Session cookie | Stops all malicious requests | Can fetch still send it? | Yes, subject to cookie and credentials rules. | SameSite | Not assessed |
| JWT | Compact claims format often signed to detect tampering | Access token with audience | JwtDecoder | Signing hides claims | What does signature verification establish? | Integrity and signer authenticity given trusted keys. Validate claims separately. | session | Not assessed |
| Lexical scope | Name lookup based on source nesting to isolate bindings | A callback sees outer query | Block scope | Caller supplies scope | Where does lookup start? | At the current lexical environment, then outward. | closure | Not assessed |
| Closure | Function retaining access to its lexical environment for later work | Debouncer retains timer | Lambda capture differs for mutable locals | Captures a deep copy | What survives return? | Referenced bindings can remain reachable. | scope | Not assessed |
| Hoisting | Observable effects of creating bindings before statement evaluation | Call a declared function early | — | Engine moves source lines | Why can var read undefined? | Its binding was initialized before assignment. | TDZ | Not assessed |
| TDZ | Interval when a lexical binding exists but is uninitialized | Read let before declaration | — | Falls back to outer name | What happens on access? | A ReferenceError is thrown. | shadowing | Not assessed |
| Prototype | Delegation link for sharing inherited properties | Array inherits map | — | Methods must be copied | Where is a missing property sought? | Lookup follows the prototype chain. | class | Not assessed |
| Shallow copy | New outer container sharing nested references for cheap updates | Spread a patient object | Collection copy | Nested edits are isolated | How to update address safely? | Copy each changed level. | immutability | Not assessed |
| Event loop | Scheduling model coordinating tasks, microtasks and rendering | Click starts a fetch | — | Await blocks the browser | What does await suspend? | The current async function until its continuation runs. | Promise | Not assessed |
| Microtask | Job run at a checkpoint before the next task | Resolved promise callback | — | Equivalent to a timer | Why can timers starve? | Microtasks can keep queuing more before the next task. | event loop | Not assessed |
| Promise | Eventual fulfillment or rejection for one outcome | A fetch response | CompletableFuture, different scheduling | Automatically rejects on HTTP 404 | How to handle 404? | Inspect response status or ok. | Observable | Not assessed |
| Debounce | Delay work until input quiets down to reduce repeated calls | Wait after typing | — | Also cancels running HTTP | How to stop older requests? | Use cancellation or ignore obsolete results. | throttle | Not assessed |
| Throttle | Limit execution rate during ongoing activity | Sample scroll updates | — | Waits until activity stops | When prefer throttle? | When ongoing feedback matters. | debounce | Not assessed |

## TypeScript and tooling

| Term | Definition and problem solved | Example | Java or Spring analogy | Misconception | Interview question | Short answer | Related | Revision |
|---|---|---|---|---|---|---|---|---|
| Type erasure | Removal of type-only constructs so JavaScript runs independently | Interface disappears from output | Java generics erase differently | A type assertion validates JSON | Where validate data? | Check unknown input at runtime. | narrowing | Not assessed |
| Structural typing | Compatibility by required members to reuse shapes | Object with patient id fits an ID contract | Java usually uses nominal typing | Requires implements | What determines compatibility? | Required member shapes, with extra rules for some constructs. | interface | Not assessed |
| Narrowing | Flow-sensitive refinement to use a value safely | Check typeof before formatting | — | A cast proves a type | Why prefer unknown to any? | It requires checks before use. | type guard | Not assessed |
| Discriminated union | Variants with distinct literal tags to represent valid states | Loading or ready with patients | Sealed hierarchy | All fields must be optional | How check exhaustiveness? | Require the remaining variant to fit never. | narrowing | Not assessed |
| Generic | Type parameter preserving relationships across reusable operations | Page of Patient | `Page<T>` | Runtime schema | What does Page preserve? | The compile-time item type. | type erasure | Not assessed |
| Lockfile | Recorded dependency resolutions for reproducible installs | Compare declared range with npm lock | — | Proves deployment | What does npm ci check? | The lock must agree with the manifest. | semver | Not assessed |
| Bundling | Combining modules into distributable assets | Vite production build | — | Always one file | Why split bundles? | Delay code irrelevant to initial use. | code splitting | Not assessed |
| Tree shaking | Removal of provably unused code to reduce output | Drop unused exports | — | Deletes every unused dependency | What complicates removal? | Observable module side effects. | bundling | Not assessed |
| Source map | Mapping from generated code to original locations for debugging | Trace a minified exception | — | Required to run code | Where is it useful? | Developer tools or controlled error monitoring. | bundling | Not assessed |

## Angular, streams and mobile

| Term | Definition and problem solved | Example | Java or Spring analogy | Misconception | Interview question | Short answer | Related | Revision |
|---|---|---|---|---|---|---|---|---|
| NgModule | Metadata grouping declarations, imports and providers in module-based Angular | Doctor home module | — | Same as JS module | What replaces declaration grouping? | Standalone components can import template dependencies directly. | standalone | Not assessed |
| Standalone component | Component managing template imports without an NgModule declaration | Patient list imports a pipe | — | Cannot use module code | Can it import NgModules? | Yes, to use exported declarations. | NgModule | Not assessed |
| Dependency injection | Resolve collaborators through configured providers to separate construction from use | Inject patient service | Spring DI | Every instance is global | What controls sharing? | Provider location and injector lifetime. | provider | Not assessed |
| Directive | Template behavior attached to elements to reuse interactions | Highlight invalid controls | — | Always has a view | What distinguishes a component? | It has its own template. | component | Not assessed |
| Pipe | Angular template value transformation for display | Format slot date | — | Mutates source data | When does a pure pipe rerun? | When primitive inputs or object references change. | binding | Not assessed |
| Reactive forms | Explicit form control model for validation and state | Booking FormGroup | — | Replaces server checks | What does touched mean? | The control has received a blur or was marked touched. | FormControl | Not assessed |
| Interceptor | HTTP pipeline hook for common request and response behavior | Attach correlation ID | ClientHttpRequestInterceptor | Covers every fetch call | What traffic passes through it? | Requests through its configured HttpClient chain. | HttpClient | Not assessed |
| Route guard | Navigation decision for client routing | Redirect anonymous visitors | Spring Security enforces server access | Secures backend data | Where enforce permissions? | At the backend on each protected operation. | routing | Not assessed |
| OnPush | Change detection strategy allowing Angular to skip unaffected subtrees | Replace patient input | — | Only inputs trigger checks | What else can trigger a check? | Events, tracked signal updates and explicit marking. | change detection | Not assessed |
| Signal | Reactive value tracking consumers to notify them of change | Selected patient ID | — | Represents every past event | What does reading return? | The current value. | computed | Not assessed |
| Computed signal | Cached derived value that follows reactive dependencies | Count filtered patients | — | Use effects for derived data | When recomputed? | After invalidation when next read. | signal | Not assessed |
| Zoneless | Angular scheduling based on change notifications without Zone.js patching | Update a template signal | — | Disables change detection | How does Angular know? | Signals and other supported notifications schedule checks. | OnPush | Not assessed |
| Observable | Subscribable source that can deliver multiple values over time | Route parameter changes | Reactor Flux, different demand model | Always asynchronous | Can values arrive synchronously? | Yes, for example from of with default scheduling. | observer | Not assessed |
| Subscription | Handle to an active observation for teardown | Stop a timer on destroy | Reactor Disposable | Always cancels server work | What does unsubscribe do? | It disposes this observation and runs associated teardown. | Observable | Not assessed |
| Cold observable | Source starting separate execution per subscription | Two HTTP subscriptions | — | Results are automatically shared | Why duplicate GETs? | Each subscription starts its own request. | hot observable | Not assessed |
| Hot observable | Source producing independently of individual observers | Shared UI events | — | Always replays history | Can late observers miss events? | Yes, unless buffered or replayed. | Subject | Not assessed |
| Subject | Multicast observer and observable for explicit event publication | Announce selection | — | Replays the latest by default | Who receives next? | Current subscribers. | BehaviorSubject | Not assessed |
| BehaviorSubject | Subject holding a seeded current value for new subscribers | Selected post service | — | Stores full history | What arrives on active subscription? | The latest value immediately. | ReplaySubject | Not assessed |
| switchMap | Replace the active inner subscription when newer input arrives | Patient search | — | Safe rollback for writes | Why search? | Only the latest response should update results. | mergeMap | Not assessed |
| mergeMap | Subscribe to inner work concurrently for independent operations | Fetch independent profiles | — | Preserves result order | What determines delivery order? | Inner emission timing. | concatMap | Not assessed |
| concatMap | Queue work until each inner stream completes | Save ordered edits | — | Runs in parallel | What if one never completes? | Later items remain queued. | mergeMap | Not assessed |
| exhaustMap | Ignore triggers during active work to suppress repeats | Ignore duplicate submit | — | Queues ignored clicks | Does it guarantee uniqueness? | No, enforce uniqueness server-side. | concatMap | Not assessed |
| forkJoin | Emit last values once all inputs emit and complete for one aggregate | Combine finite HTTP reads | — | Works for never-ending streams | What if one errors uncaught? | The join errors. | combineLatest | Not assessed |
| combineLatest | Recompute from latest values as sources emit | Filter and page streams | — | Immediately emits without values | When is first output? | After all inputs have emitted. | forkJoin | Not assessed |
| AsyncPipe | Template subscription that marks for checking and cleans up | Display patients stream | — | Caches all requests | When does it unsubscribe? | On view destruction or source replacement. | subscription | Not assessed |
| NgRx effect | Action-driven side effect outside pure reducers | BadgeWell search request | — | An Angular signal effect | What typically follows HTTP? | A success or failure action. | Redux | Not assessed |
| WebView | Embedded browser surface for hybrid UI | Ionic doctor app | — | Every native UI uses one | How reach device capabilities? | Through supported browser APIs or native plugins. | Capacitor | Not assessed |
| Ionic page entry | Navigation lifecycle allowing cached pages to refresh | Refresh patient list on return | — | ngOnInit runs on every visit | When is ionViewWillEnter called? | Before transition into the routed page. | lifecycle | Not assessed |

## React, Next.js and tests

| Term | Definition and problem solved | Example | Java or Spring analogy | Misconception | Interview question | Short answer | Related | Revision |
|---|---|---|---|---|---|---|---|---|
| JSX | Syntax for describing UI trees in JavaScript | Render PatientRow | — | HTML string | What does it compile to? | JavaScript calls creating element descriptions. | props | Not assessed |
| Reconciliation | React determines how a new tree relates to prior UI | Reorder patients by ID | — | Always faster than DOM calls | Why stable keys? | They help match sibling identity and preserve appropriate state. | key | Not assessed |
| Hook | React API accessing state or other features in functions | useState for search | — | Every helper is a hook | Why stable call order for useState? | React associates hook state with call position. | custom hook | Not assessed |
| Effect | Synchronization with an external system after commit | Subscribe to chat | — | Required for calculated fields | When run cleanup? | Before rerunning for changed dependencies and on unmount. | closure | Not assessed |
| Stale closure | Callback reading an older render snapshot | Interval increments old count | — | Setter mutates current snapshot | How increment from latest value? | Use a functional state update. | batching | Not assessed |
| Context | Provider-scoped data access across descendants | Toast provider | — | Automatically caches requests | Which provider wins? | Closest matching ancestor. | prop drilling | Not assessed |
| Redux reducer | Pure transition from state and action to next state | Update student list | — | Should issue HTTP | Where put async work? | Middleware or a dedicated data layer. | thunk | Not assessed |
| Thunk | Function dispatched via middleware to defer work | Fetch then dispatch results | — | Plain action object | What can a Redux thunk use? | Dispatch and getState, plus configured dependencies. | middleware | Not assessed |
| Selector | Read or derive state behind a reusable interface | Count open slots | — | Always memoized | Why memoize? | Reuse results for unchanged inputs when useful. | reducer | Not assessed |
| Server state | Remote authoritative data locally cached for responsiveness | Available slots | — | Always fresh after retrieval | What after booking? | Invalidate or update affected queries. | optimistic update | Not assessed |
| Optimistic update | Display expected success before confirmation for faster feedback | Show pending booking | — | Guarantees reservation | What if conflict? | Reconcile with server data and explain failure. | rollback | Not assessed |
| Server Component | Component evaluated on server infrastructure to keep work off client | Read Spring data for list | — | Identical to SSR | What crosses the boundary? | Rendered component payload and serializable props to client components. | Client Component | Not assessed |
| Client Component | Component in client module graph enabling interactivity | Booking button | — | Only rendered in browser | Can it have initial HTML? | Yes, a framework can prerender it. | hydration | Not assessed |
| SSR | Generate initial HTML on request to deliver content early | Personalized dashboard | — | Eliminates client JavaScript | What activates controls? | Hydration for interactive components. | SSG | Not assessed |
| SSG | Prerender static output ahead of requests for reuse | Public clinic information | — | Always appropriate for private data | What is the trade-off? | Fast reuse at the cost of freshness. | ISR | Not assessed |
| ISR | Refresh static output after deployment to bound staleness | Refresh public specialty list | — | Exact timer guarantee | Why avoid for live booking checks? | Cached availability may be outdated. | revalidation | Not assessed |
| Hydration | Connect client logic to existing server HTML for interaction | Enable event handlers | — | Rebuild entire DOM intentionally | Why avoid random first render? | Client output should match server HTML. | SSR | Not assessed |
| Suspense | Fallback boundary for supported pending rendering work | Show skeleton for lazy panel | — | Observes arbitrary effect fetches | What activates it? | A descendant suspends during rendering. | streaming | Not assessed |
| Route handler | Next.js HTTP endpoint in the App Router | Chat POST proxy | Spring controller method | Same as a page | What does it return? | An HTTP response. | Server Action | Not assessed |
| Server Action | Server function used for a mutation through React action mechanisms | Submit a post | — | Trusted just because it runs server-side | What to check? | Authenticate, authorize and validate inputs. | revalidation | Not assessed |
| TestBed | Angular test environment for configuring dependencies and creating fixtures | Replace patient API service | Spring test context | Runs a full browser journey | Why override a provider? | Exercise a component with controlled dependencies. | fixture | Not assessed |
| Test harness | Interaction API hiding component implementation details | Choose a slot by visible text | — | Snapshot of internal HTML | Why prefer it? | Tests depend less on internal structure. | integration test | Not assessed |
| End-to-end test | Exercise a user journey across integrated layers | Login and book with Playwright | — | All dependencies always real | What should be documented? | Which services are real and which are stubbed. | integration test | Not assessed |
