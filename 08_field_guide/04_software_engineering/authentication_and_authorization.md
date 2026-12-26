# Authentication and authorisation

> Authentication answers "who are you?". Authorisation answers "what may you do?". Most serious mistakes come from doing the first and forgetting the second.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 30 minutes | [Backend services](backend_services.md), [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md), [Cryptography](../08_security/cryptography.md) | [BE305](../../03_majors/backend_engineering/year_3/BE305_authentication_authorization_and_backend/README.md), [SEC303](../../03_majors/cybersecurity_defense/year_3/SEC303_identity_and_access_management/README.md) |

## What it is and why it exists

A server receives requests from anyone on the internet. Before it shows a salary slip or moves money, it needs two answers.

- **Authentication** (often "authn"): proof of identity. A password, a code from an app, a fingerprint that unlocks a key.
- **Authorisation** ("authz"): a decision about one action on one thing. May this user read invoice 101?

HTTP has no memory, so there is a third job: remembering, on the next request, that authentication already happened. That is what **sessions** and **tokens** do.

The stakes are high. "Broken access control" is first in the OWASP Top 10 for 2025, a widely used list of web application risks.

## How it works

### Passwords

Never store passwords, and never store them encrypted, because whoever gets the key gets all of them. Store a **hash**: a one-way fingerprint. To check a login, hash what was typed and compare.

Two additions make this safe. A **salt** is a random value per password, so two people with the same password get different records. And the hash function must be **slow and memory hungry** on purpose, so that guessing billions of passwords against a stolen database is expensive. Fast functions such as SHA-256 alone are the wrong tool.

OWASP's current advice is Argon2id where available, with scrypt as an alternative. NIST's 2025 guidance (SP 800-63B-4) says:

- Require at least 15 characters when the password is the only factor, and at least 8 when another factor is also used.
- Allow at least 64 characters, including spaces, and let people paste from a password manager.
- Do not require mixes of symbols and capitals, and do not force regular changes. Change only after evidence of compromise.
- Reject passwords that appear in lists of common or leaked ones.
- Limit failed attempts.

### Sessions and tokens

With a **server session**, the server stores a record and gives the browser a random ID in a cookie. With a **signed token**, such as a **JWT** (JSON Web Token), the server puts the facts in the token and signs it. Any service holding the right key can check it without a database lookup.

For a session cookie, set `Secure` (HTTPS only), `HttpOnly` (scripts cannot read it) and `SameSite` (limits sending it from other sites). Issue a new session ID at login, and expire sessions on the server after idle time and after a total time.

The payload of a signed JWT is only encoded, not secret. Anyone holding the token can read it.

### Delegated access: OAuth and OpenID Connect

**OAuth** lets an application act on your behalf at another service without learning your password, for example a calendar tool reading your events. It issues an **access token** with a limited **scope** and lifetime.

OAuth is about permission, not identity. **OpenID Connect (OIDC)** adds a layer on top for login: an **ID token** that states who signed in, for which application and when.

The flow to use for web and mobile apps is **authorisation code with PKCE** (say "pixy"). The app makes a random secret, sends only its hash at the start, and reveals the secret when exchanging the code. A stolen code alone is then useless.

```mermaid
sequenceDiagram
    participant U as User in browser
    participant A as Your application
    participant I as Identity provider
    U->>A: click "Sign in"
    A-->>U: redirect with state, code_challenge
    U->>I: sign in and consent
    I-->>U: redirect back with a one-time code
    U->>A: code and state
    A->>A: state matches this browser session?
    A->>I: code plus code_verifier
    I->>I: hash of verifier equals challenge?
    I-->>A: ID token and access token
    A-->>U: your own session cookie
```

The security advice for OAuth 2.0 is RFC 9700 (January 2025). It says clients should not use the old **implicit** flow, forbids the flow where the application collects the user's password, and requires exact matching of redirect addresses. **OAuth 2.1** folds this advice into one document and makes PKCE required. As of December 2026 it is still an IETF draft, not a final standard.

### Passkeys

A **passkey** replaces the password with a key pair. The private key stays with the user's device or password manager. The server stores only the public key, so a leaked database contains nothing to log in with.

The browser standard is **WebAuthn**, and Level 3 became a W3C Recommendation in August 2026. Each passkey is bound to your site's domain, and the browser enforces that. A look-alike site cannot use it, which is why passkeys resist phishing.

```mermaid
sequenceDiagram
    participant S as Your server
    participant B as Browser
    participant K as Authenticator
    S->>B: random challenge and your domain
    B->>K: sign this, for this domain
    K->>K: user unlocks with fingerprint, face or PIN
    K-->>B: signature
    B-->>S: signature
    S->>S: verify with the stored public key
```

Use a well-tested library for WebAuthn and OAuth. Writing the protocol checks yourself is where the holes appear. Also design account recovery early: a weak recovery path cancels a strong login.

## Worked example

**Store a password with scrypt**, using the OWASP parameters.

```python
import base64, hashlib, hmac, os

N, R, P = 2**17, 8, 1                       # scrypt cost: about 128 MiB of memory per guess

def derive(password, salt, n, r, p):
    return hashlib.scrypt(password.encode(), salt=salt, n=n, r=r, p=p,
                          maxmem=256 * 1024 * 1024, dklen=32)

def hash_password(password):
    salt = os.urandom(16)                   # new random salt for every password
    key = derive(password, salt, N, R, P)
    b64 = lambda raw: base64.b64encode(raw).decode()
    return f"scrypt${N}${R}${P}${b64(salt)}${b64(key)}"

def check_password(password, stored):
    _, n, r, p, salt, key = stored.split("$")
    again = derive(password, base64.b64decode(salt), int(n), int(r), int(p))
    return hmac.compare_digest(again, base64.b64decode(key))

first = hash_password("monsoon-cycle-lantern")
second = hash_password("monsoon-cycle-lantern")

print("stored format starts with:", "$".join(first.split("$")[:4]))
print("same password, same record:", first == second)
print("right password:", check_password("monsoon-cycle-lantern", first))
print("wrong password:", check_password("monsoon-cycle-lantern2", first))
```

Output:

```text
stored format starts with: scrypt$131072$8$1
same password, same record: False
right password: True
wrong password: False
```

The cost values are stored with each record, so you can raise them later and re-hash at the next login.

**Check a signed token.** This shows what a verifier must test. In a real system use a maintained JWT library and configure these same checks.

```python
import base64, hashlib, hmac, json

SECRET = b"demo-secret-load-the-real-one-from-a-secret-store"

def b64(raw):
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

def unb64(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))

def sign(claims, header=None):
    header = header or {"alg": "HS256", "typ": "JWT"}
    message = b64(json.dumps(header).encode()) + "." + b64(json.dumps(claims).encode())
    return message + "." + b64(hmac.new(SECRET, message.encode(), hashlib.sha256).digest())

def verify(token, audience, now):
    try:
        head, body, signature = token.split(".")
        expected = hmac.new(SECRET, f"{head}.{body}".encode(), hashlib.sha256).digest()
        if not hmac.compare_digest(expected, unb64(signature)):
            return "rejected: bad signature"
        if json.loads(unb64(head)).get("alg") != "HS256":      # we choose the algorithm, not the token
            return "rejected: unexpected algorithm"
        claims = json.loads(unb64(body))
        if claims["aud"] != audience:
            return "rejected: meant for another service"
        if now >= claims["exp"]:
            return "rejected: expired"
        return f"accepted: user {claims['sub']}"
    except (ValueError, KeyError):
        return "rejected: malformed"

claims = {"sub": "asha", "aud": "notes-api", "exp": 2000}
good = sign(claims)
head, _, signature = good.split(".")
edited = f"{head}.{b64(json.dumps(dict(claims, sub='admin')).encode())}.{signature}"

print("fresh token:     ", verify(good, "notes-api", now=1000))
print("edited payload:  ", verify(edited, "notes-api", now=1000))
print("after expiry:    ", verify(good, "notes-api", now=2000))
print("other service:   ", verify(good, "billing-api", now=1000))
print("other algorithm: ", verify(sign(claims, {"alg": "HS512"}), "notes-api", now=1000))
print("not a token:     ", verify("hello", "notes-api", now=1000))
```

Output:

```text
fresh token:      accepted: user asha
edited payload:   rejected: bad signature
after expiry:     rejected: expired
other service:    rejected: meant for another service
other algorithm:  rejected: unexpected algorithm
not a token:      rejected: malformed
```

**Authorise every object.** The first function below has a bug; the second is the fix.

```python
invoices = {101: {"owner": "asha", "rupees": 500},
            102: {"owner": "ravi", "rupees": 900}}
relations = {("meena", "accountant_for", "asha")}

def read_invoice_unsafe(user, invoice_id):
    return invoices[invoice_id]                         # BUG: signed in is not the same as allowed

def may_read(user, invoice):
    owner = invoice["owner"]
    return user == owner or (user, "accountant_for", owner) in relations

def read_invoice(user, invoice_id):
    invoice = invoices.get(invoice_id)
    if invoice is None or not may_read(user, invoice):
        return "404 not found"                          # same answer for "missing" and "not yours"
    return invoice

print("unsafe, ravi reads 101:", read_invoice_unsafe("ravi", 101))
print("fixed,  ravi reads 101:", read_invoice("ravi", 101))
print("fixed,  asha reads 101:", read_invoice("asha", 101))
print("fixed,  meena reads 101:", read_invoice("meena", 101))
```

Output:

```text
unsafe, ravi reads 101: {'owner': 'asha', 'rupees': 500}
fixed,  ravi reads 101: 404 not found
fixed,  asha reads 101: {'owner': 'asha', 'rupees': 500}
fixed,  meena reads 101: {'owner': 'asha', 'rupees': 500}
```

## Where it is used

- **"Sign in with Google"** and similar buttons use OpenID Connect.
- **Company single sign-on** lets staff log in once to many tools, using OIDC or the older SAML.
- **Service to service calls** use short-lived tokens or certificates, so that one service can prove itself to another.
- **Sharing in document tools** is relationship-based authorisation. Google's Zanzibar paper describes a system holding trillions of access rules and answering millions of checks per second.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Server sessions | Log out or block a user at once; small cookie | A lookup on each request and a shared session store |
| Signed tokens (JWT) | No lookup; works across services | Hard to revoke before expiry, so keep lifetimes short |
| Buy an identity provider | Protocols, passkeys and recovery handled for you | Cost and dependence on a supplier |
| Build authentication yourself | Full control | You own every security update and every mistake |

Three ways to decide permissions:

| Model | Rule looks like | Fits | Limit |
|---|---|---|---|
| **RBAC**, by role | "Editors may publish" | A few clear job types | Roles multiply when rules depend on the object |
| **ABAC**, by attributes | "Managers may approve claims under 10,000 in their own region" | Rules using facts about user, object and context | Harder to answer "who can access this?" |
| **ReBAC**, by relationships | "Anyone who can view the folder can view the file" | Sharing, teams, nested resources | Needs a store of relationships kept up to date |

Many systems mix them: roles for broad rights and relationships for individual objects.

## Common mistakes

1. **Checking login but not ownership.** As in the invoice example. Put the check in one place that every handler must pass through, and deny by default.
2. **Enforcing rules only in the user interface.** Hiding a button stops nobody who can send a request.
3. **Long-lived tokens with no way to revoke.** Use short access tokens, and rotate refresh tokens (each one works once).
4. **Secrets and tokens in URLs or logs.** URLs are saved in browser history and server logs.
5. **Trusting what the token says about itself.** Fix the accepted algorithm and keys in the verifier, and check signature, issuer, audience and expiry.
6. **No limit on login attempts, and errors that reveal which accounts exist.** Use the same message for unknown user and wrong password, and slow down repeated failures.

Test authorisation as a feature, with cases that must be refused. Do security testing only on systems you own or have **written permission** to test. To practise legally, use PortSwigger Web Security Academy, OWASP Juice Shop, TryHackMe, Hack The Box, picoCTF or OverTheWire.

## What strong engineers know

- **Authorisation is a data problem.** The hard part is not the `if` statement but knowing, correctly and quickly, who is related to what. Stale permission data means a removed employee can still read files.
- **Filtering lists is harder than checking one item.** "Show all documents I can see" cannot run a check on a million rows one by one. Design the query and the permission model together.
- **Account recovery is the real login.** Attackers take the weakest path, which is often an email or SMS reset or a support call. Give recovery the same care as sign-in.
- **Plan for key rotation from day one.** Keys leak and expire. If your verifier accepts several keys, each named by an ID, you can change them without logging everyone out.
- **Log every decision that matters.** Who did what, to which object, and whether it was allowed. During an incident this is the difference between knowing the damage and guessing it.

## Practice

1. **Extend the invoice rules (45 min).** Add an `admin` role and a `delete_invoice` action that accountants may not use. *Done when* every combination of user and action is covered by a test, including refusals.
2. **Add server sessions (2 hours).** Using `secrets.token_urlsafe`, make login, check and logout with idle and absolute expiry, with the clock passed in. *Done when* tests show that a logged-out or expired ID is refused.
3. **Read a real login (1 hour).** On an application you use, open the browser's developer tools and look at your own session cookie's attributes. *Done when* you can say what each attribute prevents.

## Check yourself

<details><summary>1. Why is a plain SHA-256 hash a poor way to store passwords?</summary>

It is very fast, so an attacker with the database can try enormous numbers of guesses. Password hashes are deliberately slow and use a lot of memory, and they need a per-password salt.
</details>

<details><summary>2. What is the difference between an ID token and an access token?</summary>

The ID token tells the application who signed in. The access token is for calling an API and says what the bearer may do there. Do not use one in place of the other.
</details>

<details><summary>3. A user is fired. Their JWT is valid for 24 more hours. What are your options?</summary>

Keep lifetimes short next time, and for now check a block list or a "tokens issued before this time are invalid" value. Both bring back a lookup.
</details>

<details><summary>4. Why does a passkey not work on a fake copy of your site?</summary>

The credential is bound to your domain, and the browser will not offer or use it for another one. The user cannot be talked into typing it.
</details>

<details><summary>5. Why return 404 instead of 403 for another user's invoice?</summary>

403 confirms that the invoice exists. Returning 404 for both cases gives away less. Log the refused attempt so it is still visible to you.
</details>

## Watch and read

- [OAuth 2.0 and OpenID Connect (in plain English)](https://www.youtube.com/watch?v=996OiexHze0), Nate Barbettini, OktaDev. A clear walk through the flows. It is older than RFC 9700, so prefer PKCE over anything it says about the implicit flow.
- [Passkeys in Action](https://www.youtube.com/watch?v=SWocv4BhCNg), FIDO Alliance. What users actually see.
- [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html). Short rules worth keeping.
- [Zanzibar: Google's Consistent, Global Authorization System](https://www.usenix.org/conference/atc19/presentation/pang). Relationship-based access at large scale.

## Sources

Checked December 2026.

- [OWASP Top 10:2025, A01 Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/)
- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) (Argon2id and scrypt parameters)
- [NIST SP 800-63B-4: Authenticators](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) (password rules)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
- [RFC 9700, Best Current Practice for OAuth 2.0 Security](https://www.rfc-editor.org/rfc/rfc9700.html)
- [IETF draft: The OAuth 2.1 Authorization Framework](https://datatracker.ietf.org/doc/draft-ietf-oauth-v2-1/)
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html)
- [W3C Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/)
- [RFC 8725, JSON Web Token Best Current Practices](https://rfc-editor.org/rfc/rfc8725.html)
- [Pang and others, Zanzibar, USENIX ATC 2019](https://www.usenix.org/conference/atc19/presentation/pang) (scale figures)

_Last reviewed: 2026-12_
