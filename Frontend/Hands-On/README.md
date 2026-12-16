# One appointment system, three clients

Build in a separate sandbox. Keep Spring Boot as the authority. Use synthetic records only. Start with fixture JSON and a delayed mock. Reuse the same endpoint contract and failure cases when connecting Spring. Limit styling to readable controls, clear focus and responsive layout. Each milestone builds on the previous one.

## Small contract

| Request | Success | Also simulate |
|---|---|---|
| POST /session, GET /me, DELETE /session | Establish a server session, return role, invalidate session | Expiry during submit |
| GET /patients?q=al&status=active&page=0&size=10 | items, page, total, stable name then ID order | Empty result, delayed old response, 500 |
| GET /patients/{id} | id, displayName, status | Unknown ID, forbidden patient |
| GET /doctors/{id}/slots?date=2027-05-02 | slotId, startsAt with offset, availability | Midnight crossing and stale availability |
| POST /appointments with patientId and slotId | 201 with booking ID | 400 field errors, 403 viewer, 409 occupied |

Seed 23 patients including two identical names, two doctors, one occupied slot, a viewer and a scheduler. Start same-origin via a development proxy. Use a server-managed session and [security checks](../Security/README.md). Add a database constraint for a single active booking per slot. A disabled button cannot resolve concurrent writes from two browsers.

## Delivery checkpoints

| Weeks | Requirement | Acceptance test | Hint |
|---|---|---|---|
| 1–4 | Accessible static list and search | Submit by keyboard, preserve a visible label, display long names on mobile | Inspect the accessibility tree before adding ARIA |
| 5–10 | Vanilla JS query, status and pagination | Filter on page 3 resets to page 1. The slow first response loses. Empty, error and loading are distinct | Separate request identity from query text. See [pagination](../../Gaps/Hands-On/Pagination-Manual-Practice.md) |
| 11–15 | Typed gateway and Spring fixture profile | Malformed payload fails at the boundary. A fresh build works from the lock | Reuse one error shape and one set of contract tests |
| 16–22 | Angular login, list, detail and booking | Deep link survives reload, invalid time is rejected and viewer cannot book directly | Keep filters in URL, transient fields in form, identity in a scoped service |
| 23–27 | Stream search and modernize a row | Fast typing settles to one request. Leaving ends work. A conflict refreshes slots and keeps the patient | Compare a cancelled read with a committed write |
| 28–31 | Source review only | Draw device permission denial and cached page re-entry without invoking a plugin | [Doctor case](../Graduation-Project-Review/README.md) |
| 32–40 | Deliver equivalent React client | Same contract and failures pass. Sort keeps row identity. Cleanup works after remount | Begin with local state. Try Redux for a cross-route draft and separately measure a query cache |
| 41–44 | Deliver Next.js client | Direct URL loads server data, client filter stays interactive, logout prevents stale details, booking updates availability | Forward only required identity to a trusted API. Keep patient results out of shared caches |
| 45–49 | Compare profiles and automate | Document one bottleneck with before and after traces. Run validator, race, role and duplicate-booking tests in CI | Use [existing Playwright practice](../../Gaps/Hands-On/Playwright-Practice.md) |
| 50–51 | Independent change | Add a cancelled status filter across clients without tutorial help. Demonstrate server enforcement and explain deployment impact | Start with one failing acceptance case |

## Review request after each milestone

Bring a small diff, a reproducible input, expected versus actual behavior and one decision you are unsure about. Ask for feedback on correctness, state ownership, failure recovery, test evidence and clarity of explanation. Try a correction before asking for a reference solution.
