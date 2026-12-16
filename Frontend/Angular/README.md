# Angular fundamentals

[Phase 5 course](../Courses-To-Take-First.md) · [Reading](https://angular.dev/overview) · [Project](../Hands-On/README.md)

## W16 · Architecture and modules

NgModule groups declarations and imports. Modern standalone components declare template dependencies directly.

**Practice** — Sketch the doctor bootstrap graph. Generate a sandbox Angular app and label root, feature, shared and core responsibilities.

**Ready when** — Trace one selector from template to class and identify the injector boundary.

- [ ] P05.01 What Angular is
- [ ] P05.02 Angular architecture
- [ ] P05.03 Angular CLI
- [ ] P05.04 Angular application structure
- [ ] P05.05 Components
- [ ] P05.06 Templates
- [ ] P05.07 Selectors
- [ ] P05.08 Decorators
- [ ] P05.09 NgModule
- [ ] P05.10 Root modules
- [ ] P05.11 Feature modules
- [ ] P05.12 Shared modules
- [ ] P05.13 Core modules

## W17 · Template communication

An input supplies data. An output reports intent. Structural directives change the rendered tree.

**Practice** — Build a row receiving a patient and emitting selection. Add a status pipe and a highlight directive. Translate legacy list and condition syntax.

**Ready when** — Parent owns selection. Compare property, event and two-way binding.

- [ ] P05.14 Component communication
- [ ] P05.15 Parent-child communication
- [ ] P05.16 @Input and @Output
- [ ] P05.17 EventEmitter
- [ ] P05.18 Interpolation
- [ ] P05.19 Property binding
- [ ] P05.20 Event binding
- [ ] P05.21 Two-way binding
- [ ] P05.22 Directives
- [ ] P05.23 Structural and attribute directives
- [ ] P05.24 ngIf and ngFor
- [ ] P05.25 Pipes
- [ ] P05.26 Custom pipes

## W18 · Injection and lifecycle

Construction obtains dependencies. Initial ngOnChanges precedes ngOnInit when bound inputs change.

**Practice** — Log service IDs at root and row scopes. Project an actions button and trace input changes through destruction.

**Ready when** — Predict instance counts and distinguish projected content from the view.

- [ ] P05.27 Services
- [ ] P05.28 Dependency injection
- [ ] P05.29 Providers and provider scopes
- [ ] P05.30 Singleton services
- [ ] P05.31 Component lifecycle hooks
- [ ] P05.32 Constructor vs ngOnInit
- [ ] P05.33 ngOnChanges
- [ ] P05.34 ngOnDestroy
- [ ] P05.35 Content projection
- [ ] P05.36 ViewChild and ContentChild

## W19 · Routing

Preloading can fetch a lazy route before the user visits it.

**Practice** — Add nested patient details with a path ID and query filter. Compare a resolver, guard and preload policy.

**Ready when** — Reloading the URL restores selection. Inspect when each bundle arrives.

- [ ] P05.37 Routing
- [ ] P05.38 Route parameters
- [ ] P05.39 Query parameters
- [ ] P05.40 Nested routes
- [ ] P05.41 Route guards
- [ ] P05.42 Resolvers
- [ ] P05.43 Lazy loading
- [ ] P05.44 Eager loading
- [ ] P05.45 Preloading

## W20 · Forms

FormGroup names controls. FormArray tracks a variable sequence.

**Practice** — Start with template search. Build a reactive booking form with a dynamic list of contacts and cross-field time validation.

**Ready when** — Invalid ranges block submit and errors are associated with fields.

- [ ] P05.46 Template-driven forms
- [ ] P05.47 Reactive forms
- [ ] P05.48 FormControl and FormGroup
- [ ] P05.49 FormArray
- [ ] P05.50 Validation
- [ ] P05.51 Custom validators

## W21 · HTTP and auth

Keep resource authorization in Spring even when controls are hidden.

**Practice** — Inject HttpClient through a patient gateway. Scope an interceptor to the API, handle expiry and clear cached state on logout.

**Ready when** — A forbidden response stays forbidden. No retry loop or leaked headers.

- [ ] P05.52 HttpClient
- [ ] P05.53 HTTP interceptors
- [ ] P05.54 Error handling
- [ ] P05.55 Authentication integration
- [ ] P05.56 State management

## W22 · Change detection

Input references, handled events and explicit notifications can all matter.

**Practice** — Test an OnPush row with mutation then immutable replacement. Profile filtering 500 rows.

**Ready when** — Show which update reached the view and compare render counts.

- [ ] P05.57 Angular application testing
- [ ] P05.58 Change detection
- [ ] P05.59 OnPush
- [ ] P05.60 Performance optimization
