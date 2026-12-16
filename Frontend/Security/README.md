# Trace identity from browser to Spring

1. Draw login and logout in DevTools using synthetic users. With a server session, keep the identifier in a Secure, HttpOnly cookie with a deliberate SameSite policy. Invalidate it server-side and clear client data on logout. HttpOnly prevents script reads but malicious scripts can still issue requests.
2. For cookie-authenticated mutations use Spring Security CSRF protection and the corresponding token exchange. SameSite helps but does not cover every deployment. Distinguish a cross-site request from an untrusted script running in the origin.
3. For bearer flows explain who issues the token, validates signature, issuer, audience and expiration, and manages renewal. A signed JWT payload can be read. Avoid session identifiers in web storage. Limit renewal to one coordinated attempt and avoid blindly replaying writes.
4. Keep redirects and hidden controls for usability. Enforce role and patient-level permissions on every server entry point. Test a direct request as another account. Return 401 for missing identity and 403 for insufficient authority where disclosure is appropriate.
5. Prefer same origin. If separate origins are required, explicitly allow trusted origins, methods and headers. Test OPTIONS and the actual response. Credentialed browser requests require explicit origin handling. CORS cannot authorize arbitrary callers.
6. Render untrusted names through text bindings. Avoid raw HTML sinks and sanitizer bypasses. Never put secrets in public build variables, browser logs, analytics or recorded test traces.

Review [Spring CSRF](https://docs.spring.io/spring-security/reference/servlet/exploits/csrf.html), [OWASP browser storage](https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html) and [CSRF defenses](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html).
