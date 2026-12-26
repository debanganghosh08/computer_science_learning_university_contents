# Web application security

> Keeping a website or API correct when any visitor can send it any request they like.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [HTTP and TLS](../03_cs_core/dns_http_tls.md), [Authentication and authorisation](../04_software_engineering/authentication_and_authorization.md), [Browser and frontend](../04_software_engineering/browser_and_frontend.md) | [OFF302](../../03_majors/ethical_hacking_offensive_security/year_3/OFF302_web_application_security_testing/README.md), [SEC301](../../03_majors/cybersecurity_defense/year_3/SEC301_network_security_and_defense/README.md), [QAE403](../../03_majors/software_quality_test_engineering/year_4/QAE403_security_and_accessibility_testing/README.md) |

## What it is and why it exists

You build a result page. The browser asks for `/results/101` and your server returns it. You never wrote a button that requests `/results/102`. That changes nothing. Anyone can type that address, or send requests from a script without using your page at all.

This is the rule behind the whole field: **the client is not under your control**. Form validation in JavaScript, hidden buttons and disabled fields help honest users. They protect nothing. Every check that matters must run on the server.

A web application is also a meeting place of several languages: HTML, JavaScript, SQL, shell commands, URLs. Many flaws happen when text from a user is read by one of these as **instructions** and not as plain **data**.

OWASP, a non-profit foundation for software security, publishes a list of the most important risk groups, called the Top 10. The current edition is **2025**:

| Code | Category | Plain meaning | First defence |
|---|---|---|---|
| A01 | Broken access control | Users reach what they should not. Includes CSRF and SSRF | Deny by default, check ownership on the server |
| A02 | Security misconfiguration | Unsafe defaults, debug pages, open storage | Hardened, repeatable setup |
| A03 | Software supply chain failures | A library or build tool you trust is compromised | Know and control dependencies |
| A04 | Cryptographic failures | Missing or weak protection of data | TLS, proven libraries, proper password hashing |
| A05 | Injection | Input is run as code. Includes SQL injection and XSS | Keep data separate from code |
| A06 | Insecure design | The flaw is in the plan, not the typing | Threat modelling |
| A07 | Authentication failures | Login or sessions can be abused | Use a proven identity system, MFA |
| A08 | Software or data integrity failures | Updates or data accepted without verification | Signatures and integrity checks |
| A09 | Security logging and alerting failures | Nobody notices | Log security events and alert |
| A10 | Mishandling of exceptional conditions | Errors and odd states handled unsafely | Fail closed, handle errors on purpose |

The Top 10 is an awareness list, not a complete checklist. For a full set of testable requirements, use the OWASP Application Security Verification Standard (ASVS), version 5.0.

## How it works

Think of each request passing a series of gates. Each gate answers one question.

```mermaid
flowchart TD
    R["Request arrives"] --> T["Transport: is it over HTTPS?"]
    T --> A["Authentication: who is this?"]
    A --> Z["Authorisation: may they do this to this object?"]
    Z --> V["Validation: is the input the expected shape?"]
    V --> S["Safe APIs: parameters for SQL, encoding for HTML"]
    S --> O["Response: security headers, no internal details"]
    Z -->|"no"| X["Refuse and log"]
    V -->|"no"| X
```

Browsers add one key protection of their own, the **same-origin policy**: a script from one site (its scheme, host and port) cannot read data from another. Most browser attacks try to get around it, either by running their script **inside** your site (XSS) or by making the browser **send** a request the user did not intend (CSRF).

### Injection

**SQL injection** happens when input is pasted into a query string, so that part of the input is read as SQL. The fix is a **parameterised query**: the SQL text and the values travel separately, so a value can never become a command.

**Cross-site scripting (XSS)** is the same mistake in a web page: user text is placed into HTML and the browser treats it as markup or script. A script running in your site can act as the logged-in user. The fix is **output encoding** for the exact place the text goes. Modern frameworks such as React escape text by default. Problems return when you use the escape hatches that insert raw HTML. If users may write rich text, clean it with a maintained sanitising library.

A **Content Security Policy** (CSP) header tells the browser which scripts may run. It is a second layer, not a replacement for encoding.

### Requests you did not intend

**Cross-site request forgery (CSRF).** Browsers attach cookies automatically. So another site could cause your browser to send a state-changing request to a site where you are logged in. Defences: use your framework's built-in protection, require a secret **token** that only your own pages know, or check the `Sec-Fetch-Site` header that browsers set, with a fallback to the `Origin` header. Mark session cookies `SameSite`, as an extra layer. Never change data on a `GET`.

**Server-side request forgery (SSRF).** Your server fetches a URL a user supplied, for example to import a profile picture. The server can reach places the user cannot, such as internal services or a cloud metadata address. Defences: accept only known destinations, refuse private addresses, do not follow redirects, and restrict outgoing traffic at the network too.

```mermaid
flowchart TD
    U["User asks the server to fetch a URL"] --> S{"https and an expected port?"}
    S -->|"no"| D["Refuse"]
    S -->|"yes"| H{"Host exactly on the allow list?"}
    H -->|"no"| D
    H -->|"yes"| I{"All resolved addresses public?"}
    I -->|"no"| D
    I -->|"yes"| F["Connect to that checked address, no redirects"]
```

### Broken access control

This is first on the list, and no library fixes it for you, because only your code knows who owns what. Check permission on **every** request and for the **specific object**. A logged-in user is not automatically an allowed user.

### Headers and cookies

These example values come from OWASP guidance. Adjust them to your site and test before you enforce them.

```text
Strict-Transport-Security: max-age=63072000; includeSubDomains
Content-Security-Policy: default-src 'self'; frame-ancestors 'none'
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Set-Cookie: __Host-session=...; Secure; HttpOnly; SameSite=Lax; Path=/
```

`HttpOnly` stops page scripts from reading the cookie. `Secure` sends it only over HTTPS. Be careful with HSTS, the first header: a mistake with it can lock users out until it expires.

## Worked example

The programs below show each weakness next to its fix, using harmless input. They run entirely on your machine.

**Parameterised queries.** An ordinary surname with an apostrophe is enough to show the problem.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE students (name TEXT, marks INTEGER)")
db.executemany("INSERT INTO students VALUES (?, ?)", [("Asha", 82), ("O'Brien", 74)])


def find_unsafe(name):
    query = f"SELECT marks FROM students WHERE name = '{name}'"      # input becomes part of the SQL
    return db.execute(query).fetchall()


def find_safe(name):
    return db.execute("SELECT marks FROM students WHERE name = ?", (name,)).fetchall()


for name in ["Asha", "O'Brien"]:
    try:
        unsafe = find_unsafe(name)
    except sqlite3.OperationalError:
        unsafe = "SQL syntax error"
    print(f"{name:<8} unsafe: {str(unsafe):<17} parameterised: {find_safe(name)}")
```

Output:

```text
Asha     unsafe: [(82,)]           parameterised: [(82,)]
O'Brien  unsafe: SQL syntax error  parameterised: [(74,)]
```

The apostrophe ended the string early and the rest of the name was read as SQL. An error here means that input can change the query. The fix is not to ban apostrophes. It is to use parameters everywhere.

**Ownership, encoding and a CSRF token.**

```python
import hmac
import html
import secrets

RESULTS = {101: {"owner": "asha", "marks": 82}, 102: {"owner": "ravi", "marks": 67}}


def view_unsafe(user, result_id):                 # logged in is treated as allowed
    return 200, RESULTS[result_id]["marks"]


def view_safe(user, result_id):
    row = RESULTS.get(result_id)
    if row is None or row["owner"] != user:       # same answer for "missing" and "not yours"
        return 404, None
    return 200, row["marks"]


print("asha asks for ravi's record, unsafe:", view_unsafe("asha", 102))
print("asha asks for ravi's record, safe:  ", view_safe("asha", 102))
print("asha asks for her own, safe:        ", view_safe("asha", 101))

comment = "I <b>love</b> this course & lab"
print("escaped for HTML:", html.escape(comment))

session = {"csrf": secrets.token_urlsafe(32)}     # kept on the server for this login


def change_email(form):
    if not hmac.compare_digest(form.get("csrf", "").encode(), session["csrf"].encode()):
        return "403 refused"
    return "200 changed"


print("form from our own page: ", change_email({"csrf": session["csrf"], "email": "a@example.com"}))
print("form without our token: ", change_email({"email": "x@example.com"}))
```

Output:

```text
asha asks for ravi's record, unsafe: (200, 67)
asha asks for ravi's record, safe:   (404, None)
asha asks for her own, safe:         (200, 82)
escaped for HTML: I &lt;b&gt;love&lt;/b&gt; this course &amp; lab
form from our own page:  200 changed
form without our token:  403 refused
```

**An outgoing request filter.** The resolved addresses are passed in, so no network is needed.

```python
import ipaddress
from urllib.parse import urlsplit

ALLOWED_HOSTS = {"images.example.com", "api.example.com"}


def check_url(url, resolved_ips):
    """resolved_ips stands in for a DNS lookup, so this sample needs no network."""
    parts = urlsplit(url)
    if parts.scheme != "https":
        return "deny: not https"
    if parts.username or parts.port not in (None, 443):
        return "deny: credentials or unusual port"
    if parts.hostname not in ALLOWED_HOSTS:          # exact match, never "ends with"
        return "deny: host not on the list"
    if any(not ipaddress.ip_address(ip).is_global for ip in resolved_ips):
        return "deny: resolves to a non-public address"
    return "allow"


CASES = [
    ("https://images.example.com/a.png", ["93.184.215.14"]),
    ("http://images.example.com/a.png", ["93.184.215.14"]),
    ("https://images.example.com.evil.test/a.png", ["93.184.215.14"]),
    ("https://api.example.com/v1", ["10.0.0.8"]),
    ("https://api.example.com:8443/v1", ["93.184.215.14"]),
]
for url, ips in CASES:
    print(f"{url:<46} {check_url(url, ips)}")
```

Output:

```text
https://images.example.com/a.png               allow
http://images.example.com/a.png                deny: not https
https://images.example.com.evil.test/a.png     deny: host not on the list
https://api.example.com/v1                     deny: resolves to a non-public address
https://api.example.com:8443/v1                deny: credentials or unusual port
```

In real code the connection must use the same address you checked, with redirects turned off. Otherwise the answer can change between the check and the request.

## Where it is used

- **Every product with a login.** Shops, banks, college portals, internal dashboards and the APIs behind mobile apps.
- **Code review and CI.** Teams run static analysis, dependency checks and tests that try forbidden actions. See [secure coding and supply chain](secure_coding_and_supply_chain.md).
- **Penetration tests and bug bounties.** Authorised testers look for these flaws under agreed rules. See [penetration testing](penetration_testing.md).

**Learning to test, legally.** Testing a site you do not own, without written permission, is illegal in many places, even if you only look. Practise in places built for it: [PortSwigger Web Security Academy](https://portswigger.net/web-security) (free lessons and labs) and [OWASP Juice Shop](https://owasp.org/projects/juice-shop), a deliberately weak app you run on your own computer and never expose to others.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Server-side sessions | Easy to revoke | A shared session store |
| Self-contained tokens (JWT) | No lookup on each request | Hard to revoke before expiry |
| Strict CSP | Limits the damage of an XSS bug | Work to remove inline scripts and vet third parties |
| Allow list for outgoing URLs | Strong protection | Cannot serve "fetch any link" features |
| Web application firewall (WAF) | Blocks common noise, buys time to patch | Can be bypassed, may block real users |
| Detailed error messages | Easier debugging | Gives away internals. Log them, do not show them |

## Common mistakes

1. **Validating only in the browser.** The server receives whatever is sent, not what your form allows.
2. **Trusting an ID in the request.** `user_id` or `role` from the client must never decide permission.
3. **Blocking bad strings.** Lists of forbidden words are easy to miss things from. Use parameters and encoding.
4. **Storing session tokens where scripts can read them.** Prefer `HttpOnly` cookies with CSRF protection.
5. **Leaving debug mode, default passwords or test routes in production.**
6. **Treating a clean scanner report as proof.** Scanners rarely understand who should own which record.

## What strong engineers know

- **Put the check in the data layer.** A query that always filters by the current user or tenant cannot be forgotten in the next endpoint. One central rule beats forty copied `if` statements.
- **XSS defeats most other defences.** A script inside your site can read the page and send requests with your token. Fix encoding first, then treat CSP as the safety net.
- **Business logic is where the expensive bugs live.** A negative quantity, a coupon applied twice, or a step skipped in checkout passes every technical filter. Write down what must always be true and test it.
- **Parsers disagree.** If your filter reads a URL or file one way and the code that uses it reads it another way, the filter is useless. Parse once and pass on the parsed result.
- **Errors are part of the attack surface.** Decide what happens when the permission service times out. The answer should be "refuse", and you should have tested it.

## Practice

1. **Fix your own queries (30 min).** Search a project for SQL built with string formatting. *Done when* every query uses parameters and tests pass with a name containing an apostrophe.
2. **Two-user test (1 hour).** Log in as user A in a test and request B's records through every route. *Done when* every request is refused.
3. **Add headers (1 hour).** Add the headers above to a local app, starting CSP in report-only mode. *Done when* the app works with no violations in the browser console.
4. **One lab track (2 to 3 hours).** Complete the access control labs at the Web Security Academy. *Done when* you can write, for each lab, the one server check that would have stopped it.

## Check yourself

<details><summary>1. The "delete" button is hidden for normal users. Is deletion protected?</summary>

No. Anyone can send the request directly. The server must check that this user may delete this object.
</details>

<details><summary>2. Why does a parameterised query stop SQL injection?</summary>

The database receives the query structure and the values separately. A value is only ever treated as data, whatever characters it contains.
</details>

<details><summary>3. Why are cookies what make CSRF possible?</summary>

The browser attaches them automatically to requests for your site, even when another site caused the request. A token or a `Sec-Fetch-Site` check shows where the request came from.
</details>

<details><summary>4. An allow list uses host.endswith("example.com"). What is wrong?</summary>

`badexample.com` also ends with that text. Compare the whole host name exactly, or match a subdomain including the leading dot.
</details>

<details><summary>5. Why return 404 and not 403 for another user's record?</summary>

403 confirms the record exists. 404 reveals less. Still log the refused attempt.
</details>

## Watch and read

- [OWASP Top 10:2025](https://top10.owasp.org/2025). The risk list, with a page per category.
- [PortSwigger Web Security Academy](https://portswigger.net/web-security). Lessons with legal labs.
- [OWASP Juice Shop](https://owasp.org/projects/juice-shop). A practice target you run yourself.
- [OWASP Application Security Verification Standard](https://asvs.owasp.org/). Requirements you can test against.

## Sources

Checked December 2026.

- [OWASP Top 10:2025](https://top10.owasp.org/2025)
- [OWASP Top 10:2025, A01 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/) (includes CSRF and SSRF)
- [OWASP ASVS](https://asvs.owasp.org/) (version 5.0)
- [OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP SSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)

_Last reviewed: 2026-12_
