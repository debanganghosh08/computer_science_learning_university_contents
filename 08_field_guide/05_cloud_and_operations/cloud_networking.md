# Cloud networking: VPCs, load balancers and CDNs

> Your own private network inside a provider's data centres, plus the doors that let traffic in and out.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Networking](../03_cs_core/networking_tcp_ip.md), [Cloud computing](cloud_fundamentals.md) | [CLD304](../../03_majors/cloud_engineering/year_3/CLD304_cloud_networking_vpcs_dns_load_balancing/README.md) |

## What it is and why it exists

You put your web server and your database in the cloud. The web server must be reachable by anyone. The database must be reachable by the web server and nobody else. Thousands of other customers are running on the same physical hardware.

A **virtual private cloud (VPC)** solves this. It is a network that exists in software, with addresses you choose, that is isolated from other customers. Azure calls it a virtual network (VNet). Inside it you decide which parts can reach the internet, which parts can reach each other, and where traffic is spread and cached.

There is no physical router with your name on it. The provider's servers wrap your packets and deliver them to the right machine using a directory of who is where. That is why a "router" in a VPC never appears as a box you can log in to.

## How it works

### Addresses and CIDR

An IPv4 address is 32 bits. **CIDR notation** such as `10.20.0.0/16` means "the first 16 bits are fixed". The rest are yours, so a `/16` holds 2^16 = 65,536 addresses and a `/24` holds 256. A larger number after the slash means a smaller block.

Use the private ranges `10.0.0.0/8`, `172.16.0.0/12` or `192.168.0.0/16`. Pick a block that does not clash with any network you may later connect to: another VPC, the office, a partner.

A **subnet** is a slice of the VPC's block. Providers keep a few addresses in each one:

| Provider | Kept in each IPv4 subnet | A subnet is tied to |
|---|---|---|
| AWS | 5 (first four and last) | One zone. Sizes from /16 to /28 |
| Azure | 5 (first four and last) | A region, spanning its zones. Smallest is /29 |
| Google Cloud | 4 (first two and last two, in the primary range) | One region. The VPC itself is global |

### Routes: public and private subnets

Each subnet follows a **route table**: a list of "traffic for these addresses goes there". When several entries match, the most specific one wins. This is **longest prefix match**.

In AWS, a subnet is **public** only because its route table has a route to an **internet gateway**. A **private** subnet has no such route. To let private machines download updates, you send their internet traffic to a **NAT gateway**. It swaps their private address for its own, and replies come back through it. Nobody outside can start a connection inward.

```mermaid
flowchart TD
    U["Users on the internet"] --> IG["Internet gateway"]
    subgraph V["VPC 10.20.0.0/16"]
        LB["Load balancer in public subnets"] --> APP["Application servers in private subnets"]
        APP --> DB["Database in isolated subnets"]
        APP --> NAT["NAT gateway"]
    end
    IG --> LB
    NAT --> IG
```

The NAT gateway sits in a public subnet in this picture. A standard AWS NAT gateway lives in one zone, so people create one per zone. AWS also offers a regional mode that spreads across zones by itself.

### Firewalls in the cloud

AWS has two layers. Azure and Google Cloud have similar rules under other names.

| | Security group | Network ACL |
|---|---|---|
| Attached to | A network interface (a server, a database) | A subnet |
| State | **Stateful**: replies are allowed automatically | **Stateless**: you allow both directions |
| Rules | Allow only | Allow and deny |
| Typical use | Your main control | A coarse extra guard |

A security group can name another security group as its source: "the database accepts port 5432 from the application group". That keeps working when servers are replaced and their addresses change.

### Load balancers

A **load balancer** accepts connections and spreads them over healthy servers. It runs **health checks** and stops sending traffic to servers that fail them.

| | Layer 4 (transport) | Layer 7 (application) |
|---|---|---|
| Sees | IP addresses and ports | HTTP paths, headers, cookies |
| AWS name | Network Load Balancer | Application Load Balancer |
| Can do | Any TCP or UDP protocol, very high volume | Route `/api` and `/images` differently, redirect, authenticate |
| Choose it for | Databases, games, custom protocols | Websites and APIs |

### CDNs

A **content delivery network (CDN)** keeps copies of your files in edge locations near users. DNS sends each user to a nearby one. [DNS, HTTP and TLS](../03_cs_core/dns_http_tls.md) explains how names, caching headers and certificates work.

```mermaid
sequenceDiagram
    participant U as User in Guwahati
    participant E as Nearby edge location
    participant O as Origin in another city
    U->>E: GET /poster.jpg
    E->>E: Look up the cache key, miss
    E->>O: GET /poster.jpg
    O-->>E: File, with Cache-Control max-age
    E-->>U: File
    U->>E: GET /poster.jpg again
    E-->>U: File from the edge, origin not called
```

The **cache key** is what the edge uses to decide whether two requests want the same thing. By default it is small, mainly the host name and path. Every extra header or query string you add to it lowers the hit rate. See [Caching](../04_software_engineering/caching.md) for the general ideas.

### Connecting networks privately

- **Peering** joins two VPCs so they use private addresses. Their ranges must not overlap. It is not **transitive**: if A peers with B and B with C, A still cannot reach C.
- **A transit hub** (AWS Transit Gateway) connects many VPCs and offices through one place.
- **Private endpoints** (AWS PrivateLink and similar) put one service, yours or the provider's, on a private address inside your VPC, with no internet path and no peering of whole networks.
- **VPN or a dedicated line** connects your own building or data centre.

### What data movement costs

Data coming in from the internet is usually free. Data going **out** (called **egress**) is charged, and so is some traffic that never leaves the provider:

- between zones, which AWS charges in each direction for virtual machines and several other services
- between regions
- through a NAT gateway, which charges per hour and per gigabyte processed
- public IPv4 addresses, which AWS charges for as well

Prices change, so read the current [EC2 pricing page](https://aws.amazon.com/ec2/pricing/on-demand/) and [VPC pricing page](https://aws.amazon.com/vpc/pricing/). In AWS, a **gateway endpoint** to S3 or DynamoDB has no additional charge and keeps that traffic off the NAT gateway.

## Worked example

**Plan the addresses before you create anything.** Python's `ipaddress` module does the arithmetic. This planner places the biggest blocks first, so no space is wasted on alignment, and then checks your networks for clashes.

```python
import ipaddress as ip

AWS_RESERVED = 5                                  # addresses AWS keeps in every subnet

def plan(vpc, wanted):
    """Place subnets one after another, biggest first, each on its own boundary."""
    vpc, placed = ip.ip_network(vpc), []
    cursor = int(vpc.network_address)
    for name, prefix in sorted(wanted, key=lambda w: (w[1], w[0])):
        size = 2 ** (32 - prefix)
        cursor = (cursor + size - 1) // size * size        # round up to a boundary
        net = ip.ip_network((cursor, prefix))
        if not net.subnet_of(vpc):
            raise ValueError(f"{name} does not fit in {vpc}")
        placed.append((name, net))
        cursor += size
    return placed

def overlaps(networks):
    items = [(name, ip.ip_network(cidr)) for name, cidr in networks]
    return [(a, b) for i, (a, x) in enumerate(items)
            for b, y in items[i + 1:] if x.overlaps(y)]

wanted = [("public-zone-a", 24), ("public-zone-b", 24),
          ("app-zone-a", 20), ("app-zone-b", 20),
          ("db-zone-a", 26), ("db-zone-b", 26)]

for name, net in plan("10.20.0.0/16", wanted):
    print(f"{name:<15}{str(net):<18}{net.num_addresses - AWS_RESERVED:>5} usable")

estate = [("prod", "10.20.0.0/16"), ("staging", "10.30.0.0/16"),
          ("office", "10.20.128.0/17"), ("partner", "192.168.0.0/16")]
for a, b in overlaps(estate):
    print(f"cannot connect: {a} and {b} use the same addresses")
```

Output:

```text
app-zone-a     10.20.0.0/20       4091 usable
app-zone-b     10.20.16.0/20      4091 usable
public-zone-a  10.20.32.0/24       251 usable
public-zone-b  10.20.33.0/24       251 usable
db-zone-a      10.20.34.0/26        59 usable
db-zone-b      10.20.34.64/26       59 usable
cannot connect: prod and office use the same addresses
```

The application subnets are the big ones, because servers and containers use up addresses fast. In many [Kubernetes](kubernetes_networking_storage.md) setups every pod takes a VPC address.

**Follow a packet through three route tables.** This is the same rule the cloud applies.

```python
import ipaddress as ip

def route(table, destination):
    """The most specific route (longest prefix) wins."""
    address = ip.ip_address(destination)
    matches = [(ip.ip_network(cidr), target) for cidr, target in table
               if address in ip.ip_network(cidr)]
    if not matches:
        return "no route, packet dropped"
    net, target = max(matches, key=lambda m: m[0].prefixlen)
    return f"{target} (matched {net})"

public = [("10.20.0.0/16", "local"), ("0.0.0.0/0", "internet gateway")]
private = [("10.20.0.0/16", "local"), ("10.30.0.0/16", "peering to staging"),
           ("0.0.0.0/0", "NAT gateway")]
database = [("10.20.0.0/16", "local")]

for name, table in [("public", public), ("private", private), ("database", database)]:
    for destination in ["10.20.4.9", "10.30.1.1", "93.184.216.34"]:
        print(f"{name:<9}{destination:<15}{route(table, destination)}")
```

Output:

```text
public   10.20.4.9      local (matched 10.20.0.0/16)
public   10.30.1.1      internet gateway (matched 0.0.0.0/0)
public   93.184.216.34  internet gateway (matched 0.0.0.0/0)
private  10.20.4.9      local (matched 10.20.0.0/16)
private  10.30.1.1      peering to staging (matched 10.30.0.0/16)
private  93.184.216.34  NAT gateway (matched 0.0.0.0/0)
database 10.20.4.9      local (matched 10.20.0.0/16)
database 10.30.1.1      no route, packet dropped
database 93.184.216.34  no route, packet dropped
```

Look at the second line. The public subnet has no peering route, so a private staging address falls through to the default route and goes nowhere useful. Peering needs routes added on **both** sides, in every table that should use it.

## Where it is used

- **Three-tier web apps.** Load balancer in public subnets, application in private ones, database isolated.
- **Static sites and media.** Object storage behind a CDN, with no servers to run.
- **Offices and hospitals** connecting old on-site systems to cloud services over a VPN or dedicated line.
- **Selling a service to other companies.** A private endpoint lets a customer reach your API without either side opening its network.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| One large VPC | Simple routing | A mistake or a breach reaches further |
| A VPC per environment | Clear isolation | Connections to manage between them |
| Peering | Direct and simple for a few networks | The number of links grows fast, and no transit |
| Transit hub | One place for routes and inspection | An extra hop, a component and its charges |
| Layer 7 load balancer | Smart routing, one entry for many services | HTTP and gRPC only |
| CDN in front | Less delay, less load on the origin | Cache rules to get right, stale content risk |

Skip most of this for a small project. A managed platform or a serverless function gives you a public HTTPS address without a VPC to design.

## Common mistakes

1. **Using the same CIDR block everywhere.** It works until two networks must be connected, and then renumbering is very painful.
2. **Subnets that are too small.** A `/26` holds 59 machines on AWS. Containers, load balancers and databases all take addresses, and AWS does not let you resize an existing address block.
3. **A security group open to `0.0.0.0/0` on a database or SSH port.** Allow only the group or address range that needs it, and reach machines through the provider's session service (such as [AWS Session Manager](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager.html), which needs no open inbound port).
4. **One NAT gateway for all zones.** If its zone fails, every private subnet loses outbound access, and traffic from other zones crosses zones every day.
5. **Caching private pages at the CDN.** If the cache key ignores who the user is, one person's page can be served to another. Mark private responses `Cache-Control: private` or `no-store`.
6. **Health checks that are too deep or too shallow.** A check that only returns "200" hides a broken app. A check that fails whenever the database is slow removes every server at once.

## What strong engineers know

- **Debug in layers, in order.** Is there a route there? Is there a route back? Do the security group and network ACL allow it, both ways for the stateless one? Is anything listening? **Flow logs** record accepted and rejected connections, so you can see where packets stop.
- **Address planning is the hardest thing to change.** Keep one shared list of every block in the organisation, leave large gaps, and hand out ranges from it. A small planner like the one above, run in CI, catches clashes before they exist.
- **Cross-zone traffic is a design choice.** Spreading across zones buys resilience and adds transfer charges and a little delay. Chatty services can be configured to prefer the same zone, with the others as fallback.
- **The NAT gateway is where surprise bills hide.** Pulling container images or writing logs to provider services through it adds processing charges to traffic that could have used a private endpoint.
- **Private does not mean safe.** Being inside the VPC is not proof of identity. Require authentication and encryption between services as well, as the [security page](../08_security/cloud_and_container_security.md) explains.

## Practice

1. **Grow the plan (30 min).** Add a third zone and a `/22` for containers in each. *Done when* the planner places everything and you can say how much of the `/16` is still free.
2. **Simulate a security group (1 hour).** Write `allowed(rules, source_ip, port)` with allow-only rules where a source can be a CIDR block or a group name. *Done when* the database accepts the app group on 5432 and refuses your home address.
3. **Draw your own network (2 hours).** For a three-tier app in two zones, draw every subnet, route table and security group rule. *Done when* you can trace a user request and a database backup from start to end, and mark each hop that costs money.

## Check yourself

<details><summary>1. How many usable addresses does a /28 subnet give you on AWS?</summary>

A /28 has 16 addresses. AWS keeps 5, so 11 are usable.
</details>

<details><summary>2. A server in a private subnet must download packages. What does it need, and can the internet now connect to it?</summary>

A route to a NAT gateway. The internet cannot start connections to it, because NAT only lets replies to outgoing connections back in.
</details>

<details><summary>3. VPC A peers with B, and B peers with C. Can A reach C?</summary>

No. Peering is not transitive. Peer A with C directly, or use a transit hub.
</details>

<details><summary>4. You allow incoming port 443 on a network ACL, but requests still fail. Why might that be?</summary>

A network ACL is stateless. The replies leave on temporary high-numbered ports, and outbound rules must allow them. A security group would have allowed them automatically.
</details>

<details><summary>5. You add a random query string to every image URL and include query strings in the cache key. What happens to the CDN?</summary>

Every request has a new key, so almost every request misses and goes to the origin. You pay for a CDN and get little from it.
</details>

## Watch and read

- [Another Day, Another Billion Packets](https://www.youtube.com/watch?v=3qln2u1Vr2E), Eric Brandwine, AWS re:Invent 2015. How a VPC works underneath, and why normal routers could not do it.
- [How AWS Minimizes the Blast Radius of Failures](https://www.youtube.com/watch?v=swQbA4zub20), Peter Vosshall, AWS re:Invent 2018. Why zones are kept independent.
- [AWS: How Elastic Load Balancing works](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html). Nodes, zones and cross-zone balancing.
- [AWS: How CloudFront delivers content](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html). Edge locations and regional caches.

## Sources

Checked December 2026.

- [AWS: Subnet CIDR blocks](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html) and [VPC CIDR blocks](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html)
- [Microsoft: Azure Virtual Network frequently asked questions (FAQ)](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-faq) and [What is Azure Virtual Network?](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview)
- [Google Cloud: Subnets](https://docs.cloud.google.com/vpc/docs/subnets)
- [AWS: How route priority works](https://docs.aws.amazon.com/vpc/latest/userguide/route-tables-priority.html) and [Enable internet access for a VPC using an internet gateway](https://docs.aws.amazon.com/vpc/latest/userguide/VPC_Internet_Gateway.html)
- [AWS: NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-nat-gateway.html), [Regional NAT gateways for automatic multi-AZ expansion](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) and [Pricing for NAT gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-pricing.html)
- [AWS: Infrastructure security in Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html)
- [AWS: What is an Application Load Balancer?](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/introduction.html) and [What is a Network Load Balancer?](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/introduction.html), with [Authenticate users using an Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/listener-authenticate-users.html)
- [AWS: Understand the cache key](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html)
- [AWS: How VPC peering connections work](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html), [What is AWS Transit Gateway for Amazon VPC?](https://docs.aws.amazon.com/vpc/latest/tgw/what-is-transit-gateway.html) and [What is AWS PrivateLink?](https://docs.aws.amazon.com/vpc/latest/privatelink/what-is-privatelink.html)
- [AWS: Gateway endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html)
- [Amazon EC2 On-Demand Pricing](https://aws.amazon.com/ec2/pricing/on-demand/) and [Amazon VPC pricing](https://aws.amazon.com/vpc/pricing/) (data transfer and address charges)
- [AWS: Logging IP traffic using VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html) and [Flow log records](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html)

_Last reviewed: 2026-12_
