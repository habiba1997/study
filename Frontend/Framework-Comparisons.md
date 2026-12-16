# Same patient search, different responsibilities

Start each answer with a constraint. For an internal scheduling screen, URL recovery, permission checks and stale responses matter more than indexing. A public clinic directory changes that decision.

| Concern | Angular | React client | Next.js App Router |
|---|---|---|---|
| Scope | Integrated framework with DI, forms and router | UI library with separately selected tools | React framework with routing, server execution and caching |
| Component boundary | Template, inputs, outputs, projected content | JSX, props, callbacks, children | React composition plus a server/client serialization boundary |
| Search | Reactive control and stream | Controlled input plus local or query state | URL search params and an interactive child |
| Detail navigation | Router config, params, resolvers, guards | React Router routes, loaders and redirects | Folders, dynamic segments, layouts and loading files |
| Booking form | Typed controls, group errors, template binding | Controlled fields or uncontrolled FormData | Form action or client mutation with pending state |
| Failure | HTTP error channel and UI state | Rejected requests and render boundaries are separate | Segment error handling and explicit expected action errors |
| Performance | Profile change detection, list tracking and deferred chunks | Profile commits, unstable props and large lists | Inspect waterfall, client JS, cache isolation and server latency |
| Ownership cost | Shared conventions reduce team variation, but require framework fluency | Flexible adoption increases library and convention decisions | Integrated server features require cache and runtime expertise |
| Choose when | Several teams maintain complex internal forms | Existing Spring APIs need interactive incremental UI | Public pages benefit from pre-rendering alongside interactive routes |

## Analogies with limits

| Pair | Shared problem | Meaningful difference and decision |
|---|---|---|
| JavaScript / TypeScript | Browser behavior | TS adds static checks before execution. Validate unknown JSON in either language. |
| Angular / Ionic | Build screens | Angular supplies application structure. Ionic supplies mobile UI and navigation, often in a WebView. They can be used together. |
| Angular / React Native / NativeScript | Component-based clients | Angular commonly targets DOM. React Native and NativeScript use native views. Choose based on required platform APIs and team skills. |
| Service / custom hook | Reuse logic | A root service shares an instance. Calling a hook twice normally creates separate local state. |
| DI / Context | Avoid threading dependencies through every layer | Angular resolves tokens and constructs scoped providers. Context reads the nearest provided value. Consumers can render when it changes. |
| Lifecycle / effects | Own external resources | ngOnInit runs once per instance. Effects synchronize after commits, clean up before relevant reruns and on unmount. Development may probe cleanup again. |
| Signals / React state | Refresh dependent UI | Signals track reads. React state is a snapshot per render. Use computed for signal derivation and usually derive directly during React render. |
| Change detection / reconciliation | Keep UI consistent | Angular checks eligible template bindings. React reconciles element trees by type, position and key before committing changes. Neither guarantees cheap layout. |
| RxJS / promises | Represent async work | Observable pipelines can deliver multiple values and teardown. A promise settles once. Abort a fetch through its signal. |
| RxJS / React fetching | Avoid stale results | switchMap switches subscriptions. A React effect needs cleanup or a cache library managing request identity. RxJS also works outside Angular. |
| NgRx / Redux Toolkit | Predictable transitions | NgRx often uses injected stores and observable effects. Redux commonly uses selectors, thunks and listener middleware. Both add overhead for local toggles. |
| Client / server state | Display current data | A modal belongs to the client. Availability belongs to Spring and can go stale. Revalidate after a conflict. |

## Delivery choices

| Model | Timing | Example | Cost to defend |
|---|---|---|---|
| SPA | Client navigation within one document | Scheduler | Initial JS and navigation recovery |
| MPA | New document per navigation | Simple public information pages | Reloading state across pages |
| CSR | Browser builds content | Authenticated filters | JS and request waterfall before useful content |
| SSR | Server generates HTML per request | Personalized dashboard | Server latency and hydration consistency |
| SSG | Prebuild reusable output | Clinic FAQ | Stale data until rebuild or invalidation |
| ISR | Regenerate static output under a freshness policy | Public clinic directory | Temporary staleness and invalidation complexity |

SPA and MPA describe navigation. CSR, SSR, SSG and ISR describe rendering or regeneration. An initially server-rendered application can still navigate like an SPA. Streaming progressively delivers output. Hydration connects interactive client code to initial HTML. Neither is a data authorization mechanism.
