# What happens when you open a website: DNS, HTTP and TLS

> Find the server, set up a private channel, ask for the page. Everything on the web is built on these three steps.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Networking](networking_tcp_ip.md) | [CS204](../../02_year_2_core_computer_science/semester_3/CS204_computer_networks/README.md), [FND114](../../01_year_1_foundations/semester_2/FND114_web_foundations_http_html_css_and_javascript/README.md) |

## What it is and why it exists

You type `https://www.example.com` and press Enter. Your computer only knows how to send packets to IP addresses, and anyone on the path may read or change them. So three problems need solving:

1. **What address does this name have?** That is **DNS**, the Domain Name System.
2. **Am I really talking to that site, in private?** That is **TLS**, Transport Layer Security.
3. **How do I ask for a page and get an answer?** That is **HTTP**, the Hypertext Transfer Protocol.

HTTP over TLS is **HTTPS**.

## How it works

### DNS: name to address

No single server holds every name. The system is a tree. **Root** servers know who runs `.com`. The `.com` servers know who is in charge of `example.com`. That domain's **authoritative** server holds the actual records.

```mermaid
sequenceDiagram
    participant B as Your browser and OS
    participant R as Recursive resolver
    participant Root as Root server
    participant T as .com server
    participant A as example.com authoritative server
    B->>R: Address of www.example.com?
    R->>Root: Who handles .com?
    Root-->>R: Ask these servers
    R->>T: Who handles example.com?
    T-->>R: Ask these servers
    R->>A: Address of www.example.com?
    A-->>R: 203.0.113.10, keep it for 60 s
    R-->>B: 203.0.113.10
```

Most lookups stop early, because the browser, the operating system and the resolver all cache answers. Each record carries a **TTL** (time to live) that says how long it may be reused. The record types you will meet:

| Type | Holds |
|---|---|
| A, AAAA | An IPv4 or IPv6 address |
| CNAME | An alias pointing to another name |
| MX | Mail servers for the domain |
| TXT | Free text, often proof of ownership |
| NS | The authoritative servers |

A DNS message is compact binary. Here is a reply parsed from bytes, including the trick of pointing back to a name already written:

```python
import struct

# A DNS reply for www.example.com, byte for byte, as it would arrive over UDP
reply = (bytes.fromhex("1a2b 8180 0001 0002 0000 0000")               # header
         + b"\x03www\x07example\x03com\x00" + bytes.fromhex("0001 0001")   # question
         + bytes.fromhex("c00c 0005 0001 00000e10 0007") + b"\x04edge\xc0\x10"
         + bytes.fromhex("c02d 0001 0001 0000003c 0004 cb00710a"))

def read_name(data, pos):
    labels = []
    while data[pos]:
        if data[pos] >= 0xC0:                          # pointer: the name continues elsewhere
            target = struct.unpack_from("!H", data, pos)[0] & 0x3FFF
            rest, _ = read_name(data, target)
            return ".".join(labels + [rest]), pos + 2
        labels.append(data[pos + 1:pos + 1 + data[pos]].decode())
        pos += 1 + data[pos]
    return ".".join(labels), pos + 1

ident, flags, questions, answers, _, _ = struct.unpack_from("!6H", reply)
print(f"id={ident:#x} response={bool(flags & 0x8000)} questions={questions} answers={answers}")
name, pos = read_name(reply, 12)
pos += 4                                               # skip type and class
print("asked:", name)
for _ in range(answers):
    name, pos = read_name(reply, pos)
    kind, _, ttl, length = struct.unpack_from("!HHIH", reply, pos)
    pos += 10
    if kind == 5:
        value, label = read_name(reply, pos)[0], "CNAME"
    else:
        value, label = ".".join(str(b) for b in reply[pos:pos + length]), "A"
    pos += length
    print(f"{name:17} {ttl:5}s  {label:5} {value}")
```

Output:

```text
id=0x1a2b response=True questions=1 answers=2
asked: www.example.com
www.example.com    3600s  CNAME edge.example.com
edge.example.com     60s  A     203.0.113.10
```

Classic DNS is unencrypted and easy to observe or forge on a hostile path. DNS over TLS or HTTPS hides queries from the local network. **DNSSEC** signs records so forgery can be detected. Never test attacks on names or networks without written permission. Practise in legal labs such as PortSwigger Web Security Academy, TryHackMe or picoCTF, and see [Network security](../08_security/network_security.md).

### TLS: a private, verified channel

After the TCP connection (or inside QUIC), TLS 1.3 sets up keys in one round trip:

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: ClientHello: supported ciphers, my key share, the name I want
    S->>C: ServerHello: chosen cipher, my key share
    Note over C,S: Both now compute the same secret, the rest is encrypted
    S->>C: Certificate, and a signature over the handshake
    S->>C: Finished
    C->>S: Finished, then the HTTP request
```

Two separate things happen. **Key exchange** (Diffie-Hellman) lets two strangers agree on a secret over a public channel. Toy numbers show the idea. Real exchanges use elliptic curves or far larger values.

```python
p, g = 2089, 7                       # public: a toy-sized prime and base
client_secret, server_secret = 1234, 987          # private, never sent

client_share = pow(g, client_secret, p)           # sent in ClientHello
server_share = pow(g, server_secret, p)           # sent in ServerHello

print("on the wire:", client_share, server_share)
print("client computes:", pow(server_share, client_secret, p))
print("server computes:", pow(client_share, server_secret, p))
```

Output:

```text
on the wire: 1394 463
client computes: 250
server computes: 250
```

Key exchange alone does not say **who** is at the other end. That is the job of the **certificate**: a signed statement that a public key belongs to a domain name. A **certificate authority** (CA) signs it after checking that the requester controls the domain. Your browser trusts a built-in list of root authorities and follows the chain from the site's certificate up to one of them. It also checks the name and the dates.

Certificate lifetimes are getting shorter. The maximum for public certificates fell to 200 days on 15 March 2026. It drops to 100 days in March 2027 and 47 days in March 2029. Renewal therefore has to be automatic, usually through the ACME protocol used by Let's Encrypt.

The key exchange is changing too, because a future quantum computer could break today's methods, and traffic recorded now could be decrypted later. A hybrid named `X25519MLKEM768` combines a classical and a post-quantum method. It was standardised in August 2026 and current major browsers enable it by default. TLS 1.3 itself is now defined by RFC 9846, which replaced RFC 8446 in July 2026.

### HTTP: request and response

HTTP is a request and a response, each with headers and an optional body. In version 1.1 it is readable text:

```python
raw = (b"POST /api/login HTTP/1.1\r\n"
       b"Host: shop.example\r\n"
       b"Content-Type: application/json\r\n"
       b"Content-Length: 16\r\n"
       b"\r\n"
       b'{"user": "asha"}')

head, _, body = raw.partition(b"\r\n\r\n")              # blank line ends the headers
request_line, *lines = head.decode("ascii").split("\r\n")
method, path, version = request_line.split(" ")
headers = {k.lower(): v.strip() for k, v in (line.split(":", 1) for line in lines)}

print(method, path, version)
for key, value in headers.items():
    print(f"  {key}: {value}")
length = int(headers["content-length"])
print("body complete:", len(body) == length, body.decode())
```

Output:

```text
POST /api/login HTTP/1.1
  host: shop.example
  content-type: application/json
  content-length: 16
body complete: True {"user": "asha"}
```

Status codes come in classes: 2xx success, 3xx redirect, 4xx your request was wrong, 5xx the server failed.

| Version | Carries requests over | Main change |
|---|---|---|
| HTTP/1.1 | TCP, one at a time per connection | Persistent connections |
| HTTP/2 | TCP, many streams on one connection | Binary frames, header compression |
| HTTP/3 | QUIC over UDP | A lost packet stalls only its own stream |

HTTP is **stateless**: each request stands alone. A **cookie** adds memory. The server sends `Set-Cookie`, and the browser returns it on later requests. For a session cookie, set `Secure` (HTTPS only), `HttpOnly` (hidden from page scripts) and `SameSite` (limits sending on cross-site requests).

## Worked example

**Caching saves the whole trip, or at least the body.** `Cache-Control: max-age=60` means reuse the copy for 60 seconds. After that the client asks "has it changed?" by sending the **ETag**, a version label. If not, the server replies `304 Not Modified` with no body.

```python
import hashlib

resource = {"body": "price list v1"}

def server(request_headers):
    tag = '"' + hashlib.sha256(resource["body"].encode()).hexdigest()[:8] + '"'
    headers = {"etag": tag, "cache-control": "max-age=60"}
    if request_headers.get("if-none-match") == tag:
        return 304, headers, ""                         # unchanged: send no body
    return 200, headers, resource["body"]

cache = {}

def fetch(now):
    if cache and now - cache["at"] < 60:
        return f"t={now:3}s  fresh in cache, no request      -> {cache['body']}"
    ask = {"if-none-match": cache["etag"]} if cache else {}
    status, headers, body = server(ask)
    if status == 200:
        cache.update(body=body, etag=headers["etag"])
    cache["at"] = now
    return f"t={now:3}s  server said {status}, sent {len(body):2} bytes -> {cache['body']}"

print(fetch(0))
print(fetch(30))
print(fetch(90))
resource["body"] = "price list v2"
print(fetch(100))
print(fetch(200))
```

Output:

```text
t=  0s  server said 200, sent 13 bytes -> price list v1
t= 30s  fresh in cache, no request      -> price list v1
t= 90s  server said 304, sent  0 bytes -> price list v1
t=100s  fresh in cache, no request      -> price list v1
t=200s  server said 200, sent 13 bytes -> price list v2
```

Look at `t=100s`. The data had changed, but the cache still served the old copy. That is the price of caching, and you choose it through `max-age`.

## Where it is used

- **CDNs** (content delivery networks) put servers near users. Your DNS name points at the CDN, whose nearby **edge** server ends TLS and answers from its cache. On a miss it asks your **origin** server, stores the reply as your cache headers allow, and passes it on. The **cache key**, usually based on the URL, decides which requests may share a copy.
- **Load balancers** read HTTP to route by host and path. See [Cloud networking](../05_cloud_and_operations/cloud_networking.md).
- **APIs** between apps and services are mostly HTTP, so caching, status codes and retries apply to them. See [API design](../04_software_engineering/api_design.md).
- **Debugging.** The browser's network tab shows DNS, connect, TLS and waiting time separately. `curl -v` shows the same on a terminal.

## Choices and trade-offs

| Decision | Option | Trade-off |
|---|---|---|
| DNS TTL | Short (a minute) | Fast changes, more queries and more dependence on your DNS |
| DNS TTL | Long (a day) | Cheap and resilient, slow to change |
| Static files | Long `max-age` with a hash in the file name | Instant repeat visits, needs a build step |
| HTML pages | `no-cache` with an ETag | Always current, still one round trip |
| Private data | `no-store` | Nothing saved, nothing reused |

Note that `no-cache` still allows storing a copy. It only forces a check before reuse.

## Common mistakes

1. **Expecting a DNS change to take effect at once.** Old answers live until their TTL ends. Lower the TTL before a move.
2. **Letting a certificate expire.** Automate renewal and alert on the days remaining.
3. **Turning off certificate checking to make an error go away.** This removes the protection against impersonation. Fix the chain or the hostname.
4. **Changing data with `GET`.** Crawlers, previews and caches assume `GET` is safe to repeat.
5. **Putting secrets in URLs.** URLs end up in logs and history. Use headers or the body.
6. **Caching personal pages in a shared cache.** Mark them `private` or `no-store`, or one user may see another's data.

## What strong engineers know

- **The padlock means private and matched to a name, not trustworthy.** A scam site can have a valid certificate for its own domain. TLS protects the channel and says nothing about the honesty of the person at the end.
- **DNS is a hidden single point of failure.** When name resolution breaks, healthy servers look dead, including the tools you would use to fix them. Keep emergency access that does not depend on the same DNS.
- **Cache keys matter more than cache times.** A response that varies by language or login but is stored under the URL alone will be served to the wrong people. Check `Vary`, cookies and authorization at every layer.
- **Retries need method semantics.** `GET`, `PUT` and `DELETE` are defined as idempotent, `POST` is not. A payment endpoint needs an idempotency key so a retried request is not charged twice.
- **Time breaks things in surprising places.** Certificates, tokens and caches all compare clocks. A machine with a wrong clock produces failures that look like network or security bugs.

## Practice

1. **Trace one page (30 min).** Open a site with the browser's network tab, or run `curl -v`. *Done when* you can point to the DNS time, the TLS version, the HTTP version and one caching header.
2. **Inspect a certificate (30 min).** Click the padlock on three sites. *Done when* you have written each chain, expiry date and issuer.
3. **A cache-aware server (2 hours).** Using Python's `http.server` on your own machine, serve one file with an ETag and answer `304` correctly. *Done when* the browser shows 304 on reload and 200 after you edit the file.

## Check yourself

<details><summary>1. Why does DNS use a hierarchy and not one big server?</summary>

To spread load and authority. Each owner manages its own names, and caching at every level means the upper servers are asked rarely.
</details>

<details><summary>2. An attacker on café Wi-Fi changes DNS so your bank's name points to their server. Does HTTPS still help?</summary>

Yes. Their server cannot present a valid certificate for the bank's name, so the browser shows an error. Do not click through it.
</details>

<details><summary>3. In TLS 1.3, what does the server's signature prove?</summary>

That the server holds the private key matching the certificate, and that the signature covers this handshake, so it cannot be copied from an earlier one.
</details>

<details><summary>4. You deploy a new JavaScript file but users still run the old one. Why, and what is the usual fix?</summary>

The old file is still fresh in their caches. Put a content hash in the file name so a new version has a new URL, and keep the HTML that refers to it short-lived.
</details>

<details><summary>5. What is the difference between 401 and 403?</summary>

401 means you have not proven who you are. 403 means the server knows the request but refuses to allow it.
</details>

## Watch and read

- [Diffie-Hellman key exchange](https://www.youtube.com/watch?v=YEBfamv-_do), Art of the Problem. The colour-mixing picture of key exchange.
- [Here's why your static website needs HTTPS](https://www.youtube.com/watch?v=_BNIkw4Ao9w), Troy Hunt. What plain HTTP leaves open, and why every site should encrypt.
- [The Illustrated TLS 1.3 Connection](https://tls13.xargs.org/). Every byte of a handshake, explained.

## Sources

Checked December 2026.

- [RFC 1035: Domain names, implementation](https://www.rfc-editor.org/rfc/rfc1035.html) (message format, compression, record types)
- [RFC 9846: TLS 1.3](https://www.rfc-editor.org/info/rfc9846) (July 2026, replaces RFC 8446)
- [RFC 10024: hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/info/rfc10024) (August 2026)
- [Cloudflare documentation: post-quantum support](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/) (browser defaults)
- [DigiCert: TLS certificate validity](https://www.digicert.com/faq/tls-ssl-certificate-validity) (200, 100 and 47 day limits)
- [CA/Browser Forum ballot SC-081v3](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/) (the schedule to 47 days)
- [Let's Encrypt: how it works](https://letsencrypt.org/how-it-works/) (ACME and domain validation)
- [RFC 9110: HTTP semantics](https://www.rfc-editor.org/rfc/rfc9110.html) (methods and status codes)
- [RFC 9111: HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) (freshness, `no-cache`, validation)
- [RFC 9114: HTTP/3](https://www.rfc-editor.org/rfc/rfc9114.html) (streams over QUIC)
- [MDN: Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) (cookie attributes)

_Last reviewed: 2026-12_
