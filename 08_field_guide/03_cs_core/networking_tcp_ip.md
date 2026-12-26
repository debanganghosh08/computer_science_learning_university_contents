# Networking: from Ethernet to TCP and QUIC

> How bytes get from a program on one machine to a program on another, across links that lose, delay and reorder them.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Bits, numbers and text](../01_history_and_hardware/bits_and_data.md), [Operating systems](operating_systems.md) | [CS204](../../02_year_2_core_computer_science/semester_3/CS204_computer_networks/README.md), [NET301](../../03_majors/it_infrastructure_networking/year_3/NET301_routing_and_switching/README.md) |

## What it is and why it exists

A laptop in Pune asks a server in Frankfurt for a page. There is no wire between them. The request crosses Wi-Fi, a fibre to the provider, many routers run by different companies, and an undersea cable. Any step can drop or delay it.

Networking solves this in **layers**. Each layer does one job and relies on the one below.

| Layer | Job | Examples | Unit |
|---|---|---|---|
| Application | What the program means | HTTP, DNS, SSH | message |
| Transport | Program to program delivery | TCP, UDP, QUIC | segment or datagram |
| Internet | Machine to machine across networks | IP, ICMP | packet |
| Link | One hop on one local network | Ethernet, Wi-Fi | frame |

The sender wraps data in one header per layer. The receiver unwraps them in reverse.

```mermaid
flowchart LR
    A["HTTP request"] --> B["TCP header: ports, sequence number"]
    B --> C["IP header: source and destination address"]
    C --> D["Ethernet or Wi-Fi header: next device on this link"]
    D --> E["Bits on the wire or the air"]
```

## How it works

### The local hop

Each network card has a **MAC address**. On a local network, a switch learns which address is on which port and forwards frames there. To send an IP packet to a neighbour, a machine must learn its MAC address. IPv4 uses **ARP** for this: it asks the whole local network "who has this IP address?"

### IP addresses and routing

An IPv4 address is 32 bits, written `192.168.1.20`. There are only about 4.3 billion, too few for today. IPv6 uses 128 bits. Google saw more than half of its users arrive over IPv6 for the first time on 28 March 2026.

A block of addresses is written in **CIDR** form: `10.1.0.0/16` means the first 16 bits are fixed. A router keeps a table of blocks and picks the **longest matching prefix**, which is the most specific route.

```python
import ipaddress

routes = {                      # destination network -> next hop
    "0.0.0.0/0":      "internet provider",
    "10.0.0.0/8":     "company VPN",
    "10.1.0.0/16":    "data centre",
    "10.1.20.0/24":   "local switch",
}
table = [(ipaddress.ip_network(n), hop) for n, hop in routes.items()]

def lookup(address):
    ip = ipaddress.ip_address(address)
    matches = [(net, hop) for net, hop in table if ip in net]
    return max(matches, key=lambda m: m[0].prefixlen)      # longest prefix wins

for address in ("10.1.20.7", "10.1.99.7", "10.200.0.1", "93.184.215.14"):
    net, hop = lookup(address)
    print(f"{address:15} matches {str(net):13} -> {hop}")

lan = ipaddress.ip_network("192.168.1.0/26")
print(f"{lan}: mask {lan.netmask}, {lan.num_addresses - 2} usable hosts, broadcast {lan.broadcast_address}")
```

Output:

```text
10.1.20.7       matches 10.1.20.0/24  -> local switch
10.1.99.7       matches 10.1.0.0/16   -> data centre
10.200.0.1      matches 10.0.0.0/8    -> company VPN
93.184.215.14   matches 0.0.0.0/0     -> internet provider
192.168.1.0/26: mask 255.255.255.192, 62 usable hosts, broadcast 192.168.1.63
```

Between the large networks that make up the internet, routes are exchanged with **BGP**. Each network announces which address blocks it can reach. BGP largely trusts those announcements, so a wrong one can pull traffic the wrong way. Operators defend with route filtering and signed route origins (RPKI).

Every IP packet has a **TTL** (hop limit) that each router reduces by one. At zero the packet is dropped and the sender is told. `traceroute` uses this to list the routers on a path.

**NAT** (network address translation) lets many devices share one public address. Your router rewrites the private source address and port on the way out and reverses it for replies. Private ranges are `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16`. NAT is why a server inside your home cannot be reached from outside without extra setup.

### UDP and TCP

A **port** number says which program on the machine gets the data. **UDP** adds little more than ports and a checksum: packets may be lost, repeated or reordered. It suits DNS queries, voice and games, where a late packet is useless.

**TCP** gives a reliable, ordered stream of bytes. It numbers every byte, waits for acknowledgements, resends what is lost, and lets the receiver say how much it can take (**flow control**). It opens with a three-way handshake:

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: SYN, my sequence number is x
    S->>C: SYN-ACK, mine is y, I expect x+1
    C->>S: ACK, I expect y+1
    Note over C,S: Connection open, data flows both ways
    C->>S: FIN, I have finished sending
    S->>C: ACK
    S->>C: FIN
    C->>S: ACK, then wait in TIME-WAIT
```

Flood attacks abuse the half-open state after the first message. The standard defences are SYN cookies, larger queues and upstream filtering.

### Congestion control

If every sender pushed as fast as it could, router queues would overflow. So TCP keeps a **congestion window**: how much may be in flight and unacknowledged. It grows while things go well and shrinks on trouble.

```python
def reno(rounds, loss_rounds, threshold=32):
    window, history = 1, []
    for r in range(1, rounds + 1):
        history.append(window)
        if r in loss_rounds:                  # loss seen: multiplicative decrease
            threshold = max(window // 2, 2)
            window = threshold
        elif window < threshold:              # slow start: doubles every round trip
            window = min(window * 2, threshold)
        else:                                 # congestion avoidance: additive increase
            window += 1
    return history

for r, w in enumerate(reno(20, loss_rounds={10, 17}), start=1):
    print(f"{r:2} {'#' * w}")
```

Output:

```text
 1 #
 2 ##
 3 ####
 4 ########
 5 ################
 6 ################################
 7 #################################
 8 ##################################
 9 ###################################
10 ####################################
11 ##################
12 ###################
13 ####################
14 #####################
15 ######################
16 #######################
17 ########################
18 ############
19 #############
20 ##############
```

This sawtooth is the classic **Reno** shape. **CUBIC**, the default on Linux, Windows and Apple systems, grows along a cubic curve that suits fast, long paths. **BBR** takes another approach: it estimates the path's bandwidth and round-trip time and paces to that model, instead of treating loss as the main signal. Its version 3 is still an experimental IETF draft.

### QUIC

TCP's ordering has a cost. If one packet is lost, everything behind it waits, even data for an unrelated file on the same connection. This is **head-of-line blocking**.

**QUIC** (RFC 9000) runs over UDP and carries several independent streams, so a loss stalls only the stream it belongs to. It builds in TLS 1.3 encryption, so setup takes fewer round trips. A connection is identified by an ID rather than by addresses, so it can survive your phone moving from Wi-Fi to mobile data. HTTP/3 runs on it.

## Worked example

**Latency or bandwidth: which limits you?** A new connection starts with a small window, commonly 10 segments, and doubles each round trip. This model adds one round trip for the handshake and ignores loss and encryption.

```python
SEGMENT = 1460                      # bytes of data per packet
INITIAL_WINDOW = 10                 # segments, from RFC 6928

def fetch_time(size, rtt_ms, mbit_per_s):
    window, sent, rounds = INITIAL_WINDOW, 0, 0
    pipe = mbit_per_s * 1_000_000 / 8 * rtt_ms / 1000 / SEGMENT      # segments that fill the link
    segments = -(-size // SEGMENT)
    while sent < segments:
        sent += window
        rounds += 1
        window = min(window * 2, max(int(pipe), INITIAL_WINDOW))     # slow start, no loss
    return rtt_ms * (1 + rounds)                                    # 1 extra for the handshake

print("size      link            RTT     time")
for size, label in ((100_000, "100 KB"), (100_000_000, "100 MB")):
    for mbit, rtt in ((50, 200), (500, 200), (50, 20)):
        print(f"{label:8}  {mbit:4} Mbit/s   {rtt:4} ms   {fetch_time(size, rtt, mbit):8.0f} ms")
```

Output:

```text
size      link            RTT     time
100 KB      50 Mbit/s    200 ms        800 ms
100 KB     500 Mbit/s    200 ms        800 ms
100 KB      50 Mbit/s     20 ms         80 ms
100 MB      50 Mbit/s    200 ms      17400 ms
100 MB     500 Mbit/s    200 ms       3600 ms
100 MB      50 Mbit/s     20 ms      16200 ms
```

For the small file, ten times the bandwidth changes nothing, but a tenth of the round-trip time makes it ten times faster. For the large file, bandwidth matters most. A web page is made of many small files, which is why servers are placed near users and connections are reused.

**How corruption is detected.** IP, TCP and UDP use a 16-bit checksum: add the data as 16-bit words, fold the carries back, invert.

```python
def internet_checksum(data):
    if len(data) % 2:
        data += b"\x00"
    total = sum(int.from_bytes(data[i:i + 2], "big") for i in range(0, len(data), 2))
    while total > 0xFFFF:                               # fold carries back in
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF

message = bytes.fromhex("0001 f203 f4f5 f6f7")          # the example in RFC 1071
check = internet_checksum(message)
print(f"checksum: {check:04x}")
received = message + check.to_bytes(2, "big")
print("intact message verifies:", internet_checksum(received) == 0)
damaged = bytes([received[0] ^ 0x04]) + received[1:]    # one flipped bit
print("damaged message verifies:", internet_checksum(damaged) == 0)
```

Output:

```text
checksum: 220d
intact message verifies: True
damaged message verifies: False
```

It catches accidents, not attackers. Anyone who changes data on purpose can recompute it. Protection against tampering needs cryptography, which TLS provides.

## Where it is used

- **Every distributed program.** A database query, a microservice call and a video stream all sit on these layers.
- **Cloud networks** use the same ideas in software: CIDR blocks, route tables, NAT gateways and firewalls. See [Cloud networking](../05_cloud_and_operations/cloud_networking.md).
- **Data centres** have tiny round trips and heavy fan-in, where TCP's assumptions fit less well. This drives work on other transports.
- **Troubleshooting** uses a small kit. On Linux:

```bash
ip route                      # which way will packets go?
ping -c 3 example.com         # reachable, and round-trip time (some hosts block ping)
traceroute example.com        # which routers are on the path?
ss -tlnp                      # which programs are listening on which ports?
curl -v https://example.com   # the whole exchange, step by step
sudo tcpdump -ni any port 53  # watch real packets (your own machine or with permission)
```

Capture or probe only networks you own, or have written permission to test. To practise safely, use a legal lab such as TryHackMe, Hack The Box or OverTheWire. Defences are covered in [Network security](../08_security/network_security.md).

## Choices and trade-offs

| You need | Use | Because |
|---|---|---|
| Every byte, in order | TCP | It is everywhere and well understood |
| Lowest delay, loss acceptable | UDP | No waiting for resends |
| Many independent streams, changing networks | QUIC | No cross-stream blocking, migration |
| Request and response between services | HTTP or gRPC on top | Tooling, load balancers, tracing |

Do not invent your own reliable protocol over UDP without a strong reason. Loss recovery and congestion control are hard to get right.

## Common mistakes

1. **Treating TCP as messages.** It is a byte stream. One `send` may arrive as three reads, or two sends as one. Frame your messages with a length or a delimiter.
2. **No timeouts.** A peer can vanish silently, and a read may then wait for a very long time. Set connect and read timeouts.
3. **A new connection for every request.** You pay the handshake and slow start each time. Pool and reuse connections.
4. **Binding to `127.0.0.1` in a container or VM** and wondering why nothing outside can connect. The service must listen on the outside interface, with a firewall controlling who may.
5. **Blaming "the network" without measuring.** Separate DNS time, connect time, server time and transfer time first.

## What strong engineers know

- **Round trips are the unit of web performance.** Light in fibre takes time, and no upgrade removes it. Count the round trips in your design, then remove some or move the server closer.
- **Ordering is a choice with a price.** Any strictly ordered stream lets one lost item delay all the later ones. The same effect appears in message queues and database logs, far from TCP.
- **Full buffers hurt more than loss.** Large router queues delay every packet long before anything is dropped, called bufferbloat. That is why video calls break up during a big upload even on a fast link.
- **A client often cannot tell a lost request from a lost reply.** The server may have done the work. Retries are only safe when the operation is idempotent, meaning doing it twice has the same effect as once.
- **Small path problems look like application bugs.** A connection that works for small requests and hangs for large ones often points to a packet size limit (MTU) on some hop, with the "too big" messages being blocked.

## Practice

1. **Subnet by hand (30 min).** Split `192.168.10.0/24` into four equal blocks. Write each range and broadcast address, then check with `ipaddress`. *Done when* all four match.
2. **A framed echo protocol (1 hour).** Write a server and client on your own machine that send a 4-byte length before each message. *Done when* a 1 MB message and two tiny back-to-back messages both arrive intact.
3. **Add timeouts to the model (2 hours).** Extend the Reno simulation so a severe loss resets the window to 1. Compare total data sent over 100 rounds at different loss rates. *Done when* you can explain why loss hurts long paths more.

## Check yourself

<details><summary>1. A packet's destination is 10.1.20.7 and the table has /8, /16 and /24 routes that all match. Which is used?</summary>

The /24. Longest prefix match picks the most specific route.
</details>

<details><summary>2. Why does the handshake need three messages and not two?</summary>

Each side must choose a starting sequence number and hear it acknowledged. The third message confirms to the server that the client received its number and really is there.
</details>

<details><summary>3. A download over a 1 Gbit/s link to a far server reaches only a fraction of that. Give two likely reasons.</summary>

Loss on the path keeps the congestion window small, or the receive window or buffer is smaller than bandwidth times round-trip time. Either limits the data in flight.
</details>

<details><summary>4. Why did QUIC build on UDP instead of creating a new IP protocol?</summary>

Home routers, firewalls and operating system kernels already pass UDP. A new protocol number would be dropped on many paths, and building in user space allows faster updates.
</details>

<details><summary>5. A checksum passes. Is the data safe from modification?</summary>

No. It detects many accidental errors only. An attacker can change the data and recompute it. Integrity against attackers needs a cryptographic mechanism such as TLS.
</details>

## Watch and read

- [It's time to replace TCP in the datacenter](https://www.youtube.com/watch?v=o2HBHckrdQc), John Ousterhout, Netdev 0x16. A sharp critique, and a good way to learn what TCP assumes.
- [A new way to look at networking](https://www.youtube.com/watch?v=8Z685OF-PS8), Van Jacobson, Google Tech Talk, 2006. History and ideas from one of the authors of congestion control.
- [Beej's Guide to Network Programming](https://beej.us/guide/bgnet/). Sockets in C, step by step.

## Sources

Checked December 2026.

- [RFC 9293: Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc9293.html) (handshake, ports, TIME-WAIT)
- [RFC 9000: QUIC](https://www.rfc-editor.org/rfc/rfc9000.html) (streams, handshake, connection migration)
- [RFC 9438: CUBIC](https://www.rfc-editor.org/info/rfc9438) (the algorithm and its adoption)
- [IETF draft: BBR congestion control](https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-07.html) (model-based control, experimental status, November 2026)
- [RFC 6928: Increasing TCP's initial window](https://www.rfc-editor.org/info/rfc6928) (10 segments)
- [RFC 1071: Computing the Internet checksum](https://www.rfc-editor.org/rfc/rfc1071.html) (the worked bytes)
- [RFC 1918: Address allocation for private internets](https://www.rfc-editor.org/rfc/rfc1918) (private ranges)
- [RFC 4271: BGP-4](https://www.rfc-editor.org/info/rfc4271) (routing between networks)
- [Internet Society Pulse: IPv6 reaches a majority](https://pulse.internetsociety.org/blog/18-years-later-ipv6-reaches-majority) (Google's figure for March 2026)

_Last reviewed: 2026-12_
