# TypeScript

[Phase 3 course](../Courses-To-Take-First.md) · [Reading](https://www.typescriptlang.org/docs/handbook/intro.html) · [Project](../Hands-On/README.md)

## W11 · Types and erasure

TypeScript checks JavaScript before execution. A Java DTO class can exist at runtime. A TS interface disappears.

**Practice** — Port the list to strict TypeScript. Compare inferred locals, an interface DTO, a type alias and a class with private state.

**Ready when** — Inspect emitted JS and explain which checks disappeared.

- [ ] P03.01 TypeScript vs JavaScript
- [ ] P03.02 TypeScript vs Java
- [ ] P03.03 Static vs dynamic typing
- [ ] P03.04 Compilation and transpilation
- [ ] P03.05 Type inference
- [ ] P03.06 Type annotations
- [ ] P03.07 Interfaces
- [ ] P03.08 Type aliases
- [ ] P03.09 Classes
- [ ] P03.10 Access modifiers

## W12 · Narrowing and generic pages

Shape determines most compatibility. An intersection requires both contracts. An enum may emit runtime code.

**Practice** — Model Page<T> and loading, success and failure as a discriminated union. Reject a malformed unknown body.

**Ready when** — Adding a variant breaks exhaustive handling until addressed.

- [ ] P03.11 Generics
- [ ] P03.12 Enums
- [ ] P03.13 Union and intersection types
- [ ] P03.14 Optional properties
- [ ] P03.15 Structural typing
- [ ] P03.16 Type narrowing
- [ ] P03.17 Type guards
- [ ] P03.18 any vs unknown vs never

## W13 · Compiler and injection

Annotations alone never validate network data. Decorator semantics depend on compiler mode.

**Practice** — Build an edit payload with Pick and Partial. Toggle strictNullChecks in a sandbox. Trace a decorator and inject a fake gateway.

**Ready when** — Reject bad JSON at runtime and explain how a provider token is resolved.

- [ ] P03.19 Utility types
- [ ] P03.20 Decorators
- [ ] P03.21 Dependency injection
- [ ] P03.22 tsconfig.json
- [ ] P03.23 Runtime vs compile-time validation

## Start with the boundary

TypeScript is JavaScript with a static type system. It catches inconsistent assumptions during development and improves refactoring. The browser executes emitted JavaScript. A transpiler may remove types without checking them, so include a separate type-check step.

~~~ts
interface Patient { id: string }
type Result<T> = { kind: "ok", value: T } | { kind: "failed", reason: string }
~~~

A value with a compatible id can satisfy Patient without declaring implements. Java usually requires a named subtype relationship. A type alias can name a union. A generic preserves the relationship between the success case and its payload. Narrow by kind before reading value. Treat network input as unknown until inspected. any opts out of checking. never represents an unreachable case. Neither a type assertion nor a Java-style cast analogy validates JSON.

Use Partial for a patch shape and Pick to allow only editable keys. The server must still reject protected fields. A TS interface cannot itself be an Angular runtime injection token because it is erased. Use a class or explicit token.
