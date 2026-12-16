# JavaScript fundamentals

[Phase 2 course](../Courses-To-Take-First.md) · [Reading](https://javascript.info) · [Project](../Hands-On/README.md)

## W05 · Values and equality

JavaScript passes values. A copied object reference still identifies the same object.

**Practice** — Predict and run comparisons involving zero, empty text, missing age and null. Alias a patient, then mutate it.

**Ready when** — Preserve age zero and distinguish absent from explicitly cleared.

- [ ] P02.01 What JavaScript is
- [ ] P02.02 JavaScript runtime
- [ ] P02.03 JavaScript vs Java
- [ ] P02.04 Variables and data types
- [ ] P02.05 var, let and const
- [ ] P02.06 Primitive vs reference values
- [ ] P02.07 Mutable vs immutable values
- [ ] P02.08 Type coercion
- [ ] P02.09 == vs ===
- [ ] P02.10 Truthy and falsy values
- [ ] P02.11 null vs undefined

## W06 · Scope and functions

Lookup follows lexical nesting. A closure retains access to bindings. Ordinary method this depends on invocation.

**Practice** — Build a counter factory for each patient row. Detach a method and repeat with an arrow. Shadow a let binding.

**Ready when** — Two counters remain independent. Explain a ReferenceError before initialization.

- [ ] P02.12 Scope
- [ ] P02.13 Hoisting
- [ ] P02.14 Closures
- [ ] P02.15 Functions
- [ ] P02.16 Arrow functions
- [ ] P02.17 The this keyword

## W07 · Collections and prototypes

Class methods typically live on the prototype. Use rest to collect arguments.

**Practice** — Group appointments by doctor, extract available slots and total durations. Inspect an inherited class method.

**Ready when** — Explain which operations return arrays and which stop early or only perform effects.

- [ ] P02.18 Objects and arrays
- [ ] P02.19 Prototypes and inheritance
- [ ] P02.20 Classes
- [ ] P02.21 Destructuring
- [ ] P02.22 Spread and rest operators
- [ ] P02.23 Callbacks
- [ ] P02.24 Higher-order functions
- [ ] P02.25 map, filter, reduce, find and forEach

## W08 · Modules and copying

Spread copies one level. Optional chaining short-circuits on nullish receivers.

**Practice** — Export a pure booking update. Change one nested slot, deliberately throw on unknown ID and handle it at the boundary.

**Ready when** — Old slot stays intact and untouched rows keep identity.

- [ ] P02.26 Shallow vs deep copying
- [ ] P02.27 Optional chaining
- [ ] P02.28 Nullish coalescing
- [ ] P02.29 ES6 and later features
- [ ] P02.30 Modules, imports and exports
- [ ] P02.31 Error handling

## W09 · Event loop and fetch

A fulfilled fetch can carry an HTTP error. Check response.ok.

**Practice** — Log a synchronous marker, a timer and a resolved promise. Fetch two patients with reversed latency and an HTTP 404.

**Ready when** — Predict log order. Only the latest ID appears and a 404 reaches the error view.

- [ ] P02.32 Event loop
- [ ] P02.33 Call stack
- [ ] P02.34 Microtasks and macrotasks
- [ ] P02.35 Promises
- [ ] P02.36 Async and await
- [ ] P02.37 Fetch API
- [ ] P02.38 Asynchronous execution

## W10 · Lifetimes and rate limits

Remove the same listener reference and release timers. Reachable objects survive collection.

**Practice** — Debounce typing, throttle scroll and mount the list ten times. Trace closure captures in a heap snapshot.

**Ready when** — One settled query and one active listener remain. Explain the temporal dead zone.

- [ ] P02.39 Debouncing and throttling
- [ ] P02.40 Memory management and common memory leaks
- [ ] P02.41 Execution context and Environment Record
- [ ] P02.42 Temporal dead zone and shadowing
- [ ] P02.43 Web APIs and garbage collection

## From Java to browser execution

JavaScript is dynamically typed. A browser supplies the DOM, network and timers around its engine. A callback runs on a stack. When a task finishes, queued microtasks drain before the next task. A timer delay is a minimum. Rendering opportunities depend on browser scheduling.

~~~js
console.log("start")
setTimeout(() => console.log("timer"), 0)
Promise.resolve().then(() => console.log("promise"))
console.log("end")
~~~

Read as start, end, promise, timer. An await yields the current async function and its continuation runs as a promise job. It does not create a Java worker thread.

- var is function-scoped in functions and initialized to undefined before its declaration executes. let and const are block-scoped with an inaccessible period before initialization. const prevents reassignment of a binding, not mutation of an object.
- Strict equality avoids coercion. Arrays and objects compare by identity. Empty arrays are truthy. A nullish fallback preserves zero and false. Map transforms, filter selects, find stops at a match, reduce accumulates and forEach discards callback results.
- Ordinary functions receive this according to invocation. Arrows capture it lexically. A closure can retain a mutable binding after its creating function returns. Compare the [cheat sheet corrections](../../frontend-cheatsheet.md) before explaining these aloud.
