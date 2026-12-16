# React fundamentals

[Phase 10 course](../Courses-To-Take-First.md) · [Reading](https://react.dev/learn) · [Project](../Hands-On/README.md)

## W32 · Rendering and identity

Keys identify siblings. Changing the key can reset local state.

**Practice** — Port the Angular row to JSX. Sort and remove records while one row is edited.

**Ready when** — Draft stays with patient ID. Explain reconciliation versus browser layout.

- [ ] P10.01 What React is
- [ ] P10.02 React vs Angular
- [ ] P10.03 JSX
- [ ] P10.04 Virtual DOM
- [ ] P10.05 Reconciliation
- [ ] P10.06 Components
- [ ] P10.07 Functional vs class components
- [ ] P10.08 Props
- [ ] P10.09 State
- [ ] P10.10 Component composition
- [ ] P10.11 Conditional rendering
- [ ] P10.12 Lists and keys

## W33 · Form ownership

A render observes fixed state values. Avoid modifying previous state.

**Practice** — Lift selection into the parent. Compare controlled search with an uncontrolled file field and queue three increments.

**Ready when** — Explain render snapshots and show how updater functions compose.

- [ ] P10.13 Event handling
- [ ] P10.14 Controlled vs uncontrolled components
- [ ] P10.15 Forms
- [ ] P10.16 Lifting state up
- [ ] P10.17 Prop drilling
- [ ] P10.18 Component lifecycle
- [ ] P10.19 Immutability
- [ ] P10.20 Rendering and re-rendering
- [ ] P10.21 State batching

## W34 · Navigation and failure

Boundaries catch descendant rendering failures. Handle request errors separately.

**Practice** — Add a details route, modal portal, loading view and render error boundary. Simulate a rejected request.

**Ready when** — Retry works and the keyboard returns to the opener.

- [ ] P10.22 Error boundaries
- [ ] P10.23 Fragments
- [ ] P10.24 Portals
- [ ] P10.25 React Router
- [ ] P10.26 API integration
- [ ] P10.27 Loading and error handling
- [ ] P10.28 Performance optimization

## Rendering from a snapshot

React is a library for describing UI from props and state. JSX expresses element descriptions. Rendering calculates the next tree. Reconciliation compares types, positions and keys. Commit applies required host changes. Browser layout and paint are separate costs. There is no blanket speed guarantee over direct DOM work.

Class components use instance lifecycle methods. Functions use hooks and close over values from a particular render. Call ordinary hooks at the top level of components or custom hooks. Effects synchronize external systems. Return cleanup for listeners, timers and pending work. A stale closure reads an older render even when the screen shows newer state. Use an event handler for a user-triggered booking, not an effect watching a submitted flag.
