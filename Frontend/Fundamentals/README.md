# Web fundamentals

[Phase 1 course](../Courses-To-Take-First.md) · [Reading](https://developer.mozilla.org/en-US/docs/Learn_web_development) · [Project](../Hands-On/README.md)

## W01 · Navigation and semantics

Use a button for actions and a link for navigation.

**Practice** — Trace GET /patients from address bar through DNS, TLS, HTTP and HTML parsing. Mark up a heading, search form and table with a caption.

**Ready when** — A keyboard user can reach a labelled search field and submit it.

- [ ] P01.01 How browsers work
- [ ] P01.02 Client-server communication
- [ ] P01.03 HTML fundamentals
- [ ] P01.04 Semantic HTML

## W02 · Cascade and layout

Flex distributes along one axis. Grid aligns tracks across rows and columns.

**Practice** — Build the patient grid at 320 and 1280 pixels. Break it with a long name, then fix overflow.

**Ready when** — Show the winning selector and measured box in DevTools.

- [ ] P01.05 CSS fundamentals
- [ ] P01.06 CSS selectors and specificity
- [ ] P01.07 Box model
- [ ] P01.08 Flexbox
- [ ] P01.09 CSS Grid
- [ ] P01.10 Responsive design

## W03 · DOM and storage

The DOM is a live tree. Interleaving layout reads and writes can force repeated layout.

**Practice** — Render three synthetic names as text, toggle a filter and persist only a display preference. Compare refresh, a fresh tab and reopening.

**Ready when** — Trace style, layout, paint and compositing. Explain each surviving value.

- [ ] P01.11 DOM
- [ ] P01.12 DOM manipulation
- [ ] P01.13 Browser rendering
- [ ] P01.14 Browser storage
- [ ] P01.15 Cookies
- [ ] P01.16 Local storage vs session storage

## W04 · HTTP and identity

JWT describes a token format. Sessions describe how identity is maintained.

**Practice** — Inspect a JSON response, preflight and failed login against a mock API. Draw cookie and bearer flows.

**Ready when** — Distinguish 401, 403 and a browser CORS block. Restore focus after an error.

- [ ] P01.17 HTTP requests and responses
- [ ] P01.18 REST API integration
- [ ] P01.19 JSON
- [ ] P01.20 CORS
- [ ] P01.21 Browser security fundamentals
- [ ] P01.22 Authentication and authorization
- [ ] P01.23 JWT and session-based authentication
- [ ] P01.24 Keyboard focus and accessible names

## Browser model

A browser requests a resource, parses HTML into the DOM and CSS into style rules. It computes styles and geometry, paints visible content and composites layers. JavaScript can change the tree while loading. Inspect the Network waterfall before blaming rendering. A long API wait and expensive layout require different fixes.

A semantic button communicates its role and supports keyboard interaction. A label names a field. CSS starts with the cascade. For competing normal rules in the same origin and layer, compare specificity, then source order for ties. Under content-box, padding and borders add width. Under border-box they are included. Use Flexbox for a toolbar and Grid for aligned appointment tracks.

Cookies matching request policy can travel automatically. localStorage is shared by origin and usually persists. sessionStorage is scoped to an origin and tab session. Both are synchronous script-readable stores. Use harmless preferences in the lab. See [identity and storage](../Security/README.md).
