# Network security and zero trust

> Controlling which machines may talk to which, protecting what they say, and not trusting a request just because of where it came from.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Networking and TCP/IP](../03_cs_core/networking_tcp_ip.md), [HTTP and TLS](../03_cs_core/dns_http_tls.md), [Security principles](security_principles.md) | [SEC301](../../03_majors/cybersecurity_defense/year_3/SEC301_network_security_and_defense/README.md), [SAR303](../../03_majors/security_architecture/year_3/SAR303_zero_trust_architecture/README.md), [NET402](../../03_majors/it_infrastructure_networking/year_4/NET402_network_security_engineering/README.md) |

## What it is and why it exists

A small office has one Wi-Fi network. On it are the accountant's laptop, a printer, a security camera with old software, and visitors' phones. If the camera is taken over, it can try to reach the accountant's laptop directly, because nothing stands between them.

Network security puts that "something" in between. It has four jobs:

1. **Limit reach:** decide who can connect to what.
2. **Protect traffic:** stop others reading or changing it.
3. **Stay available:** keep serving when someone floods you.
4. **See what happens:** notice the unusual.

The older model was a **perimeter**: a strong wall around the company, with trust inside. It weakens when staff work from home, services run in clouds and one phished laptop is already inside the wall. **Zero trust** is the answer to that: being on the company network earns no trust by itself.

## How it works

### Segmentation and firewalls

**Segmentation** splits a network into zones, so that a problem in one stays there. A **firewall** enforces rules between zones: which source may reach which destination on which port. NIST's firewall guidance favours **default deny**: block everything, then allow what is needed.

```mermaid
flowchart LR
    I["Internet"] --> F1["Firewall"]
    F1 -->|"443 only"| W["Web tier"]
    subgraph P["Private zones"]
        A["Application tier"]
        D["Database tier"]
        M["Admin subnet"]
    end
    W -->|"app port only"| A
    A -->|"database port only"| D
    M -->|"admin access"| A
    M -->|"admin access"| D
    A -.->|"logs"| L["Monitoring"]
    D -.->|"logs"| L
```

A public-facing zone like the web tier is often called a **DMZ**. Cloud security groups and Kubernetes network policies are the same idea in software. See [cloud networking](../05_cloud_and_operations/cloud_networking.md) and [cloud and container security](cloud_and_container_security.md).

Firewalls come in layers. A **stateful** firewall tracks connections, so replies to allowed traffic get back in. A **web application firewall** (WAF) reads HTTP and blocks requests that look hostile. Outgoing (**egress**) rules matter too: a database server has no reason to call the internet.

### Seeing: IDS and IPS

An **intrusion detection system** (IDS) watches and raises alerts. An **intrusion prevention system** (IPS) sits in the path and can block. They use two methods: **signatures** (known bad patterns, precise but blind to new ones) and **anomaly detection** (unusual behaviour, broader but noisier). Encrypted traffic hides content, so much detection now uses metadata such as who talked to whom, when and how much, plus logs from the machines themselves. See [security operations](security_operations.md).

### Protecting traffic: TLS and VPNs

**TLS** protects one connection between two programs, as in HTTPS. **Mutual TLS** (mTLS) makes both sides show a certificate, which suits service-to-service calls.

A **VPN** builds an encrypted tunnel between a device and a network, or between two networks. IPsec and WireGuard are common. A VPN protects the path. It does not make the device at the far end safe, and a classic VPN often gives that device wide access once connected.

### DNS security

DNS turns names into addresses, so whoever controls the answer controls where you go.

- **DNSSEC** signs DNS records, so a resolver can check they were not altered. It does not hide your queries.
- **Encrypted DNS** (DNS over TLS or HTTPS) hides queries from others on the path. It does not prove the answer is correct.
- **Protective DNS** is a resolver that refuses to resolve known malicious names.

Also guard the domain itself: use MFA at the registrar and remove records that point to services you no longer run.

### Denial of service

A **DDoS** (distributed denial of service) uses many machines to exhaust a target. A joint guide from CISA, the FBI and MS-ISAC groups them into three types:

| Type | What runs out | Typical defence |
|---|---|---|
| Volumetric | Bandwidth | A large upstream network, CDN or scrubbing service that absorbs it |
| Protocol | Connection tables and similar state | Provider filtering, protocol protections, load balancers |
| Application | CPU, database, threads | Rate limits, caching, cheap rejection of bad requests |

You cannot filter a flood that already fills your link. That is why volumetric protection has to sit upstream. Plan it before the day you need it.

### Zero trust

NIST SP 800-207 describes the model. Its tenets include: treat every data source and service as a resource, secure all communication whatever the network, grant access per session, decide using identity, device and context, and keep checking.

```mermaid
flowchart LR
    U["User on a device"] --> E["Policy enforcement point: gateway or proxy"]
    E -->|"may this request pass?"| P["Policy decision point"]
    I["Identity provider"] --> P
    H["Device health"] --> P
    G["Logs and risk signals"] --> P
    P -->|"allow or deny"| E
    E -->|"only if allowed"| R["Resource"]
```

Zero trust is a direction, not a product. A common start is strong sign-in for every app, then device checks, then finer access to each service. See [identity and access management](identity_and_access_management.md).

### Wi-Fi

Use **WPA3** where devices support it. Its password handshake, called SAE, stops an attacker who records it from guessing passwords offline. In organisations, prefer **enterprise** mode, where each user signs in with their own credentials (802.1X), so one person's access can be removed. Keep guests and smart devices on separate networks, keep router firmware updated and change default admin passwords.

## Worked example

A firewall is a list of rules read in order. This model has tiers, an admin subnet and a default of deny. Addresses like `203.0.113.0/24` are reserved for documentation. The notation `10.0.1.0/24` is **CIDR**: the first 24 bits are fixed, giving 256 addresses.

```python
import ipaddress

# A tiny packet filter. Rules are read from top to bottom; the first match wins.
RULES = [
    # (action, source network, destination network, destination port)
    ("deny",  "203.0.113.0/24", "10.0.0.0/8",   None),   # a range we chose to block
    ("allow", "0.0.0.0/0",      "10.0.1.0/24",  443),    # anyone to the web tier
    ("allow", "10.0.1.0/24",    "10.0.2.0/24",  8000),   # web tier to app tier
    ("allow", "10.0.2.0/24",    "10.0.3.0/24",  5432),   # app tier to database
    ("allow", "10.0.9.0/28",    "10.0.0.0/16",  22),     # admin subnet to SSH
]


def decide(src, dst, port):
    for number, (action, source, destination, rule_port) in enumerate(RULES, 1):
        if (ipaddress.ip_address(src) in ipaddress.ip_network(source)
                and ipaddress.ip_address(dst) in ipaddress.ip_network(destination)
                and rule_port in (None, port)):
            return f"{action:<5} (rule {number})"
    return "deny  (default)"


for src, dst, port, note in [
    ("198.51.100.7", "10.0.1.10", 443,  "visitor to web"),
    ("198.51.100.7", "10.0.3.10", 5432, "visitor to database"),
    ("10.0.1.10",    "10.0.3.10", 5432, "web straight to database"),
    ("10.0.2.20",    "10.0.3.10", 5432, "app to database"),
    ("203.0.113.9",  "10.0.1.10", 443,  "blocked range to web"),
    ("10.0.9.3",     "10.0.2.20", 22,   "admin to app over SSH"),
    ("10.0.9.40",    "10.0.2.20", 22,   "outside admin subnet"),
]:
    print(f"{note:<25} {decide(src, dst, port)}")

# Review check: is any sensitive port open to the whole internet?
risky = [r for r in RULES if r[0] == "allow" and ipaddress.ip_network(r[1]).prefixlen == 0
         and r[3] in (22, 3389, 5432, None)]
print("rules exposing admin or database ports to everyone:", len(risky))
```

Output:

```text
visitor to web            allow (rule 2)
visitor to database       deny  (default)
web straight to database  deny  (default)
app to database           allow (rule 4)
blocked range to web      deny  (rule 1)
admin to app over SSH     allow (rule 5)
outside admin subnet      deny  (default)
rules exposing admin or database ports to everyone: 0
```

Order matters. If the block rule came after the web rule, the blocked range would reach the web tier. The last check shows the value of rules as code: a script can review them on every change.

## Where it is used

- **Every cloud deployment**, through private subnets, security groups and load balancers.
- **Offices and campuses**, through separate staff, guest and device networks.
- **Remote work**, through VPNs or identity-aware proxies.
- **Public websites**, through CDNs, WAFs and DDoS protection from providers.
- **Factories and hospitals**, where old devices cannot be patched and segmentation is the main protection.

Scanning or probing a network you do not own needs written permission. Practise on your own lab or on services built for it, such as [TryHackMe](https://tryhackme.com/module/start-your-cyber-security-journey) and [OverTheWire](https://overthewire.org/wargames/). See [penetration testing](penetration_testing.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Flat network | Simple to run | One compromise reaches everything |
| Fine segmentation | Small blast radius | Many rules to keep correct |
| IDS only | No risk of blocking real traffic | Someone must act on alerts |
| IPS in the path | Automatic blocking | False positives break things |
| VPN | Easy to add to old systems | Often broad access once connected |
| Identity-aware proxy | Access per application and user | Apps and clients must work with it |
| Inspecting TLS at a proxy | Visibility into content | A powerful weak point, plus privacy duties |

## Common mistakes

1. **"Temporary" rules that stay.** Give every rule an owner, a reason and a review date.
2. **Management ports open to the internet.** SSH, remote desktop and database ports should be reachable only from controlled places.
3. **Filtering inbound only.** Without egress rules, a compromised server can send data anywhere.
4. **Trusting an IP address as identity.** Addresses change, are shared and can sit behind proxies.
5. **Forgetting IPv6.** Rules written only for IPv4 may leave the same services open over IPv6.
6. **Never testing the rules.** A rule you believe blocks something should have a test that shows it.

## What strong engineers know

- **The map is the first control.** You cannot protect a host or connection you do not know exists. Flow logs often reveal paths nobody remembers allowing.
- **Segmentation pays off after the breach.** It rarely stops the first foothold. It decides whether that foothold becomes one machine or the whole company.
- **Deny rules break things quietly.** Roll out new restrictions in log-only mode first, read what would have been blocked, then enforce.
- **Encrypted does not mean trustworthy.** A padlock says the path is private and the name matches the certificate. The site at that name can still be malicious.
- **Availability is designed, not bought.** Know which features can be switched off under load, and whether your real server address is hidden behind the protection service or reachable directly.

## Practice

1. **Inspect your home network (30 min).** On your own router, list connected devices and check the Wi-Fi security mode. *Done when* you can name every device and have changed any default admin password.
2. **Extend the rule model (1 hour).** Add egress rules and IPv6 networks to the program. *Done when* tests show the database cannot reach the internet.
3. **Shadowed rules (1.5 hours).** Write a function that finds rules that can never match because an earlier rule covers them. *Done when* it flags a deliberately useless rule.
4. **Draw a zero trust plan (1 hour).** For a small company with email, one internal app and a database, write who may reach what, with which checks. *Done when* network location appears in no "allow" decision on its own.

## Check yourself

<details><summary>1. Why is "default deny" safer than blocking known bad addresses?</summary>

Unknown sources and new services are refused automatically. A block list lets through everything nobody thought to add.
</details>

<details><summary>2. Does a VPN protect you if your laptop already has malware?</summary>

No. The tunnel protects data on the way. The malware is at one end of it and may use the same access you have.
</details>

<details><summary>3. What does DNSSEC protect, and what does it not?</summary>

It lets a resolver check that records are authentic and unaltered. It does not hide which names you look up, and it does not say a site is safe.
</details>

<details><summary>4. Your 1 Gbps link receives far more than 1 Gbps of junk. Can your firewall help?</summary>

Not much. The link is full before traffic reaches the firewall. Filtering must happen upstream, at the provider or a scrubbing or CDN service.
</details>

<details><summary>5. In zero trust, does the internal network still matter?</summary>

Yes. Segmentation still limits damage. The change is that being inside is no longer enough to be allowed.
</details>

## Watch and read

- [Here's why your static website needs HTTPS](https://www.youtube.com/watch?v=_BNIkw4Ao9w), Troy Hunt. Why traffic on the path cannot be trusted.
- [NIST SP 800-207, Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final). The reference description.
- [NIST SP 800-41 Rev. 1, Firewalls and Firewall Policy](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-41r1.pdf). Older, still a clear base.
- [NIST SP 800-81 Rev. 3, Secure DNS Deployment Guide](https://csrc.nist.gov/pubs/sp/800/81/r3/final). Published March 2026.

## Sources

Checked December 2026.

- [NIST SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf) (zero trust tenets and components)
- [NIST SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-41r1.pdf) (default deny)
- [NIST SP 800-81 Rev. 3](https://csrc.nist.gov/pubs/sp/800/81/r3/final) (DNS security)
- [CISA: Understanding and Responding to DDoS Attacks](https://www.cisa.gov/resources-tools/resources/understanding-and-responding-distributed-denial-service-attacks) (three types)
- [Wi-Fi Alliance: WPA3 technology overview](https://www.wi-fi.org/system/files/Wi-Fi_CERTIFIED_WPA3_Technology_Overview_202101.pdf) (SAE)

_Last reviewed: 2026-12_
