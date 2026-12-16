# Testing, security and production engineering

[Phase 15 course](../Courses-To-Take-First.md) · [Reading](https://playwright.dev/docs/intro) · [Project](../Hands-On/README.md)

## W47 · Test pyramid

Assert observable behavior. Control responses and clocks separately.

**Practice** — Write one validator test, a mocked request race, a form integration test and a Playwright booking journey.

**Ready when** — Make each fail intentionally then restore it without sleeps.

- [ ] P15.01 Unit testing
- [ ] P15.02 Integration testing
- [ ] P15.03 End-to-end testing
- [ ] P15.04 Angular TestBed
- [ ] P15.05 Jasmine and Karma in older Angular projects
- [ ] P15.06 Current Angular testing tools
- [ ] P15.07 Jest
- [ ] P15.08 Vitest
- [ ] P15.09 React Testing Library
- [ ] P15.10 Playwright
- [ ] P15.11 Mocking HTTP calls
- [ ] P15.12 Testing asynchronous behavior
- [ ] P15.13 Testing forms
- [ ] P15.14 Test harnesses

## W48 · Accessibility and security

CORS governs browser access to responses. Cookie-backed writes need CSRF protection.

**Practice** — Trace login, expiry, denial and logout. Test keyboard order, unsafe text rendering and allowed origins with fixtures.

**Ready when** — Show server rejection, escaped output and accessible error recovery.

- [ ] P15.15 Debugging frontend applications
- [ ] P15.16 Network debugging
- [ ] P15.17 Performance profiling
- [ ] P15.18 Accessibility fundamentals
- [ ] P15.19 Authentication flows
- [ ] P15.20 Secure token handling
- [ ] P15.21 XSS prevention
- [ ] P15.22 CSRF prevention
- [ ] P15.23 CORS configuration

## W49 · Operations

Measure network and CPU separately. Never record patient payloads.

**Practice** — Build a CI preview, profile search and capture a sanitized exception with a correlation ID. Simulate rollback.

**Ready when** — Find a slow API versus slow rendering and explain release recovery.

- [ ] P15.24 Frontend logging and monitoring
- [ ] P15.25 CI/CD for frontend applications
- [ ] P15.26 Refresh token expiry and retry bounds
