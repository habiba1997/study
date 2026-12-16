# Weekly plan · January 2027

Start Sunday 3 January. Each week uses Sunday, Monday, Wednesday and Thursday for 50 minutes each. Tuesday or Friday is optional. Keep Saturday free. Dates slide after missed weeks.

Use the phase number in the [course list](Courses-To-Take-First.md). The focus below is a study filter, not a claimed chapter title. Use the exact course selections there, then the linked reading for missing details. Spread longer courses across their weeks. Stop at the allotted time and resume next session.

1. Study the relevant segment for 25 minutes. Reproduce a tiny example, then name the concept without notes.
2. Spend 15 minutes on reading and 35 on the first working change.
3. Finish the lab and deliberately trigger its failure case.
4. Verify the gate, explain the trade-off aloud and log evidence. After the phase material is complete, use remaining time for the matching deferred paper or add a fifth session.

Every gate is the prerequisite for the next week. Repeat a failed behavior with a smaller example before proceeding. A missing word alone goes to terminology recall.

## W01

**03 Jan · Navigation and semantics · 3 h 20**

[Course P1](Courses-To-Take-First.md) · [Reading and checkpoints](Fundamentals/README.md)

How browsers work, Client-server communication, HTML fundamentals, Semantic HTML.

- [ ] Study and reproduce the focus examples.
- [ ] Trace GET /patients from address bar through DNS, TLS, HTTP and HTML parsing. Mark up a heading, search form and table with a caption.
- [ ] Verify before advancing — A keyboard user can reach a labelled search field and submit it.

## W02

**10 Jan · Cascade and layout · 3 h 20**

[Course P1](Courses-To-Take-First.md) · [Reading and checkpoints](Fundamentals/README.md)

CSS fundamentals, CSS selectors and specificity, Box model, Flexbox, CSS Grid, Responsive design.

- [ ] Study and reproduce the focus examples.
- [ ] Build the patient grid at 320 and 1280 pixels. Break it with a long name, then fix overflow.
- [ ] Verify before advancing — Show the winning selector and measured box in DevTools.

## W03

**17 Jan · DOM and storage · 3 h 20**

[Course P1](Courses-To-Take-First.md) · [Reading and checkpoints](Fundamentals/README.md)

DOM, DOM manipulation, Browser rendering, Browser storage, Cookies, Local storage vs session storage.

- [ ] Study and reproduce the focus examples.
- [ ] Render three synthetic names as text, toggle a filter and persist only a display preference. Compare refresh, a fresh tab and reopening.
- [ ] Verify before advancing — Trace style, layout, paint and compositing. Explain each surviving value.

## W04

**24 Jan · HTTP and identity · 3 h 20**

[Course P1](Courses-To-Take-First.md) · [Reading and checkpoints](Fundamentals/README.md)

HTTP requests and responses, REST API integration, JSON, CORS, Browser security fundamentals, Authentication and authorization, JWT and session-based authentication, Keyboard focus and accessible names.

- [ ] Study and reproduce the focus examples.
- [ ] Inspect a JSON response, preflight and failed login against a mock API. Draw cookie and bearer flows.
- [ ] Verify before advancing — Distinguish 401, 403 and a browser CORS block. Restore focus after an error.

## W05

**31 Jan · Values and equality · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

What JavaScript is, JavaScript runtime, JavaScript vs Java, Variables and data types, var, let and const, Primitive vs reference values, Mutable vs immutable values, Type coercion, == vs ===, Truthy and falsy values, null vs undefined.

- [ ] Study and reproduce the focus examples.
- [ ] Predict and run comparisons involving zero, empty text, missing age and null. Alias a patient, then mutate it.
- [ ] Verify before advancing — Preserve age zero and distinguish absent from explicitly cleared.

## W06

**07 Feb · Scope and functions · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

Scope, Hoisting, Closures, Functions, Arrow functions, The this keyword.

- [ ] Study and reproduce the focus examples.
- [ ] Build a counter factory for each patient row. Detach a method and repeat with an arrow. Shadow a let binding.
- [ ] Verify before advancing — Two counters remain independent. Explain a ReferenceError before initialization.

## W07

**14 Feb · Collections and prototypes · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

Objects and arrays, Prototypes and inheritance, Classes, Destructuring, Spread and rest operators, Callbacks, Higher-order functions, map, filter, reduce, find and forEach.

- [ ] Study and reproduce the focus examples.
- [ ] Group appointments by doctor, extract available slots and total durations. Inspect an inherited class method.
- [ ] Verify before advancing — Explain which operations return arrays and which stop early or only perform effects.

## W08

**21 Feb · Modules and copying · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

Shallow vs deep copying, Optional chaining, Nullish coalescing, ES6 and later features, Modules, imports and exports, Error handling.

- [ ] Study and reproduce the focus examples.
- [ ] Export a pure booking update. Change one nested slot, deliberately throw on unknown ID and handle it at the boundary.
- [ ] Verify before advancing — Old slot stays intact and untouched rows keep identity.

## W09

**28 Feb · Event loop and fetch · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

Event loop, Call stack, Microtasks and macrotasks, Promises, Async and await, Fetch API, Asynchronous execution.

- [ ] Study and reproduce the focus examples.
- [ ] Log a synchronous marker, a timer and a resolved promise. Fetch two patients with reversed latency and an HTTP 404.
- [ ] Verify before advancing — Predict log order. Only the latest ID appears and a 404 reaches the error view.

## W10

**07 Mar · Lifetimes and rate limits · 3 h 20**

[Course P2](Courses-To-Take-First.md) · [Reading and checkpoints](JavaScript/README.md)

Debouncing and throttling, Memory management and common memory leaks, Execution context and Environment Record, Temporal dead zone and shadowing, Web APIs and garbage collection.

- [ ] Study and reproduce the focus examples.
- [ ] Debounce typing, throttle scroll and mount the list ten times. Trace closure captures in a heap snapshot.
- [ ] Verify before advancing — One settled query and one active listener remain. Explain the temporal dead zone.

## W11

**14 Mar · Types and erasure · 3 h 20**

[Course P3](Courses-To-Take-First.md) · [Reading and checkpoints](TypeScript/README.md)

TypeScript vs JavaScript, TypeScript vs Java, Static vs dynamic typing, Compilation and transpilation, Type inference, Type annotations, Interfaces, Type aliases, Classes, Access modifiers.

- [ ] Study and reproduce the focus examples.
- [ ] Port the list to strict TypeScript. Compare inferred locals, an interface DTO, a type alias and a class with private state.
- [ ] Verify before advancing — Inspect emitted JS and explain which checks disappeared.

## W12

**21 Mar · Narrowing and generic pages · 3 h 20**

[Course P3](Courses-To-Take-First.md) · [Reading and checkpoints](TypeScript/README.md)

Generics, Enums, Union and intersection types, Optional properties, Structural typing, Type narrowing, Type guards, any vs unknown vs never.

- [ ] Study and reproduce the focus examples.
- [ ] Model Page<T> and loading, success and failure as a discriminated union. Reject a malformed unknown body.
- [ ] Verify before advancing — Adding a variant breaks exhaustive handling until addressed.

## W13

**28 Mar · Compiler and injection · 3 h 20**

[Course P3](Courses-To-Take-First.md) · [Reading and checkpoints](TypeScript/README.md)

Utility types, Decorators, Dependency injection, tsconfig.json, Runtime vs compile-time validation.

- [ ] Study and reproduce the focus examples.
- [ ] Build an edit payload with Pick and Partial. Toggle strictNullChecks in a sandbox. Trace a decorator and inject a fake gateway.
- [ ] Verify before advancing — Reject bad JSON at runtime and explain how a provider token is resolved.

## W14

**04 Apr · Packages and scripts · 3 h 20**

[Course P4](Courses-To-Take-First.md) · [Reading and checkpoints](Tooling/README.md)

Node.js and its role in frontend development, npm, yarn and pnpm, package.json, package-lock.json, Semantic versioning, Dependency version ranges, Development vs production dependencies, npm scripts.

- [ ] Study and reproduce the focus examples.
- [ ] Compare a manifest and lock. In a new sandbox run a clean install and add lint, typecheck and build scripts.
- [ ] Verify before advancing — Explain tilde versus caret, production dependencies and reproducible CI.

## W15

**11 Apr · Build and delivery · 3 h 20**

[Course P4](Courses-To-Take-First.md) · [Reading and checkpoints](Tooling/README.md)

Build processes, Bundling, Webpack, Vite, Babel, Tree shaking, Code splitting, ESLint, Prettier, Environment configurations, Browser development tools, Source maps, Frontend deployment, Single responsibility and naming conventions.

- [ ] Study and reproduce the focus examples.
- [ ] Build a Vite demo. Lazy import a report, inspect chunks and source maps, compare the Webpack pipeline and deploy a preview.
- [ ] Verify before advancing — Cold navigation delays the report download and deep-link refresh works.

## W16

**18 Apr · Architecture and modules · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

What Angular is, Angular architecture, Angular CLI, Angular application structure, Components, Templates, Selectors, Decorators, NgModule, Root modules, Feature modules, Shared modules, Core modules.

- [ ] Study and reproduce the focus examples.
- [ ] Sketch the doctor bootstrap graph. Generate a sandbox Angular app and label root, feature, shared and core responsibilities.
- [ ] Verify before advancing — Trace one selector from template to class and identify the injector boundary.

## W17

**25 Apr · Template communication · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

Component communication, Parent-child communication, @Input and @Output, EventEmitter, Interpolation, Property binding, Event binding, Two-way binding, Directives, Structural and attribute directives, ngIf and ngFor, Pipes, Custom pipes.

- [ ] Study and reproduce the focus examples.
- [ ] Build a row receiving a patient and emitting selection. Add a status pipe and a highlight directive. Translate legacy list and condition syntax.
- [ ] Verify before advancing — Parent owns selection. Compare property, event and two-way binding.

## W18

**02 May · Injection and lifecycle · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

Services, Dependency injection, Providers and provider scopes, Singleton services, Component lifecycle hooks, Constructor vs ngOnInit, ngOnChanges, ngOnDestroy, Content projection, ViewChild and ContentChild.

- [ ] Study and reproduce the focus examples.
- [ ] Log service IDs at root and row scopes. Project an actions button and trace input changes through destruction.
- [ ] Verify before advancing — Predict instance counts and distinguish projected content from the view.

## W19

**09 May · Routing · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

Routing, Route parameters, Query parameters, Nested routes, Route guards, Resolvers, Lazy loading, Eager loading, Preloading.

- [ ] Study and reproduce the focus examples.
- [ ] Add nested patient details with a path ID and query filter. Compare a resolver, guard and preload policy.
- [ ] Verify before advancing — Reloading the URL restores selection. Inspect when each bundle arrives.

## W20

**16 May · Forms · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

Template-driven forms, Reactive forms, FormControl and FormGroup, FormArray, Validation, Custom validators.

- [ ] Study and reproduce the focus examples.
- [ ] Start with template search. Build a reactive booking form with a dynamic list of contacts and cross-field time validation.
- [ ] Verify before advancing — Invalid ranges block submit and errors are associated with fields.

## W21

**23 May · HTTP and auth · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

HttpClient, HTTP interceptors, Error handling, Authentication integration, State management.

- [ ] Study and reproduce the focus examples.
- [ ] Inject HttpClient through a patient gateway. Scope an interceptor to the API, handle expiry and clear cached state on logout.
- [ ] Verify before advancing — A forbidden response stays forbidden. No retry loop or leaked headers.

## W22

**30 May · Change detection · 3 h 20**

[Course P5](Courses-To-Take-First.md) · [Reading and checkpoints](Angular/README.md)

Angular application testing, Change detection, OnPush, Performance optimization.

- [ ] Study and reproduce the focus examples.
- [ ] Test an OnPush row with mutation then immutable replacement. Profile filtering 500 rows.
- [ ] Verify before advancing — Show which update reached the view and compare render counts.

## W23

**06 Jun · Stream basics · 3 h 20**

[Course P6](Courses-To-Take-First.md) · [Reading and checkpoints](RxJS/README.md)

What RxJS is, Why Angular uses RxJS, Reactive programming, Observable, Observer, Subscription, Observable vs Promise, Observable vs Java Stream, Cold vs hot observables, Subject, BehaviorSubject, ReplaySubject, AsyncSubject.

- [ ] Study and reproduce the focus examples.
- [ ] Observe two subscriptions to a cold request then compare a shared event source. Subscribe late to each subject type.
- [ ] Verify before advancing — Predict request count, replay and completion for late observers.

## W24

**13 Jun · Composition · 3 h 20**

[Course P6](Courses-To-Take-First.md) · [Reading and checkpoints](RxJS/README.md)

pipe, map, filter, tap, flatMap, switchMap, mergeMap, concatMap, exhaustMap, forkJoin, combineLatest, zip.

- [ ] Study and reproduce the focus examples.
- [ ] Draw timelines for search, upload, ordered edits and submit. Compare joining two finite reads with combining changing filters.
- [ ] Verify before advancing — Choose a flattening operator per workflow and predict emissions.

## W25

**20 Jun · Cancellation and recovery · 3 h 20**

[Course P6](Courses-To-Take-First.md) · [Reading and checkpoints](RxJS/README.md)

debounceTime, distinctUntilChanged, catchError, retry, finalize, take and takeUntil, Subscription cleanup, Async pipe, Memory leaks, Request cancellation, Race conditions, Practical operator selection scenarios.

- [ ] Study and reproduce the focus examples.
- [ ] Delay an old search, fail the next one, then recover. Navigate away during a request.
- [ ] Verify before advancing — Old results never overwrite new ones. Further searches survive errors and teardown runs.

## W26

**27 Jun · Standalone and signals · 3 h 20**

[Course P7](Courses-To-Take-First.md) · [Reading and checkpoints](Modern-Angular/README.md)

Angular version timeline, Angular 8 vs 10, Ivy, Standalone components, Standalone APIs, Typed reactive forms, Signals, computed, effect, Signals vs RxJS, Modern dependency injection, inject().

- [ ] Study and reproduce the focus examples.
- [ ] Move a copy of one row into a standalone sandbox. Inject a gateway and derive totals from typed form state exposed as a signal.
- [ ] Verify before advancing — Totals update without a second writable count. Explain the Ivy transition.

## W27

**04 Jul · Rendering and migration · 3 h 20**

[Course P7](Courses-To-Take-First.md) · [Reading and checkpoints](Modern-Angular/README.md)

Modern template control flow, @if, @for and @switch, Deferrable views, Modern routing, Modern change detection, Zoneless Angular, Server-side rendering, Hydration, Migration strategies, Deprecated features and their replacements.

- [ ] Study and reproduce the focus examples.
- [ ] Rewrite the list with tracked blocks, defer a chart and load details by route. Compare server HTML to hydrated DOM.
- [ ] Verify before advancing — No hydration mismatch. Show the notification that updates a zoneless view.

## W28

**11 Jul · Mobile shell · 3 h 20**

[Course P8](Courses-To-Take-First.md) · [Reading and checkpoints](Ionic/README.md)

What Ionic is, Ionic vs Angular, Ionic vs React Native, Ionic vs NativeScript, Hybrid vs native applications, WebView, Cordova, Capacitor, Native plugins, Ionic navigation, Ionic components, Ionic lifecycle hooks, Angular lifecycle vs Ionic lifecycle, ionViewWillEnter, ionViewDidEnter.

- [ ] Study and reproduce the focus examples.
- [ ] Trace the WebView, bridge and page stack on paper. Compare a NativeScript screen and simulate returning from details.
- [ ] Verify before advancing — Predict initialization and page entry logs on return.

## W29

**18 Jul · Device boundaries · 3 h 20**

[Course P8](Courses-To-Take-First.md) · [Reading and checkpoints](Ionic/README.md)

Ionic Storage, Camera integration, File handling, Image uploading, Network connectivity, Push notifications, Firebase Cloud Messaging, Mobile application architecture, NativeScript and OpenTok boundaries.

- [ ] Study and reproduce the focus examples.
- [ ] Diagram camera permission, file URI, upload, offline failure and push registration. Stub denied access.
- [ ] Verify before advancing — Explain recovery after denial and how logout unlinks a device.

## W30

**25 Jul · Doctor workflow · 3 h 20**

[Course P9](Courses-To-Take-First.md) · [Reading and checkpoints](Doctor/README.md)

Application initialization, Login and authentication, Token management, Doctor profiles, Patient management, Patient lists, Patient medical information, Patient vitals, Appointment scheduling, Available appointment slots, Doctor schedules.

- [ ] Study and reproduce the focus examples.
- [ ] Follow startup through patient selection and schedule lookup in the source review. Draw a sequence diagram.
- [ ] Verify before advancing — Mark which operations are reads and which writes are actually evidenced.

## W31

**01 Aug · Messaging and state · 3 h 20**

[Course P9](Courses-To-Take-First.md) · [Reading and checkpoints](Doctor/README.md)

Messaging, Conversations, Chat, Video-related functionality, Push notifications, Camera integration, Image uploads, Routing, Feature modules, Lazy loading, Dependency injection, Shared services, Application state, Local storage, REST API communication, RxJS subscriptions, Component lifecycle.

- [ ] Study and reproduce the focus examples.
- [ ] Trace one conversation and a video route. Map service state, storage, subscriptions and page return.
- [ ] Verify before advancing — Give a two-minute walkthrough with source evidence and one uncertainty.

## W32

**08 Aug · Rendering and identity · 3 h 20**

[Course P10](Courses-To-Take-First.md) · [Reading and checkpoints](React/README.md)

What React is, React vs Angular, JSX, Virtual DOM, Reconciliation, Components, Functional vs class components, Props, State, Component composition, Conditional rendering, Lists and keys.

- [ ] Study and reproduce the focus examples.
- [ ] Port the Angular row to JSX. Sort and remove records while one row is edited.
- [ ] Verify before advancing — Draft stays with patient ID. Explain reconciliation versus browser layout.

## W33

**15 Aug · Form ownership · 3 h 20**

[Course P10](Courses-To-Take-First.md) · [Reading and checkpoints](React/README.md)

Event handling, Controlled vs uncontrolled components, Forms, Lifting state up, Prop drilling, Component lifecycle, Immutability, Rendering and re-rendering, State batching.

- [ ] Study and reproduce the focus examples.
- [ ] Lift selection into the parent. Compare controlled search with an uncontrolled file field and queue three increments.
- [ ] Verify before advancing — Explain render snapshots and show how updater functions compose.

## W34

**22 Aug · Navigation and failure · 3 h 20**

[Course P10](Courses-To-Take-First.md) · [Reading and checkpoints](React/README.md)

Error boundaries, Fragments, Portals, React Router, API integration, Loading and error handling, Performance optimization.

- [ ] Study and reproduce the focus examples.
- [ ] Add a details route, modal portal, loading view and render error boundary. Simulate a rejected request.
- [ ] Verify before advancing — Retry works and the keyboard returns to the opener.

## W35

**29 Aug · Hook selection · 3 h 20**

[Course P11](Courses-To-Take-First.md) · [Reading and checkpoints](Redux/README.md)

useState, useEffect, useContext, useReducer, useRef, useMemo, useCallback, useLayoutEffect, Custom hooks, Rules of hooks.

- [ ] Study and reproduce the focus examples.
- [ ] Extract a search hook. Use a ref for focus, a reducer for form transitions and context for role.
- [ ] Verify before advancing — Two consumers have independent local state. Explain why hook order matters.

## W36

**05 Sep · Effects and identity · 3 h 20**

[Course P11](Courses-To-Take-First.md) · [Reading and checkpoints](Redux/README.md)

Dependency arrays, Effect cleanup, Stale closures, Infinite rendering loops, React.memo, Context API.

- [ ] Study and reproduce the focus examples.
- [ ] Create a stale timer and an effect loop in a sandbox, then fix both. Compare a memoized row with unstable callbacks.
- [ ] Verify before advancing — Repeated mounting leaves one timer and current data.

## W37

**12 Sep · Redux flow · 3 h 20**

[Course P11](Courses-To-Take-First.md) · [Reading and checkpoints](Redux/README.md)

Redux, Redux Toolkit, Actions, Reducers, Store, Dispatch, Selectors, Middleware, Redux Thunk.

- [ ] Study and reproduce the focus examples.
- [ ] Trace the university store. Rebuild a small shared draft with a Toolkit slice, selector and thunk.
- [ ] Verify before advancing — Replay actions and explain where asynchronous work occurs.

## W38

**19 Sep · Remote state · 3 h 20**

[Course P11](Courses-To-Take-First.md) · [Reading and checkpoints](Redux/README.md)

Server state vs client state, TanStack Query, Optimistic updates, When state management libraries are necessary, Axios interceptors and WebSocket cleanup.

- [ ] Study and reproduce the focus examples.
- [ ] Cache pages by query and role with TanStack Query. Simulate a rejected optimistic edit and disconnect a socket.
- [ ] Verify before advancing — Rollback preserves unrelated edits and logout clears private data.

## W39

**26 Sep · React evolution · 3 h 20**

[Course P12](Courses-To-Take-First.md) · [Reading and checkpoints](Modern-React/README.md)

React version evolution, React 16 vs 17 vs 18 vs 19 and subsequent stable versions, Hooks introduction, Concurrent rendering, Automatic batching, Transitions, Suspense, Lazy loading.

- [ ] Study and reproduce the focus examples.
- [ ] Compare legacy roots and modern batching. Keep typing urgent and transition a slow list. Lazy load details.
- [ ] Verify before advancing — Measure input responsiveness and explain fallback visibility.

## W40

**03 Oct · Actions and forms · 3 h 20**

[Course P12](Courses-To-Take-First.md) · [Reading and checkpoints](Modern-React/README.md)

Server Components, Actions, useOptimistic, Modern form handling, Modern performance features.

- [ ] Study and reproduce the focus examples.
- [ ] Sketch a Server Component feeding an interactive form. Use an action with pending and optimistic states in a framework sandbox.
- [ ] Verify before advancing — A conflict restores confirmed state. Explain what crosses the server boundary.

## W41

**10 Oct · Routing and boundaries · 3 h 20**

[Course P13](Courses-To-Take-First.md) · [Reading and checkpoints](Nextjs/README.md)

Next.js vs React, Next.js vs Angular, Framework vs library, Application structure, File-based routing, Pages Router, App Router, Layouts, Dynamic routes, Nested routes, Client Components, Server Components.

- [ ] Study and reproduce the focus examples.
- [ ] Map a Pages route to app/patients/[id]/page.tsx. Place search in a client child under a shared layout.
- [ ] Verify before advancing — Direct navigation works. Explain why Next supplies routing and server orchestration around React.

## W42

**17 Oct · Rendering choices · 3 h 20**

[Course P13](Courses-To-Take-First.md) · [Reading and checkpoints](Nextjs/README.md)

Server-side rendering, Client-side rendering, Static site generation, Incremental static regeneration, Hydration, Streaming, Suspense.

- [ ] Study and reproduce the focus examples.
- [ ] Serve public clinic information statically and private details dynamically. Stream slow sections behind Suspense.
- [ ] Verify before advancing — Compare view source, network waterfall and interactive DOM.

## W43

**24 Oct · Fetch and invalidation · 3 h 20**

[Course P13](Courses-To-Take-First.md) · [Reading and checkpoints](Nextjs/README.md)

Data fetching, Caching, Cache invalidation, Revalidation, API routes, Route handlers, Server Actions.

- [ ] Study and reproduce the focus examples.
- [ ] Call Spring from the server. Compare a route handler with a form action and refresh availability after booking.
- [ ] Verify before advancing — A second account sees no cached private response. Availability reflects the commit.

## W44

**31 Oct · Deployment and migration · 3 h 20**

[Course P13](Courses-To-Take-First.md) · [Reading and checkpoints](Nextjs/README.md)

Middleware and current equivalents, Authentication, Environment variables, SEO, Image optimization, Performance, Deployment, Integration with Spring Boot backends, Next.js version differences, particularly from my previous Next.js 14 experience.

- [ ] Study and reproduce the focus examples.
- [ ] Review a Next 14 route against migration notes. Add metadata to a public page, size images and inspect client bundles.
- [ ] Verify before advancing — No server secret in client output. A direct API call still enforces access.

## W45

**07 Nov · Mental models · 3 h 20**

[Course P14](Courses-To-Take-First.md) · [Reading and checkpoints](Comparisons/README.md)

JavaScript vs TypeScript, Angular vs React vs Next.js, Angular vs Ionic, Angular vs React Native, Angular services vs React custom hooks, Angular dependency injection vs React Context, Angular lifecycle vs React effects, Angular Signals vs React state, RxJS vs Promises, RxJS vs React data fetching.

- [ ] Study and reproduce the focus examples.
- [ ] Explain a shared gateway, changing search term and subscription cleanup in all three stacks.
- [ ] Verify before advancing — Give two analogies and one limit for each.

## W46

**14 Nov · Architecture choices · 3 h 20**

[Course P14](Courses-To-Take-First.md) · [Reading and checkpoints](Comparisons/README.md)

Angular forms vs React forms, Angular Router vs React Router vs Next.js routing, Angular change detection vs React reconciliation, NgRx vs Redux, SPA vs MPA, CSR vs SSR vs SSG vs ISR, Client-side vs server-side state, Component-based architecture across frameworks, Performance, maintainability and enterprise use cases, When to choose each technology, Advantages, disadvantages and trade-offs.

- [ ] Study and reproduce the focus examples.
- [ ] Write a decision record for an internal dashboard and a public clinic site. Include operational cost and testing strategy.
- [ ] Verify before advancing — Defend different choices when SEO or team constraints change.

## W47

**21 Nov · Test pyramid · 3 h 20**

[Course P15](Courses-To-Take-First.md) · [Reading and checkpoints](Testing/README.md)

Unit testing, Integration testing, End-to-end testing, Angular TestBed, Jasmine and Karma in older Angular projects, Current Angular testing tools, Jest, Vitest, React Testing Library, Playwright, Mocking HTTP calls, Testing asynchronous behavior, Testing forms, Test harnesses.

- [ ] Study and reproduce the focus examples.
- [ ] Write one validator test, a mocked request race, a form integration test and a Playwright booking journey.
- [ ] Verify before advancing — Make each fail intentionally then restore it without sleeps.

## W48

**28 Nov · Accessibility and security · 3 h 20**

[Course P15](Courses-To-Take-First.md) · [Reading and checkpoints](Testing/README.md)

Debugging frontend applications, Network debugging, Performance profiling, Accessibility fundamentals, Authentication flows, Secure token handling, XSS prevention, CSRF prevention, CORS configuration.

- [ ] Study and reproduce the focus examples.
- [ ] Trace login, expiry, denial and logout. Test keyboard order, unsafe text rendering and allowed origins with fixtures.
- [ ] Verify before advancing — Show server rejection, escaped output and accessible error recovery.

## W49

**05 Dec · Operations · 3 h 20**

[Course P15](Courses-To-Take-First.md) · [Reading and checkpoints](Testing/README.md)

Frontend logging and monitoring, CI/CD for frontend applications, Refresh token expiry and retry bounds.

- [ ] Study and reproduce the focus examples.
- [ ] Build a CI preview, profile search and capture a sanitized exception with a correlation ID. Simulate rollback.
- [ ] Verify before advancing — Find a slow API versus slow rendering and explain release recovery.

## W50

**12 Dec · Integration rehearsal · 3 h 20**
Revisit P13 data fetching and P15 browser tests. Read the [contract](Hands-On/README.md).

- [ ] Connect the three clients to the same Spring sandbox.
- [ ] Run two simultaneous bookings, expire one session and replay an older search response.
- [ ] Advance when each client shows the same outcome and Spring persists one reservation.

## W51

**19 Dec · Interview simulation · 3 h 20**
Review P14 trade-offs and the [experience answers](Interview-Experience-Answers.md).

- [ ] Complete all core material and close missing project evidence.
- [ ] Attempt [paper 12](Exams/12.md) with no notes, then review the key.
- [ ] Demonstrate one feature from scratch, explain a failed request and defend a migration. Schedule personal revision only for missed or uncertain items.
