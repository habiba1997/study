# Next.js

[Phase 13 course](../Courses-To-Take-First.md) · [Reading](https://nextjs.org/learn/dashboard-app) · [Project](../Hands-On/README.md)

## W41 · Routing and boundaries

A client boundary enables interaction and may still contribute initial server HTML.

**Practice** — Map a Pages route to app/patients/[id]/page.tsx. Place search in a client child under a shared layout.

**Ready when** — Direct navigation works. Explain why Next supplies routing and server orchestration around React.

- [ ] P13.01 Next.js vs React
- [ ] P13.02 Next.js vs Angular
- [ ] P13.03 Framework vs library
- [ ] P13.04 Application structure
- [ ] P13.05 File-based routing
- [ ] P13.06 Pages Router
- [ ] P13.07 App Router
- [ ] P13.08 Layouts
- [ ] P13.09 Dynamic routes
- [ ] P13.10 Nested routes
- [ ] P13.11 Client Components
- [ ] P13.12 Server Components

## W42 · Rendering choices

Hydration attaches behavior. Streaming changes when chunks arrive.

**Practice** — Serve public clinic information statically and private details dynamically. Stream slow sections behind Suspense.

**Ready when** — Compare view source, network waterfall and interactive DOM.

- [ ] P13.13 Server-side rendering
- [ ] P13.14 Client-side rendering
- [ ] P13.15 Static site generation
- [ ] P13.16 Incremental static regeneration
- [ ] P13.17 Hydration
- [ ] P13.18 Streaming
- [ ] P13.19 Suspense

## W43 · Fetch and invalidation

Cache shared reference data explicitly. Revalidate the affected path or tag.

**Practice** — Call Spring from the server. Compare a route handler with a form action and refresh availability after booking.

**Ready when** — A second account sees no cached private response. Availability reflects the commit.

- [ ] P13.20 Data fetching
- [ ] P13.21 Caching
- [ ] P13.22 Cache invalidation
- [ ] P13.23 Revalidation
- [ ] P13.24 API routes
- [ ] P13.25 Route handlers
- [ ] P13.26 Server Actions

## W44 · Deployment and migration

Request interception is an early filter. Protect data at the point of access.

**Practice** — Review a Next 14 route against migration notes. Add metadata to a public page, size images and inspect client bundles.

**Ready when** — No server secret in client output. A direct API call still enforces access.

- [ ] P13.27 Middleware and current equivalents
- [ ] P13.28 Authentication
- [ ] P13.29 Environment variables
- [ ] P13.30 SEO
- [ ] P13.31 Image optimization
- [ ] P13.32 Performance
- [ ] P13.33 Deployment
- [ ] P13.34 Integration with Spring Boot backends
- [ ] P13.35 Next.js version differences, particularly from my previous Next.js 14 experience
