# Courses to Take First

Follow phase numbers in order. For a backend-heavy interview prioritize P1–7 and P10–15. Keep P8–9 short unless mobile work is in scope. Begin with the short video where listed, then use the selected sections in the matching row. Skip the rest of each catalog. Rebuild one example without copying before moving on.

## Gapilytics crash courses

These are full video selections. Times come from the recommendation metadata rounded to the nearest second. The instructor column identifies the publishing channel. Use older videos for concepts and the guides below for syntax and defaults.

Priority | Course and direct URL | Provider | Instructor | Runtime | Cost | Focus | Prerequisite | Why first
---|---|---|---|---|---|---|---|---
P1 | [FULL HTML & CSS Course - All you need in 20 min.](https://www.youtube.com/watch?v=jw6venGZB6w) | YouTube | Max Rohowsky | 18:39 | Free | Markup and styling | Browser | Start a plain page
P2 | [JavaScript ES6 Crash Course - Intro](https://www.youtube.com/watch?v=WQTOI8VXpt8) | YouTube | CS Samurai | 5:40 | Free | ES6 introduction | P1 | Orient before the language exercises
P3 | [TypeScript Crash Course 2027: Everything You Need To Know](https://www.youtube.com/watch?v=NNS4a9_nY44) | YouTube | Traversy Media | 21:56 | Free | TypeScript basics | P2 | Spot differences from Java
P4 | [Learn Vite with Evan You](https://www.youtube.com/watch?v=DkGV5F4XnfQ) | YouTube | Evan You via Adam Jahr | 13:35 | Free | Vite tooling | P3 | Explain why a dev server is needed
P5 | [Angular Crash Course in 10 Minutes (Angular 22 + Real App)](https://www.youtube.com/watch?v=5raXUVFGawQ) | YouTube | CheatCoders | 10:16 | Free | Modern Angular app | P4 | Preview components before comparing legacy code
P6 | [RxJS Quick Start with Practical Examples](https://www.youtube.com/watch?v=2LCo926NFLI) | YouTube | Fireship | 15:33 | Free | Observable examples | P5 | Visualize emissions before memorizing operators
P7 | [Why Angular Signals? Write Your First Signal](https://www.youtube.com/watch?v=KtEWoFElU9k) | YouTube | Angular University | 14:25 | Free | Signal basics | P6 | Derive a filtered view before adding effects
P8 | [How to create your first mobile app using Ionic Angular](https://www.youtube.com/watch?v=whnA4Eod3xo) | YouTube | Code Swag | 19:44 | Free | Ionic Angular setup | P5 | Identify the mobile shell in the old project
P10 | [React Explained in 8 Minutes](https://www.youtube.com/watch?v=V1PxgjIhTw0) | YouTube | Coding2GO | 8:01 | Free | React overview | P4 | Compare the UI model to Angular
P11 | [React Hooks Crash Course](https://www.youtube.com/watch?v=UWrSMWI8wbQ) | YouTube | Coding With Adam | 13:02 | Free | React hooks | P10 | Identify local state before adding Redux
P13 | [Next.js App Router: Routing, Data Fetching, Caching](https://www.youtube.com/watch?v=gSSsZReIFRk) | YouTube | Vercel | 14:32 | Free | Routing, data and caching | P12 | Relate server rendering to backend calls
P14 | [Blazor, React, Next.js, Vue, or Angular? Which Web Framework to Choose in 2026?](https://www.youtube.com/watch?v=XX0z3pK2HV4) | YouTube | Gavin Lon | 15:48 | Free | Framework selection | P13 | Challenge the trade-offs against your three patient screens
P15 | [Playwright Crash Course ⚡ Build Your First Automation Test in 5 Minutes](https://www.youtube.com/watch?v=kj64y-Vg-u4) | YouTube | Snippet Coder | 5:15 | Free | First automation test | A runnable UI | Start a browser test before extending it

## Primary study track

One independently selected tutorial, guide or lab per phase. Hours are reading and guided study budgets for excerpts, including the short video where listed. They are part of the weekly schedule. Exercises and interviews need additional time. For written guides the instructor is the author or editorial team.

Priority | Course and direct URL | Provider | Instructor | Budget | Cost | Sections | Prerequisite | Why selected
---|---|---|---|---|---|---|---|---
P1 | [Core learning modules](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core) | MDN | MDN contributors | 3 h | Free | Structuring content with HTML, CSS styling basics, CSS layout, Accessibility | Browser | Build an accessible patient list before introducing components
P2 | [The Modern JavaScript Tutorial](https://javascript.info/) | javascript.info | Ilya Kantor and contributors | 5 h | Free | Part 1 §§2, 4–6, 8–11, 13. Part 2 DOM, events. Part 3 Fetch and browser storage | P1 | Predict the execution order before running the examples
P3 | [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html) | Microsoft | TypeScript team | 3 h | Free | The Basics, Everyday Types, Narrowing, More on Functions, Object Types, Generics | P2 | Model a booking response and validate untrusted JSON
P4 | [Getting Started](https://vite.dev/guide/) | Vite | Vite team | 1 h | Free | Overview, Scaffolding Your First Vite Project, npm scripts | P3 | Trace source to browser and compare the dev server with a production build
P5 | [Your first Angular app](https://angular.dev/tutorials/first-app) | Angular | Angular team | 3 h | Free | Housing list, inputs, routes, forms and HTTP. Pair with [HttpClient](https://angular.dev/guide/http) | P4 | Translate housing filters to patient search. Read the old NgModule setup separately
P6 | [RxJS Guide](https://rxjs.dev/guide/overview) | RxJS | RxJS contributors | 2 h | Free | Observable, Observer, Subscription, Subject, [Operators](https://rxjs.dev/guide/operators) | P5 | Test competing searches and explain why a stale result disappeared
P7 | [Learn Angular](https://angular.dev/tutorials/learn-angular) | Angular | Angular team | 2 h | Free | Control flow, deferrable views and dependency injection. Then [Signals](https://angular.dev/guide/signals) including computed signals | P6 | Modernize a single screen and explain derived state versus streams
P8 | [Build Your First Ionic Mobile App with Angular](https://ionicframework.com/docs/angular/your-first-app) | Ionic | Ionic team | 1 h | Free | Create an App, Photo Gallery and [Ionic Page Events](https://ionicframework.com/docs/angular/lifecycle). Stop before device setup | P5 | Recover WebView, navigation and camera vocabulary without specializing in mobile
P9 | [Doctor app walkthrough](../Angular-React-Interview-Plan.md) | Study repository | Self-guided lab | 2 h | Free | Doctor app walkthrough and Ten study sessions, selected traces only | P6 and P8 | Reconstruct login and appointment flows from evidence
P10 | [Quick Start](https://react.dev/learn) | React | React team | 2 h | Free | Components through sharing data, then [Managing State](https://react.dev/learn/managing-state) | P4 | Port list rendering and selection while retaining the API contract
P11 | [Redux Essentials](https://redux.js.org/tutorials/essentials/part-1-overview-concepts) | Redux | Redux maintainers | 3 h | Free | Start with React [Escape Hatches](https://react.dev/learn/escape-hatches), refs and effects. Then Essentials parts 1–3, 5 and 7 | P10 | Separate component state, shared state and server cache
P12 | [React v19](https://react.dev/blog/2024/12/05/react-19) | React | React team | 1 h | Free | Actions, useOptimistic, forms, Server Components | P11 | Explain pending and failed writes before discussing framework support
P13 | [Learn Next.js, Dashboard App](https://nextjs.org/learn/dashboard-app) | Vercel | Next.js team | 4 h | Free | Layouts and Pages, Fetching Data, Streaming, Adding Search and Pagination, Mutating Data, Handling Errors, Adding Authentication. See [server and client boundaries](https://nextjs.org/docs/app/getting-started/server-and-client-components) | P12 | Use Spring endpoints for the parallel exercise. Skip hosted database setup
P14 | [Framework main features](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries/Main_features) | MDN | MDN contributors | 1 h | Free | Components, data binding, routing. Contrast [server and client rendering](https://nextjs.org/docs/app/getting-started/server-and-client-components) | P13 | Defend a framework choice for a public directory versus an internal portal
P15 | [Playwright Installation](https://playwright.dev/docs/intro) | Playwright | Playwright team | 2 h | Free | Running the Example Test, HTML Test Reports, UI Mode. Add [Angular testing](https://angular.dev/guide/testing) and [MDN security](https://developer.mozilla.org/en-US/docs/Web/Security) | A runnable UI | Reproduce a failed booking and inspect the network before fixing it

## Selection record

The local Learning Service ran the same LangGraph generation function used by recommendation search and learning-path gaps. I supplied English beginner crash-course searches with a Java full-stack interview goal and no cached candidates. I skipped plan creation, saved results and user assessments. The active MCP catalog included YouTube, Udemy, articles and internal documents. Provider workers discover tools, validate calls and ground links in tool output. The graph filters and deduplicates candidates, then maps model-ranked indexes back to the original URLs.

I screened results for short public lessons, checked selected videos against YouTube metadata and opened the independent guides. Metadata confirms a listing, not playback in every region. I excluded enrollment links, inaccessible results and redundant playlists. The graph did not determine prerequisites or validate technical accuracy. The doctor lab is repository-specific. No source code was included in the queries.

The initial JavaScript request failed during generation and the broad React search yielded no retained public pick. More specific searches for ES6 and React JS fundamentals succeeded. For P12, the React 19 search offered an untimed playlist and enrollment links. Use the official guide instead. For P9, the existing study walkthrough is the primary source. P11 uses the Hooks video followed by Redux Essentials to avoid duplicating store setup.

The 35 guided hours cover selected sections only. For interview recall, revisit the [frontend cheat sheet](../frontend-cheatsheet.md) after P2 and P10. Explain the difference between a browser task and a microtask, then explain why reconciliation can still lead to real DOM updates.
