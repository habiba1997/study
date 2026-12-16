# React Hooks and state management

[Phase 11 course](../Courses-To-Take-First.md) · [Reading](https://redux.js.org/tutorials/essentials/part-1-overview-concepts) · [Project](../Hands-On/README.md)

## W35 · Hook selection

Measure before memoizing. Layout effects can delay paint.

**Practice** — Extract a search hook. Use a ref for focus, a reducer for form transitions and context for role.

**Ready when** — Two consumers have independent local state. Explain why hook order matters.

- [ ] P11.01 useState
- [ ] P11.02 useEffect
- [ ] P11.03 useContext
- [ ] P11.04 useReducer
- [ ] P11.05 useRef
- [ ] P11.06 useMemo
- [ ] P11.07 useCallback
- [ ] P11.08 useLayoutEffect
- [ ] P11.09 Custom hooks
- [ ] P11.10 Rules of hooks

## W36 · Effects and identity

Dependencies follow reactive reads. Derive filtered rows during render.

**Practice** — Create a stale timer and an effect loop in a sandbox, then fix both. Compare a memoized row with unstable callbacks.

**Ready when** — Repeated mounting leaves one timer and current data.

- [ ] P11.11 Dependency arrays
- [ ] P11.12 Effect cleanup
- [ ] P11.13 Stale closures
- [ ] P11.14 Infinite rendering loops
- [ ] P11.15 React.memo
- [ ] P11.16 Context API

## W37 · Redux flow

Reducers compute next state. Middleware can run effects before dispatching results.

**Practice** — Trace the university store. Rebuild a small shared draft with a Toolkit slice, selector and thunk.

**Ready when** — Replay actions and explain where asynchronous work occurs.

- [ ] P11.17 Redux
- [ ] P11.18 Redux Toolkit
- [ ] P11.19 Actions
- [ ] P11.20 Reducers
- [ ] P11.21 Store
- [ ] P11.22 Dispatch
- [ ] P11.23 Selectors
- [ ] P11.24 Middleware
- [ ] P11.25 Redux Thunk

## W38 · Remote state

Remote freshness differs from UI ownership. Avoid duplicating the cache in Redux.

**Practice** — Cache pages by query and role with TanStack Query. Simulate a rejected optimistic edit and disconnect a socket.

**Ready when** — Rollback preserves unrelated edits and logout clears private data.

- [ ] P11.26 Server state vs client state
- [ ] P11.27 TanStack Query
- [ ] P11.28 Optimistic updates
- [ ] P11.29 When state management libraries are necessary
- [ ] P11.30 Axios interceptors and WebSocket cleanup

## Choose the smallest owner

Keep typing local. Lift selection to the nearest common owner. Put shareable filters in the URL. Context distributes values through a subtree. A reducer describes transitions. A ref persists without triggering a render. useMemo caches a calculation and useCallback caches a function identity. Neither fixes an incorrect dependency list.

Redux dispatch sends actions through middleware to reducers. Selectors read the resulting store. Thunks can perform asynchronous work. Toolkit slices use Immer drafts so mutation-looking updates produce immutable results. For Spring data with expiry, retries and background refresh, compare a query cache before adding global slices. During an optimistic edit record the previous value, reconcile conflicts and ensure an older rollback cannot erase a newer successful change.
