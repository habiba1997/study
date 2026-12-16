# Version bridge · 16 December 2026

The public npm latest tags returned Angular core 22.3.3, React 19.3.1 and Next.js 16.5.2 during preparation. Recheck before starting in January with `npm view @angular/core version`, `npm view react version` and `npm view next version`. These are study targets. Use the [dependency audit](Experience-Inventory.md#dependency-audit) for actual historical pins and ranges. A lockfile alone cannot prove use of a feature.

## Angular

| Generation | What changes in the interview explanation |
|---|---|
| 8 → 10 | Doctor uses NgModules, lazy route imports and constructor injection. Angular 8 offered Ivy as an opt-in. Angular 9 made Ivy the default compiler and rendering pipeline. Angular 10 retained module architecture with stricter project options and CommonJS warnings. Check actual builder settings before naming a renderer. |
| 14–15 | Typed reactive forms arrived in 14. Standalone components went from preview in 14 to stable in 15. Bootstrap with application providers and import template dependencies locally. |
| 16–17 | Signals appeared in 16. Read a signal to register a dependency in reactive contexts, use computed for derived values and reserve effect for external synchronization. Version 17 introduced block control flow and deferrable views. |
| 18–19 | Control flow stabilized in 18. Standalone became the component default in 19. Existing NgModule declarations can remain explicitly non-standalone. |
| 20–21 | Migrate deprecated structural conditionals and loops to @if and @for with stable tracking. Zoneless is the default from 21. New CLI testing uses Vitest and jsdom. Maintain Jasmine and Karma tests while migrating deliberately. |
| 22 | OnPush is the default. Compare explicit Eager checking. A signal consumed by a template, input update or listener can notify Angular. A random assignment in a timer may leave a stale screen. |

**Migration rehearsal** — Use an isolated sandbox. Capture route, auth and form behavior first. Check Node, TypeScript, RxJS, Ionic and plugin compatibility at every major. Follow the update guide one major at a time where supported. Run migrations and tests per step, keeping rollback points. For unsupported toolchains compare the cost of a clean shell with ported feature slices. Separate standalone conversion, typed forms, block syntax, functional guards and interceptors, inject(), and zoneless changes. Constructor injection and NgModules still have valid uses. For SSR keep browser APIs out of server paths and check hydration against identical initial data.

[Compatibility](https://angular.dev/reference/versions) · [Migration tools](https://angular.dev/reference/migrations) · [Update guide](https://angular.dev/update-guide) · [Zoneless](https://angular.dev/guide/zoneless) · [Component defaults](https://angular.dev/guide/components/advanced-configuration) · [Testing](https://angular.dev/guide/testing)

## React

| Generation | Revision |
|---|---|
| 16 | Fiber reconciliation and error boundaries. Hooks arrived in 16.8, so 16.14 projects may contain either classes or functions. |
| 17 | Gradual upgrades and event delegation at the root. The modern JSX transform can remove explicit React imports for JSX. |
| 18 | createRoot enables broader automatic batching. Concurrent rendering can pause or discard work. Keep render pure. Transitions mark lower-priority work. Streaming SSR uses Suspense boundaries. |
| 19 | Actions, useActionState, useOptimistic and form pending behavior. Server Components require compatible tooling. A server-rendered client component still ships interactive code. |
| 19.2–19.3 | Study Activity and useEffectEvent in 19.2 and ViewTransition in 19.3 as optional depth. Profile before adding memoization and check whether compiler optimization is actually enabled. |

[React versions](https://react.dev/versions) · [React 19](https://react.dev/blog/2024/12/05/react-19) · [19.3](https://react.dev/blog/2026/09/09/react-19-3)

## Next.js

React defines components and rendering. Next.js provides route conventions, a server runtime, data and caching policies, and deployment tooling. Spring remains responsible for domain invariants.

- **13–14** — Pages Router uses pages, API routes and page-level data functions. App Router uses folders, layouts, loading and error boundaries, Server Components by default and route handlers. Server Actions stabilized in 14. Identify the actual router before explaining behavior.
- **15** — Review changed defaults for fetch and GET handlers. Avoid carrying implicit caching assumptions from 14. Request APIs moved toward asynchronous access.
- **16** — Await request APIs such as cookies and dynamic params. Review the middleware to proxy file convention, Node runtime implications, Turbopack defaults and opt-in Cache Components. Run lint explicitly in CI. A proxy redirect cannot replace authorization in an action or Spring endpoint.

For a public clinic directory compare cached HTML and on-demand revalidation. For patient data choose explicit request isolation. After a successful write, distinguish route refresh, path invalidation and tagged data expiration. Confirm behavior on a production build with two identities.

[Next.js 15 guide](https://nextjs.org/docs/app/guides/upgrading/version-15) · [Next.js 16 guide](https://nextjs.org/docs/app/guides/upgrading/version-16) · [Support](https://nextjs.org/support-policy)
