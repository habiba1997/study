# Angular and React interview revision

Goal: explain the doctor app from memory, then implement one small feature in both frameworks. Spend 45 minutes per session (10 recall, 25 implementation, 10 interview practice). Use synthetic data. Keep the original mobile app unchanged.

## What versions have I used?

> My graduation project was the doctor side of an Ionic 4 app built with Angular 8. The lockfile records Angular 8.1.3. The app used feature modules, Angular Router, injected services, HttpClient and RxJS for patient and appointment workflows. I also worked with Angular 10 in a separate admin project.

Keep only statements you can personally defend. Repository code establishes project scope, not who implemented each feature or what shipped.

| Repository evidence | Version evidence |
|---|---|
| [Doctor manifest](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/package.json) and [lockfile](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/package-lock.json) | Declared Angular ~8.1.2. Locked core and CLI 8.1.3, Ionic Angular 4.11.10, RxJS 6.5.5, TypeScript 3.4.5 |
| [Admin and User System](https://github.com/habiba1997/Admin-and-User-System_Angular) | Angular ~10.1.4 |
| [University](https://github.com/habiba1997/react-redux-Al.maarefa.University) and [React crash course](https://github.com/habiba1997/react-crash-course) | React ^16.14.0 and ^17.0.1 respectively |
| [Nextjs](https://github.com/habiba1997/Nextjs) | React ^18 with Next.js 14.1.1 |

A range describes allowed installs. The lockfile records a resolved dependency tree. Ionic provides mobile UI and native integrations. Angular is the framework. Next.js is a framework built on React. The doctor client alone does not establish the backend language or a separate patient app.

## Doctor app walkthrough

- [App composition](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/app.module.ts) — NgModule wires browser support, Ionic, routing, storage, forms, HTTP and native providers. Explain constructor injection and how provider scope controls shared instances.
- [Startup](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/app-routing.module.ts) — The empty route redirects to cover. Login and home use dynamic loadChildren imports. PreloadAllModules can fetch lazy bundles after initial navigation. Lazy loading and preloading can coexist.
- [Feature boundaries](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/home.module.ts) — Trace patient profile, messages, chat, conversation, doctor slots, appointments, scheduling and video/:id. A route parameter identifies the resource. The server still has to authorize access.
- [Patient list](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/patientList/patient-list.component.ts) — Follow ionViewWillEnter → getPatientList → subscription → component state → navigation. Compare first initialization with refreshing a cached Ionic page on return.
- [Template](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/patientList/patient-list.component.html) — Find *ngFor and *ngIf. Rebuild with @for and @if, tracking by stable patient ID. Distinguish loading, empty, error and populated states.
- [API layer](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/HttPService/http.service.ts) — Login, authenticated doctor lookup, adding and listing patients, vitals, profile edits, image upload, FCM token updates, inbox/sent pagination, threads, replies, schedule and slot lookup. Split this large service by domain. Replace any with typed DTOs. Check whether flattening an inbox array emits one item or a list.
- [In-memory state](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/services/datastream/datastreaming.service.ts) — Trace profile updates and clearData. Discuss what survives navigation, logout and a full restart.
- [Persistence](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/services/datastorage/datastorage.service.ts) — Contrast promise-based token retrieval with observable HTTP responses. Decoding a JWT does not validate it. Avoid storing passwords or logging tokens.
- [Profile photos](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/profile/profile.component.ts) — Follow camera selection into postProfileImage. Test cancellation and failed upload with a mock device adapter.
- [Chat](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/home/chat/chat.component.ts) — Compare ionViewWillEnter with ionViewDidEnter. Trace subscriptions, navigation and camera usage. Decide which listeners should stop on view exit versus destruction.
- [App lifecycle](https://github.com/habiba1997/Graduation-Project-Doctor/blob/master/src/app/app.component.ts) — Inspect splash timer and FCM notification subscription. Explain why a long-lived event source needs different cleanup from a single HTTP request.

## Ten study sessions

| Done | Session | Deliverable and interview check |
|---|---|---|
| [ ] | 1. Angular 8 architecture | Draw the route-to-template flow above. Explain NgModule declarations, imports and providers. Why can a page refresh without being constructed again? |
| [ ] | 2. Components and templates | Build patient list and detail components with typed inputs and selection events. Explain interpolation, property binding, event binding and two-way binding. |
| [ ] | 3. Spring API integration | Mock GET /patients?q= and GET /patients/{id}/slots. Inject HttpClient through a service. Show retry, empty and error states. Explain how two subscriptions can cause two requests. |
| [ ] | 4. RxJS | Add debounceTime, distinctUntilChanged and switchMap to search. Simulate a slow first response. Prove it cannot replace the latest results. Handle errors inside the inner stream so future searches still work. |
| [ ] | 5. Forms and appointments | Build a typed reactive form with required date and slot, validate on submit, prevent double clicks and handle HTTP 409. Explain why concurrency protection belongs on the server too. |
| [ ] | 6. Modern Angular | Rebuild one feature using standalone components, provideHttpClient, signals, computed and built-in control flow. Keep RxJS for asynchronous search. Explain OnPush and immutable updates. |
| [ ] | 7. React foundations | Rebuild the list using props, useState and stable keys. Derive filtered rows during render. Explain stale closures and functional state updates. |
| [ ] | 8. React data and forms | Implement a custom search hook with effect cleanup and AbortController. Add a controlled booking form. Explain when Context or Redux would help. |
| [ ] | 9. Testing and performance | In each implementation test loading, no matches, failed request, stale result and conflicting booking. Profile a long list before adding memoization. |
| [ ] | 10. Mock interview | Give a 90-second project overview, a two-minute framework comparison and a migration proposal. Answer the questions below without notes. Repeat misses after two days. |

## Angular versus React

| Question | Angular | React |
|---|---|---|
| How do I compose UI? | Components and templates, inputs and outputs | Components, JSX, props and callbacks |
| Where does shared logic live? | Injectable services with scoped providers | Custom hooks reuse logic. Lift state or use a provider/store to share values |
| How do I derive state? | computed for signal dependencies | Calculate during render. useMemo can cache expensive work |
| How do I handle streams? | RxJS operators and async pipe or signal interop | Effects with cleanup, a data library, or framework data loading |
| How do I handle forms? | Template-driven or reactive controls and validators | Controlled or uncontrolled inputs, form actions or libraries |
| How do I avoid unnecessary work? | OnPush, stable tracking keys and signals | Stable keys, local state and measured memoization |
| When would I choose it? | Teams wanting shared conventions for routing, forms and DI | Teams wanting composable UI with flexibility in supporting libraries |

## Version questions and answer checks

- **Angular 8 to 10** — Both projects are from the module-based era. Angular 9 made Ivy the default. Explain the compiler change separately from features actually used.
- **Angular 14–15** — Typed reactive forms arrived in 14. Standalone APIs were introduced in 14 and stabilized in 15. Existing NgModules still interoperate.
- **Angular 16–17** — Signals appeared in 16. Built-in control flow appeared in 17. A signal exposes a current value. An observable represents emissions over time and can complete or error.
- **Angular 19** — Standalone became the default for newly authored components. Do not attribute these modern features to the doctor app.
- **React 16.8, 17, 18 and 19** — Hooks arrived in 16.8. React 17 focused on gradual upgrades. React 18 introduced createRoot, broader automatic batching and transitions. React 19 added Actions and useOptimistic. Treat 19 as revision unless you have another project to cite.
- **Is useEffect the equivalent of ngOnInit?** No. Effects synchronize with external systems and can clean up and run again when dependencies change. ngOnInit runs once per Angular component instance.
- **Would you use switchMap for booking?** Use it for replaceable reads. Cancelling the client subscription cannot guarantee rollback of a write. Guard duplicate submits and enforce booking uniqueness in the backend.
- **How would you migrate the doctor app?** Capture behavior with tests. Verify Node, TypeScript, RxJS, Ionic and plugin compatibility per major. Upgrade incrementally. Test native features on devices before modernizing one feature at a time.

## Progress

Score each answer 0 for missed, 1 for partial, 2 for correct with an example. Record confidence separately. A correct but hesitant explanation needs speaking practice. A confidently wrong answer needs a concept review.

| Attempt | Date | Score /16 | Unsure topics | Next practice |
|---|---|---|---|---|
| Baseline | | | | |
| After session 10 | | | | |
| Two-day retest | | | | |

[Angular compatibility](https://angular.dev/reference/versions) · [Angular migrations](https://angular.dev/reference/migrations) · [Angular update guide](https://angular.dev/update-guide) · [React versions](https://react.dev/versions) · [React 19](https://react.dev/blog/2024/04/25/react-19)
