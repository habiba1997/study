# Frontend • deferred until after backend study

Start with the [frontend learning plan](../../Angular-React-Interview-Plan.md) when ready. No frontend score, start date or automatic delivery. Study each module first. Use the doctor project for Angular 8 and Ionic examples. Explicitly distinguish modern APIs from historical work. After study, attempt each section as a full paper.

115 open practical prompts plus 18 historical items. For each prompt give a concrete example, explain what happens, identify a failure mode and demonstrate a fix or trade-off. Score each criterion separately. When a task requires implementation, keep execution pending until supported by results.

## F01 — Web, JavaScript and TypeScript

- [ ] **F01-1** Trace a browser request from URL to painted screen.
- [ ] **F01-2** Repair a form with inaccessible labels and keyboard navigation.
- [ ] **F01-3** Compare Grid and Flexbox for a responsive appointment calendar.
- [ ] **F01-4** Trace var and let inside delayed callbacks.
- [ ] **F01-5** Explain == versus === with a falsy input.
- [ ] **F01-6** Predict this in detached methods versus arrow callbacks.
- [ ] **F01-7** Trace promises, timers and synchronous logs.
- [ ] **F01-8** Debounce search while preventing stale responses.
- [ ] **F01-9** Show shared nested state after a shallow copy.
- [ ] **F01-10** Model success and failure with a discriminated union.
- [ ] **F01-11** Narrow unknown JSON before reading a property.
- [ ] **F01-12** Write a typed generic API result mapper.
- [ ] **F01-13** Explain why a TypeScript interface cannot validate JSON at runtime.
- [ ] **F01-14** Compare target, module and strict settings.
- [ ] **F01-15** Diagnose a lockfile versus package range mismatch.

## F02 — Angular architecture and templates

- [ ] **F02-1** Trace the doctor app bootstrap to the cover route.
- [ ] **F02-2** Draw the AppModule imports and providers.
- [ ] **F02-3** Separate declarations, imports and exports.
- [ ] **F02-4** Identify a feature module boundary in the home area.
- [ ] **F02-5** Decide what belongs in shared versus core modules.
- [ ] **F02-6** Migrate one module component to standalone.
- [ ] **F02-7** Design a parent list and child selection event.
- [ ] **F02-8** Contrast input binding with interpolation.
- [ ] **F02-9** Trace two-way binding as property plus event.
- [ ] **F02-10** Implement a reusable attribute directive.
- [ ] **F02-11** Compare structural directives with built-in control flow.
- [ ] **F02-12** Write a pure date display pipe and explain invalidation.
- [ ] **F02-13** Use content projection for a card.
- [ ] **F02-14** Choose ViewChild versus ContentChild.
- [ ] **F02-15** Explain constructor, ngOnChanges and ngOnInit order.
- [ ] **F02-16** Prevent a listener leak on destruction.
- [ ] **F02-17** Diagnose two instances of a service provided at different scopes.
- [ ] **F02-18** Override a provider with a test double.
- [ ] **F02-19** Compare inject() with constructor injection.
- [ ] **F02-20** Explain Ivy migration risks from Angular 8.

## F03 — Angular routing, HTTP, forms and performance

- [ ] **F03-1** Design nested patient routes with parameters.
- [ ] **F03-2** Handle a query parameter change without recreation.
- [ ] **F03-3** Explain lazy routes with PreloadAllModules.
- [ ] **F03-4** Separate route guards from server authorization.
- [ ] **F03-5** Choose resolver versus loading state in the component.
- [ ] **F03-6** Build a typed reactive booking form.
- [ ] **F03-7** Model dynamic appointment slots with FormArray.
- [ ] **F03-8** Compare template-driven and reactive validation.
- [ ] **F03-9** Write cross-field date validation.
- [ ] **F03-10** Prevent duplicate submissions and handle 409.
- [ ] **F03-11** Inject a typed HttpClient service.
- [ ] **F03-12** Explain two subscriptions triggering duplicate requests.
- [ ] **F03-13** Design a scoped auth interceptor.
- [ ] **F03-14** Avoid a refresh loop on 401.
- [ ] **F03-15** Show a stale OnPush view caused by mutation.
- [ ] **F03-16** Compare computed signals and effects.
- [ ] **F03-17** Track list items by ID after sorting.
- [ ] **F03-18** Explain hydration mismatch with a browser-only API.
- [ ] **F03-19** Measure bundle size before and after lazy loading.
- [ ] **F03-20** Test a failed API request and recovery.

## F04 — RxJS and Ionic

- [ ] **F04-1** Compare a cold observable with an eager Promise.
- [ ] **F04-2** Show hot multicast behavior with two subscribers.
- [ ] **F04-3** Choose Subject versus BehaviorSubject for current profile.
- [ ] **F04-4** Compare ReplaySubject buffers and AsyncSubject completion.
- [ ] **F04-5** Compose map, filter and tap.
- [ ] **F04-6** Model switchMap search cancellation.
- [ ] **F04-7** Preserve write order with concatMap.
- [ ] **F04-8** Limit independent concurrent calls with mergeMap.
- [ ] **F04-9** Prevent duplicate submits with exhaustMap.
- [ ] **F04-10** Explain forkJoin with a never-completing input.
- [ ] **F04-11** Compare combineLatest with zip timing.
- [ ] **F04-12** Place catchError so future search inputs survive.
- [ ] **F04-13** Choose retry boundaries for writes.
- [ ] **F04-14** Show finalize on cancellation.
- [ ] **F04-15** Compare async pipe and manual teardown.
- [ ] **F04-16** Explain WebView versus native UI.
- [ ] **F04-17** Compare Ionic and NativeScript.
- [ ] **F04-18** Explain Cordova versus Capacitor plugins.
- [ ] **F04-19** Refresh a cached page on ionViewWillEnter.
- [ ] **F04-20** Handle camera cancellation and upload failure.
- [ ] **F04-21** Trace FCM notification cleanup.
- [ ] **F04-22** Explain storage and logout boundaries.

## F05 — React and Redux

- [ ] **F05-1** Convert a class component to a function.
- [ ] **F05-2** Trace a JSX update through reconciliation.
- [ ] **F05-3** Diagnose index keys after reordering.
- [ ] **F05-4** Compare props and state ownership.
- [ ] **F05-5** Show a batched update using a functional setter.
- [ ] **F05-6** Fix stale interval state.
- [ ] **F05-7** Explain cleanup before dependency changes.
- [ ] **F05-8** Prevent an infinite effect loop.
- [ ] **F05-9** Distinguish useRef from useState.
- [ ] **F05-10** Choose useMemo versus useCallback after profiling.
- [ ] **F05-11** Compare useEffect and useLayoutEffect.
- [ ] **F05-12** Separate controlled and uncontrolled inputs.
- [ ] **F05-13** Extract a custom hook without accidentally sharing state.
- [ ] **F05-14** Trace a Redux Toolkit action to a selector.
- [ ] **F05-15** Model loading and failure in a thunk.
- [ ] **F05-16** Compare Context with Redux for frequent updates.
- [ ] **F05-17** Choose a query cache versus client state.
- [ ] **F05-18** Roll back an optimistic edit.
- [ ] **F05-19** Explain Suspense versus error boundaries.
- [ ] **F05-20** Compare React 16.8, 17, 18 and 19.

## F06 — Next.js and framework selection

- [ ] **F06-1** Compare React as a library with Next.js as a framework.
- [ ] **F06-2** Port a Pages route to App Router.
- [ ] **F06-3** Design dynamic patient routes with shared layouts.
- [ ] **F06-4** Choose a Server or Client Component boundary.
- [ ] **F06-5** Explain why a Client Component can still generate initial HTML.
- [ ] **F06-6** Compare CSR, SSR, SSG and ISR for distinct pages.
- [ ] **F06-7** Diagnose a hydration mismatch.
- [ ] **F06-8** Stream a slow section with Suspense.
- [ ] **F06-9** Separate private and shared cache entries.
- [ ] **F06-10** Invalidate a booking view after a mutation.
- [ ] **F06-11** Choose a route handler versus a server action.
- [ ] **F06-12** Connect a Next.js page to Spring Boot.
- [ ] **F06-13** Prevent secrets from entering the client bundle.
- [ ] **F06-14** Compare session cookies with bearer authentication.
- [ ] **F06-15** Measure image and bundle performance.
- [ ] **F06-16** Compare Angular DI with React Context.
- [ ] **F06-17** Compare signals, Observables and React state.
- [ ] **F06-18** Justify Angular versus React versus Next.js for an enterprise portal.

## Historical items moved out of backend delivery

Use original keys by ID for these questions. Keep old attempts separate.

### E3-Q20

A returned JavaScript function continues to access variables from the scope where it was created. What is this?

A. Closure  
B. CSS inheritance  
C. Database cursor  
D. Static linking

### E3-Q21

A long synchronous JavaScript operation runs on the browser main thread. What happens?

A. It can delay UI response and queued callbacks until the stack is available  
B. Promises automatically move it to another CPU  
C. It blocks only the network thread  
D. The browser renders independently of that thread in all cases

### E3-Q22

Which HTML pairing is appropriate?

A. bdo changes the stored string characters permanently  
B. abbr replaces text with its title attribute automatically  
C. dl contains description terms in dt and descriptions in dd; canvas is a drawing surface  
D. dt is a video player; dd is a page title

### E3-Q23

Which selector targets only direct li children of a ul?

A. ul li  
B. ul ~ li  
C. ul + li  
D. ul > li

### E3-Q24

Which statement is correct?

A. mailto: is a valid scheme; a URL space is typically percent-encoded as %20, not a lone %  
B. mail: is the standard mailto scheme  
C. rel sets the URL destination  
D. target=new always means a unique new window

### E3-Q25

True or false: declaring an HTTP response type in TypeScript guarantees the server actually returned that shape at runtime.

### E3-Q26

A large frontend needs independent features with shared UI primitives. Which organization is most defensible?

A. Let every feature mutate all other feature internals  
B. Define feature boundaries and explicit shared contracts, avoiding uncontrolled coupling  
C. Duplicate every shared component  
D. One global file with all state

### E3-Q27

A React list changes but code mutates the existing state array and reuses its identity. What is a safer normal update pattern?

A. Use array indices as keys even when items reorder  
B. Skip state setters entirely  
C. Always mutate props too  
D. Create the new state value and preserve stable keys for item identity

### E3-Q28

Several Angular components share a service. Which statement about its state is correct?

A. Every injection always creates a distinct instance  
B. Provider scope determines instance sharing; shared mutable state needs an explicit ownership/update policy  
C. A service eliminates all subscription cleanup concerns  
D. Angular guarantees all service state is immutable

### E3-Q29

A search box should switch to the latest request stream and stop using previous results. Which RxJS operator is commonly appropriate?

A. concatMap to queue every request indefinitely  
B. mergeMap solely to enforce latest-only output  
C. tap to cancel all subscriptions automatically  
D. switchMap

### E3-Q30

True or false: a frontend route guard and form validation are sufficient to enforce authorization and data integrity without backend checks.

### E3-Q31

Initial load is slow because users download code for rarely visited screens. Which change targets that cause?

A. Load every screen eagerly  
B. Add more synchronous initialization  
C. Disable compression  
D. Use route-based code splitting/lazy loading and measure bundle/network impact

### E6-Q1

The doctor manifest says ~8.1.2 and lockfile says 8.1.3. Which records the resolved version?

- A. Manifest range
- B. Lockfile
- C. Ionic version

### E6-Q2

A cached page must refresh on every return. Which hook fits?

- A. ionViewWillEnter
- B. Constructor
- C. ngOnInit alone

### E6-Q3

Only the newest search response should update results. Which operator fits?

- A. concatMap
- B. switchMap
- C. mergeMap

### E6-Q4

A total is derived from a cart signal. Which API expresses this directly?

- A. HttpClient
- B. computed
- C. Router

### E6-Q5

What should happen before replacing a subscription when a dependency changes?

- A. Subscribe again without cleanup
- B. Mutate props
- C. Run previous effect cleanup

### E6-Q6

Rows are reordered and contain editable state. Which key preserves row identity?

- A. Stable record ID
- B. Array position
- C. Random value each render
