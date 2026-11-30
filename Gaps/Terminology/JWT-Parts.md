# JWT parts and validation terms — terminology gap

_Last reviewed: 2026-11-30_

## Recall status

- Habiba knew the header and the general idea of a trusted secret but called the other parts "content" and "secret ID." Explicit terms to recall: **header, payload, signature** (`header.payload.signature`).
- In the forged-role scenario, Habiba correctly predicted verification would fail, but used "decode/unhash with a secret" where **verify the signature** is the accurate phrase.
- A signed, unencrypted JWT's payload can be decoded by anyone. Reading it does not prove it came from a trusted issuer.
- The signature is verified with a trusted key. HMAC uses a shared secret; asymmetric signing is verified with a public key. Restrict accepted algorithms.
- A valid signature is necessary but does not alone establish that the token is usable by this API. Check relevant claims such as `exp` (expiry), `nbf` (not before), `iss` (expected issuer), and `aud` (intended recipient/API). Then authorize the action using trusted claims or current application policy.
- A user DB lookup is application-specific; token validation does not universally require one.

## Tiny recall prompts (ask one at a time, between other topics)

1. Name the three parts of a typical signed JWT, in order.
2. What is the middle part called?
3. Is the third part a secret or a signature?
4. Can you decode the payload without a key? Does that make it trustworthy?
5. Which claim says which API the token is intended for?
6. Which verb describes checking the cryptographic signature: decode or verify?

## Concept check for later

A user changes `"role":"USER"` to `"role":"ADMIN"` without the signing key. The original signature no longer matches the changed header/payload; a correctly configured backend rejects the token. Re-encoding is not re-signing.

## 2026-10-15 interview observation

Habiba correctly recognized that changing a role invalidates a signed token. She said the signature is hidden and described verification as decoding with the secret. Correction to recall: **header, payload, and signature are all visible** in a compact signed JWT; the HMAC secret or asymmetric private signing key is not. Decode for reading; **verify** the signature for trust. An asymmetric verifier may use a public key. `nbf` means **not before** (she said “NPF”); `aud` identifies the intended recipient/API. Ask these again after other topics. Her expressed uncertainty about unfamiliar claims was appropriate; do not treat it as a confidence failure.


## 2026-11-30: cookie, token, JWT and opaque session token

Small conceptual gap, explicitly requested. Habiba correctly suggested that an opaque session token can identify a stored session associated with a user. The distinction to clarify is **transport versus token format**. Understanding remains to be checked independently; this is not a confidence issue.

| Term | Short meaning |
| --- | --- |
| Token | A general name for a value used as evidence of identity, permission or session membership. JWTs and opaque session tokens are examples. |
| Cookie | Browser-managed storage and an HTTP transport mechanism. The browser sends eligible cookies in the Cookie header. A cookie can contain either a JWT or an opaque session token. |
| JWT | A token format containing claims, such as subject/user ID and expiry. A typical signed JWT is verified using its signature and required claims. Its payload is readable unless separately encrypted. |
| Opaque session token | A random value with no meaningful user claims for the client to decode. The server looks it up, commonly by hashing it first, to find the session and associated user. |

Example: `Set-Cookie: session=random-value; HttpOnly; Secure; SameSite=Lax; Path=/` makes the browser store a cookie. A later request includes `Cookie: session=random-value`. The server hashes the value, finds the session, checks expiry/revocation and the current user status, then authorizes the request.

If the cookie instead contains a JWT, cookie transport is unchanged; token validation changes. A JWT can also travel in `Authorization: Bearer ...`. A session token describes a purpose, not necessarily a format: some systems use JWTs for sessions.

JWT validation does not universally require a database lookup, but applications may still consult current account/session state. Opaque sessions usually require a server-side lookup and make central revocation straightforward. Neither approach is automatically more secure; implementation and requirements matter.

### Recall later

1. Can a JWT be stored in a cookie? Why?
2. Is an opaque token decoded to obtain a user ID, or looked up?
3. What does HttpOnly prevent, and does it stop the browser sending the cookie? (It prevents JavaScript access, not browser transmission.)
4. Does reading a JWT payload prove its signature is valid?
