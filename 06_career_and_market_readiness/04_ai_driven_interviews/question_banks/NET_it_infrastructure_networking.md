# NET · IT Infrastructure and Networking: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [NET role page](../../01_market_map/roles/NET_it_infrastructure_networking.md) · [IT Infrastructure and Networking major](../../../03_majors/it_infrastructure_networking/README.md) | NG → Mid → Sr | [Mock kit 4.9](../how_to_run_a_mock_with_any_llm.md#49-cloud-and-sre-incident-60-minutes) · [Mock kit 4.3](../how_to_run_a_mock_with_any_llm.md#43-system-design-60-minutes) · [Day 5 simulation](../simulation_days.md#5-day-5-cloud-engineer--site-reliability-engineer-mid-level) | [Rubrics](../rubrics.md), especially sections 6 and 7 |

Infrastructure and network interviews are won on method. Interviewers hand you a broken network and listen to how you narrow it: what you check first, which command you would run and what its output would rule out, when you stop guessing and capture a packet. Memorised facts matter (OSPF states, the BGP best-path order, Kerberos, subnetting) because they are the vocabulary, but the hiring decision usually comes from one troubleshooting round and one design round. AI tools now draft configurations and correlate alerts, so expect a question on when you would trust them in a change window.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Screen or online test | 30–60 min | Fundamentals: OSI and TCP/IP, subnetting, DNS, DHCP, NAT, routing | AI-off and timed; subnetting almost always AI-off | Kit 4.1 with a networking QUESTION |
| Fundamentals deep dive | 45–60 min | OSPF and BGP behaviour, switching and STP, Active Directory and Kerberos, explained aloud | AI-off | Kit 4.9 (short) |
| Troubleshooting scenario | 45–60 min | A structured method with named commands; the strongest predictor for network and NOC roles | AI-off | Kit 4.9 |
| Practical lab | 60–120 min | Configure or fix devices in an emulator (Packet Tracer, CML, GNS3, containerlab), or write a small script | Varies; automation tasks increasingly AI-allowed and judged on your review | Kit 4.1 or 4.2 |
| Design round (mid and senior) | 60 min | Campus, branch WAN, data-centre fabric, segmentation or a migration, with numbers and failure modes | AI-off | Kit 4.3 |
| Process and operations | 30–45 min | Change management, incident handling, documentation, on-call | AI-off | Kit 4.12 |
| Behavioural | 45 min | An outage you handled, a change that went wrong, a migration you planned | AI-off | Kit 4.11 |

**Level differences.** NG: fundamentals, subnetting speed, one clean troubleshooting method. Mid: the troubleshooting and lab rounds decide the offer, plus automation for NetDevOps roles. Sr: design, migration sequencing, change-risk judgement and the business case; architect loops add a stakeholder role-play.

**Certifications** are used as screens here more than in most software roles, especially at services firms and vendor partners (CCNA, Network+, CCNP, JNCIA, AZ-802, CWNA, ITIL). The [major's section 7](../../../03_majors/it_infrastructure_networking/README.md#7-certifications-worth-having-optional-never-required) gives honest notes; a lab you can break and explain still outperforms a badge.

## 2. How to use this bank

Answer aloud with a timer, then open the guide. For troubleshooting questions, name the command *and* what each possible output would rule out — that is what is being scored. Run any question as a mock by adding `QUESTION: <text>` to brief 4.9, which plays the environment and reveals output only when you ask. Build a lab you can break: containerlab, CML, GNS3, EVE-NG or Packet Tracer, plus one Windows Server and one Linux virtual machine.

## 3. Questions

### Addressing and fundamentals

**Q1 · NG · You have 10.40.0.0/16 for a branch with 300 wired users, 400 wireless clients, 40 phones, 12 cameras and point-to-point links. Subnet it aloud, no calculator.**

<details><summary>Answer guide</summary>

- **Testing:** subnetting fluency and address-plan thinking; timed and AI-off almost everywhere.
- **Strong answer:** show the method: 300 users need a /23 (510 usable), wireless a /23, phones a /26, cameras a /28, point-to-point links /31 or /30. Then the part that distinguishes an engineer from a calculator: leave growth room, make the plan summarisable so one route per site is advertised, keep the same scheme at every branch so the third octet always means the same thing, and reserve a block for infrastructure and loopbacks. Record it in the source of truth before configuring. For IPv6: a /64 per segment from the site's /56 or /48, and never subnet below /64.
- **Common mistakes:** sizing exactly to today's count; a different scheme at every branch, which makes summarisation and firewall rules impossible.
- **Follow-ups:** two branches have overlapping ranges and must now talk to each other. Options?
</details>

**Q2 · NG · A laptop boots on the corporate LAN and loads an intranet page. Name the exchanges in order.**

<details><summary>Answer guide</summary>

- **Testing:** whether the stack is a real model in your head.
- **Strong answer:** link up, then 802.1X authentication if NAC is enforced (EAP through the switch to RADIUS, which also decides the VLAN); DHCP discover/offer/request/ack, relayed to the server, returning address, mask, gateway, DNS and options; ARP for the gateway (neighbour discovery for IPv6); DNS query to the resolver, possibly conditional-forwarded to an internal zone; TCP handshake, routed by the gateway; TLS handshake with certificate validation against the internal CA the device trusts; HTTP request and response. On a domain-joined machine add DNS service-record lookups to find a domain controller, Kerberos AS and TGS exchanges, then the service ticket to the web server. Each step is a place to look when it fails.
- **Common mistakes:** jumping straight to HTTP; forgetting DNS and DHCP are themselves services that fail.
- **Follow-ups:** which steps break if the DHCP relay is misconfigured, and how does the symptom look to the user?
</details>

**Q3 · NG · An OSPF neighbour is stuck in ExStart/Exchange. What causes that, and how do you confirm?**

<details><summary>Answer guide</summary>

- **Testing:** adjacency states as a diagnostic ladder.
- **Strong answer:** the classic cause is an MTU mismatch, because database description packets cannot be exchanged; also duplicate router IDs, or a unicast problem after multicast hellos worked. Confirm with neighbour output and interface MTU on both ends, plus a large ping with the do-not-fragment bit set to find the real path MTU. Know the ladder: Down → Init (hello seen, not acknowledged: one-way link or an ACL) → 2-Way (normal for non-designated routers) → ExStart/Exchange (MTU, duplicate ID) → Loading → Full. Flapping between Full and Down points at timers, instability or CPU. Mismatched hello and dead timers, area IDs, authentication or network types prevent adjacency entirely ([RFC 2328](https://www.rfc-editor.org/rfc/rfc2328.html)).
- **Common mistakes:** restarting the process instead of reading the state; changing timers on one side.
- **Follow-ups:** the adjacency comes up but a route is missing. Where do you look?
</details>

**Q4 · Mid · Give the BGP best-path order, then say which attribute steers outbound and inbound traffic, and why inbound is harder.**

<details><summary>Answer guide</summary>

- **Testing:** policy control rather than recitation.
- **Strong answer:** highest weight (vendor-local), highest local preference, locally originated, shortest AS path, lowest origin type, lowest MED, eBGP over iBGP, lowest IGP metric to the next hop, then tie-breakers (oldest route, lowest router ID, lowest neighbour address) ([RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html)). Outbound is easy because you decide: local preference on routes from the preferred provider. Inbound is hard because the other side decides: AS-path prepending, MED to a single upstream, communities the provider publishes, or more specific prefixes — the blunt instrument that leaks. Add the operational layer: prefix lists and maximum-prefix limits on every peer, RPKI origin validation ([RFC 6811](https://www.rfc-editor.org/rfc/rfc6811.html)), and a filter-first discipline — a missing filter caused the 2022 Rogers outage ([CRTC review summary](https://mobilesyrup.com/2024/07/05/july-2022-rogers-outage-report-crtc/)) and a withdrawal of its own routes took Facebook's estate off the internet in 2021 ([Meta Engineering](https://engineering.fb.com/2021/10/04/networking-traffic/outage/)).
- **Common mistakes:** reciting the list with no idea which knob to turn.
- **Follow-ups:** your provider ignores MED. What is left?
</details>

**Q5 · NG · Why does spanning tree exist, what does a loop look like from monitoring, and which features protect the edge?**

<details><summary>Answer guide</summary>

- **Testing:** layer-2 fundamentals, still a top screen question.
- **Strong answer:** Ethernet has no hop count, so a loop multiplies broadcast and unknown-unicast frames until links and CPUs saturate; spanning tree blocks ports to leave one active path. Symptoms: sudden high broadcast rates on several ports, MAC addresses flapping between ports, control-plane starvation, everything in a VLAN down at once, and routing flaps as a secondary effect. Edge protection: PortFast with BPDU guard so a user port never participates and shuts down if BPDUs appear, root guard towards other switches, loop guard on fibre pairs, storm control, and a deliberately pinned root bridge rather than one won by the lowest MAC address. The architectural answer: modern fabrics route at the leaf and use an overlay instead of stretching layer 2 (Q16).
- **Common mistakes:** "we use Rapid STP so loops are fine"; leaving root election to chance.
- **Follow-ups:** a user plugs an unmanaged switch under their desk and the floor goes down. Which control failed?
</details>

**Q6 · Mid · A new firewall is in the path and one application breaks while everything else works. How does asymmetric routing produce that, and how do you confirm it?**

<details><summary>Answer guide</summary>

- **Testing:** reasoning about stateful devices in a routed path.
- **Strong answer:** a stateful firewall forwards only packets belonging to a session it saw begin. If the forward path crosses the firewall and the return path does not, the firewall sees out-of-state packets and drops them, so sessions fail or hang; long-lived connections and non-default ports expose it first, while short flows on a symmetric path look fine. Confirm by mapping both directions: traceroute from each side, routing tables on each hop, the firewall's session table and its out-of-state drop counters, and simultaneous captures at both edges. Fix by making the path symmetric (metrics, source-based decisions, policy routing), placing the firewall where both directions must pass, or designing one way in and out of the segment.
- **Common mistakes:** adding permit rules until it works; blaming the application.
- **Follow-ups:** the same symptom but the firewall shows no drops. What else looks like this?
</details>

### Troubleshooting method

**Q7 · NG · "Users at one branch cannot reach the ERP application. Everything else is fine." Walk me through it.**

<details><summary>Answer guide</summary>

- **Testing:** the single most important round for network and NOC roles.
- **Strong answer:** scope first, then layers. Scope: all users at the branch or some, all applications or only this one, when it started, what changed (change records, not memory), and whether anyone at another site can reach it — that bounds the problem to the branch, the path or the application. Then test along the path with a stated hypothesis each time: address, mask and gateway; gateway reachable; name resolves to the expected address; TCP port open from the branch and from head office (a successful ping with a failed port means a filter, not a route); traceroute from both ends; firewall and proxy logs; the application's own health. Say the interpretation aloud ("if DNS returns the old address, the branch is using a stale conditional forwarder"). Close properly: mitigate if users are down, then root cause, then the preventive change, then fix the documentation that misled you.
- **Common mistakes:** starting with a configuration change; not asking what changed; declaring success when one user works.
- **Follow-ups:** DNS resolves and the port is open from head office but closed from the branch. Next step?
</details>

**Q8 · Mid · A WAN link shows about 2% packet loss at random times. Find it.**

<details><summary>Answer guide</summary>

- **Testing:** working with intermittent evidence.
- **Strong answer:** make it observable: continuous measurement (an IP SLA or synthetic probe, or hop-by-hop statistics) from both ends over hours, correlated with interface counters (input errors, CRC, discards, per-queue drops) and short-interval utilisation, because five-minute averages hide microbursts. Then separate causes: physical (CRC and input errors on one interface, dirty fibre, duplex mismatch), congestion (output drops correlating with peak — a queueing and shaping problem), provider (loss that appears beyond your hand-off and persists on later hops), control plane (loss coinciding with CPU spikes), and policing (loss starting exactly at a contracted rate). ICMP replies are generated by the control plane, so loss *at* a hop with none after it is usually rate-limiting, not a fault. Raise the provider ticket with data, not with "it's slow".
- **Common mistakes:** concluding from a single traceroute; blaming the provider without counters.
- **Follow-ups:** the loss happens only at 09:05 on weekdays. What does that suggest?
</details>

**Q9 · Mid · A copy between Mumbai and Frankfurt achieves 8 Mbps on a 100 Mbps link with 160 ms round-trip time. Why, and what helps?**

<details><summary>Answer guide</summary>

- **Testing:** TCP behaviour, which separates people who have read the protocol from people who have configured devices.
- **Strong answer:** single-flow throughput is bounded by window size divided by round-trip time. 8 Mbps × 0.16 s is about 160 KB in flight — roughly a 64 KB window with no scaling, or a window capped by a middlebox or application buffer; the bandwidth-delay product here is about 2 MB, so the window must be that large to fill the pipe. Also check loss: on long paths even 0.1% loss collapses classic congestion-control throughput. What helps: window scaling enabled end to end and not stripped by a middlebox, larger socket buffers, selective acknowledgement, a modern congestion-control algorithm, parallel streams, or moving the data closer. Verify with a capture: advertised window, the scale factor in the handshake, retransmissions, duplicate ACKs. Say what does not help: upgrading the link.
- **Common mistakes:** recommending more bandwidth; confusing bandwidth with latency.
- **Follow-ups:** the same transfer runs at 80 Mbps with ten parallel streams. What does that prove?
</details>

**Q10 · Mid · Some internal names resolve and some do not, and it differs by site. Diagnose.**

<details><summary>Answer guide</summary>

- **Testing:** DNS as infrastructure, the most common cause of "the network is down".
- **Strong answer:** establish which resolver each client uses (DHCP options, VPN-pushed servers, hard-coded entries, the operating system's cache and split-horizon behaviour), then query each resolver directly for the failing name and compare answers, authority and TTLs. Usual causes: a split-horizon internal view missing a record; a conditional forwarder or stub zone pointing at a decommissioned server; zone-transfer or replication failure between internal servers; a cached negative answer, so the fix is time or a flush; search-suffix differences between sites; and, for Active Directory, missing or stale service records, which breaks controller location rather than name resolution. Confirm with authoritative queries and zone serial numbers per server. The architectural fix: resolvers as a designed service (two per site or anycast, monitored, records managed from the source of truth).
- **Common mistakes:** testing only from your own laptop; flushing caches until it works and never finding the stale forwarder.
- **Follow-ups:** how would you monitor DNS so this is detected before users call?
</details>

### Identity and Windows infrastructure

**Q11 · Mid · Describe Kerberos authentication to a service, and the three failure modes you meet most often.**

<details><summary>Answer guide</summary>

- **Testing:** the identity half of enterprise infrastructure.
- **Strong answer:** the client authenticates to the Key Distribution Centre and receives a ticket-granting ticket, then requests a service ticket for a specific service principal name, which the KDC encrypts with the service account's key; the client presents it and the service validates without contacting the KDC. The three failures: an SPN missing or registered on two accounts, so issuance fails or the service cannot decrypt — the symptom is often a silent fall back to NTLM; clock skew beyond the allowed window, since tickets carry timestamps (which is why time hierarchy matters, and why CERT-In's directions require synchronisation to NIC or NPL sources); and name resolution, because the client must resolve the service name to the name in the SPN, so a CNAME or load-balanced name without the right SPN breaks it. Double-hop scenarios need constrained delegation, configured deliberately.
- **Common mistakes:** describing it as "a password check"; treating the NTLM fall back as normal.
- **Follow-ups:** a web application behind a load balancer loses single sign-on for half the users. Why?
</details>

**Q12 · Mid · Design Active Directory sites and replication for a head office and 40 branches on thin, unreliable links.**

<details><summary>Answer guide</summary>

- **Testing:** designing identity infrastructure for real topology.
- **Strong answer:** define sites matching the real network with correct subnet-to-site mappings, because site topology is what makes clients use a local controller instead of crossing the WAN. Decide per branch whether a local controller is justified: one that must authenticate during a WAN outage gets one (read-only where physical security is weak); a small branch with reliable links does not. Site links with costs and schedules reflecting bandwidth, a hub-and-spoke topology with the head office as bridgehead, DNS records and conditional forwarders consistent with the design, and one authoritative time source. Then state failure behaviour explicitly: what happens to logon, group policy, certificate issuance and DNS in a branch when the link drops for a day, and on reconnection. Add controller sizing, patching without losing quorum, a tested authoritative restore, and replication latency as a first-class alert.
- **Common mistakes:** one site for the whole company, so every client authenticates across the WAN; a controller in every branch with no physical security.
- **Follow-ups:** a branch controller has been offline for three months. What do you do with it?
</details>

**Q13 · Mid · Why are domain controllers and privileged accounts architected separately from everything else?**

<details><summary>Answer guide</summary>

- **Testing:** identity infrastructure as the highest-value target.
- **Strong answer:** controllers hold credential material for every account and issue tickets, so control of one is control of the estate; the architecture must stop a compromised workstation becoming a domain compromise. Practically: tiered administration, where domain-level work happens only from dedicated hardened workstations with accounts that never log on to ordinary servers or desktops; minimal time-bound membership of privileged groups with just-in-time elevation; separate accounts per tier with no password reuse; logon rights restricted by policy; alerting on privileged group changes, replication requests from unexpected hosts and audit-log clearing; patched, backed-up controllers with a tested offline restore; no internet or email from administrative accounts. The same reasoning now applies to cloud identity: the identity provider is the new domain controller.
- **Common mistakes:** treating controllers as ordinary servers; one administrator account used everywhere.
- **Follow-ups:** which events would you alert on, and what is the expected daily volume?
</details>

### Wireless and WAN

**Q14 · Mid · Design Wi-Fi for a three-floor hospital: 900 devices, medical equipment, voice over wireless, and guests.**

<details><summary>Answer guide</summary>

- **Testing:** wireless design as a measured discipline, not an access-point count.
- **Strong answer:** requirements first: coverage areas including stairwells, lifts and basements; device types and their radio capability (many medical devices are 2.4 GHz only and roam badly); applications and tolerances (voice needs low jitter and fast roaming); density per area. Then a predictive design followed by a validation survey with real measurements: signal and signal-to-noise thresholds at the client, cell overlap sufficient for roaming, minimum data rates raised so slow legacy clients do not hold the medium, a channel plan with 20 or 40 MHz channels in 5 GHz rather than wide channels that cause co-channel interference, and 6 GHz for capable clients where permitted (India delicensed the lower 6 GHz band for indoor use in January 2026, [report](https://indianinfrastructure.com/?p=265331)). Security: 802.1X with certificates for staff, a separate policy for medical devices, isolated guest access. Plus roaming features the clients actually implement, controller and uplink redundancy, PoE and switch capacity, and monitoring from the client's point of view. Surveys and changes schedule around care, and the design degrades safely.
- **Common mistakes:** maximum transmit power everywhere; wide channels in 2.4 GHz; no post-install validation.
- **Follow-ups:** voice drops when staff walk between wings. What do you measure?
</details>

**Q15 · Mid · A retail chain asks whether to keep MPLS or move 200 branches to SD-WAN over two broadband links. How do you answer, and how do you prove failover?**

<details><summary>Answer guide</summary>

- **Testing:** WAN trade-offs with evidence and cost.
- **Strong answer:** start from the applications: what payment terminals, store systems and video need in latency, loss and jitter; what must never traverse the public internet; the real availability requirement per store. MPLS buys predictable performance and one accountable provider at a higher cost per megabit; SD-WAN over two broadband circuits buys bandwidth, path diversity and application-aware failover at the cost of variable performance and your own monitoring burden. Usually the answer is hybrid or a staged migration. Check diversity properly: two circuits from two providers sharing the last-mile duct are one circuit, so verify physical paths and consider cellular as a third. Then prove it — pilot representative stores, measure path quality continuously, and fail each circuit during business hours in a pilot store, measuring how long a payment session takes to recover, not whether the tunnel came up. Include operational cost: certificates, zero-touch provisioning, controller redundancy, and who is on call.
- **Common mistakes:** deciding on cost per megabit alone; declaring failover works because the tunnel re-established.
- **Follow-ups:** the controller is a cloud service. What happens to 200 stores if it is unreachable?
</details>

### Data centre and hybrid

**Q16 · Mid · Why spine-leaf with VXLAN and EVPN rather than a traditional three-tier design?**

<details><summary>Answer guide</summary>

- **Testing:** modern data-centre fabric reasoning.
- **Strong answer:** spine-leaf gives equal-cost paths, predictable hop count and oversubscription you can calculate, and scales by adding leaves. Routing at the leaf removes large layer-2 domains and spanning tree's blocked links; where layer 2 must still be stretched, VXLAN provides the overlay ([RFC 7348](https://www.rfc-editor.org/rfc/rfc7348.html)) and EVPN the control plane that distributes MAC and IP reachability instead of flooding ([RFC 8365](https://www.rfc-editor.org/rfc/rfc8365.html)), with distributed anycast gateways so a host's gateway lives on its own leaf. Say what you give up: a new control plane to troubleshoot, tunnel-aware MTU planning because the overlay header costs bytes, harder packet capture, and more dependence on automation. Wins: failure domains per leaf pair, in-service upgrades, and telemetry per fabric.
- **Common mistakes:** "because it is modern"; forgetting MTU and the troubleshooting cost of overlays.
- **Follow-ups:** a virtual machine cannot reach its gateway after a live migration between racks. Where do you look?
</details>

**Q17 · Mid · Connect an on-premises data centre to a cloud provider for a hybrid application. Options, routing, and the two things that usually go wrong.**

<details><summary>Answer guide</summary>

- **Testing:** hybrid connectivity, now in most infrastructure loops.
- **Strong answer:** options by cost and predictability: IPsec VPN over the internet (fast to build, variable, good as backup), a private circuit through an exchange or direct connection (predictable, needs lead time and a second circuit), and provider backbone services for cloud-to-cloud. Routing: BGP on the circuit, advertise summarised on-premises prefixes, control what you accept, and test the failover preference between circuit and VPN. The two usual failures are **overlapping address space** (the cloud network was built with a range that already exists on-premises, forcing translation or renumbering) and **DNS** (two namespaces resolving both ways, needing forwarders or a resolver endpoint, plus split-horizon decisions). Also plan MTU and fragmentation over the tunnel, the security boundary at the join, the latency budget for any chatty application you just split, and egress cost.
- **Common mistakes:** a single circuit with no backup; discovering the address overlap during migration.
- **Follow-ups:** an application times out only for large responses over the VPN. Likely cause?
</details>

**Q18 · Mid · A branch has two ISPs, two routers and two switches, and still went down for 40 minutes. Find the single points of failure a diagram would not show.**

<details><summary>Answer guide</summary>

- **Testing:** failure-mode reasoning beyond drawn redundancy.
- **Strong answer:** list shared dependencies: both circuits through one duct or one building entry; both routers on one power rail or UPS; a switch stack that reboots as a unit; both uplinks on one line card; a single DHCP, DNS or RADIUS instance, so nobody can get on the network when it is down; a firewall whose standby was never tested; a management network that depends on the data path; a cloud controller or licensing service reachable only through the failed path; and one person who knows the configuration. Find them for real with a dependency walk per service, a failure-mode table with expected user impact, and scheduled failure tests measuring actual recovery. Add protocol detail where it matters: first-hop redundancy with tracking, BFD for fast detection ([RFC 5880](https://www.rfc-editor.org/rfc/rfc5880.html)), and timers tuned so failover beats the application's patience.
- **Common mistakes:** counting devices instead of dependencies; untested standby equipment.
- **Follow-ups:** which of these tests would you not run in business hours, and what do you do instead?
</details>

### Network security engineering

**Q19 · Mid · Roll out 802.1X and network access control across a campus with printers, IP cameras and lab equipment.**

<details><summary>Answer guide</summary>

- **Testing:** security engineering with an operational blast radius.
- **Strong answer:** inventory and classify first: which devices do 802.1X with certificates, which only MAC-based authentication, which neither. Build the policy model before touching switches — identity groups to VLANs or downloadable access lists, with a quarantine or limited profile as the default rather than full access. Then sequence to avoid locking out the campus: monitor mode first (authenticate and log, do not enforce) for weeks, review the unknown devices that appear, then enforce per switch and per floor with a documented rollback. Hard cases: printers and cameras on MAC-based authentication with a profiled device database and port security; lab equipment in a dedicated segment with allow-listed flows; conference and guest ports on their own profile. Make RADIUS redundant per site and define behaviour when it is unreachable (critical-authentication fall back to a limited VLAN, never to unrestricted access). Finish with logs to the SOC, a dashboard of authenticated versus bypassed ports, and a quarterly exception review.
- **Common mistakes:** enabling enforcement everywhere on a Friday; a permanent MAC bypass list nobody reviews.
- **Follow-ups:** a critical device fails authentication during a clinical procedure. What should happen?
</details>

**Q20 · Mid · A firewall has 4,000 rules accumulated over eight years and nobody knows which are used. Clean it up safely.**

<details><summary>Answer guide</summary>

- **Testing:** working on a live control without causing an outage.
- **Strong answer:** get data before opinions: hit counters and flow logs over a full business cycle — a month, to catch monthly batch jobs and quarter-end — plus the rule base exported for analysis. Then work in order of safety: remove syntactically dead rules (shadowed by an earlier rule, referencing decommissioned objects), consolidate duplicates, and tighten broad rules towards observed flows in stages (any-any to the real destinations, then the real ports). Each change goes through change control with an owner, a recorded justification, a review date and a rollback; before enforcing a tightened rule, log-only it and watch what you would have dropped. The long-term fix: rules generated from a reviewed source of truth, named objects with owners, automated review of unused rules, and a standard requiring source, destination, port, owner and expiry. This is also the evidence auditors ask for under PCI DSS and similar regimes.
- **Common mistakes:** mass deletion based on one week of counters; tightening and enforcing in one step.
- **Follow-ups:** a rule has no hits for a month but is named "DR failover". What do you do?
</details>

### Automation, verification and AIOps

**Q21 · Mid · Design the pipeline that delivers a network change: source of truth to production.**

<details><summary>Answer guide</summary>

- **Testing:** NetDevOps architecture, the highest-growth part of this role family.
- **Strong answer:** one source of truth for intent ([NetBox](https://netbox.dev/) or equivalent: devices, interfaces, addresses, VLANs, circuits, roles) with an owned, reviewed data model, so configuration is *rendered* rather than typed. Then templates in version control; a pull request as the unit of change with automatic rendering and a readable diff; pre-merge tests — syntax, policy checks ("no interface without a description", "no any-any rule") and configuration analysis against intended behaviour with a tool such as [Batfish](https://batfish.org/) that answers reachability questions before deployment; a virtual lab stage (containerlab, CML) for topology changes; deployment in batches with verification between them from the device's operational state (adjacencies, prefixes, counters) and automatic rollback on failure; post-change state capture compared with before. Add safety rails: no change outside a window without approval, per-batch limits, a dry run always available ([Netmiko](https://github.com/ktbyers/netmiko), [Nornir](https://github.com/nornir-automation/nornir), Ansible), model-driven interfaces where available ([NETCONF](https://www.rfc-editor.org/rfc/rfc6241.html), [RESTCONF](https://www.rfc-editor.org/rfc/rfc8040.html), [OpenConfig](https://openconfig.net/) with streaming telemetry), and a managed path for command-line-only devices.
- **Common mistakes:** pushing the same change to every device at once; a source of truth that drifts because changes are also made by hand.
- **Follow-ups:** how do you detect and fix drift between the source of truth and the devices?
</details>

**Q22 · Mid · Two large 2025 outages came from the operators' own automation. What control would have caught each?**

<details><summary>Answer guide</summary>

- **Testing:** learning from public post-incident reports, which senior interviewers respect.
- **Strong answer:** in October 2025 a race condition between redundant components of AWS's DNS automation left the DynamoDB endpoint in us-east-1 with an empty DNS record, and recovery needed manual intervention ([AWS](https://aws.amazon.com/message/101925/)); the controls for that class are invariant checks before a plan is applied ("never publish an empty record set for a live endpoint"), staged application with verification between stages, and a tested manual override. In November 2025 a generated Cloudflare configuration file grew beyond an expected limit and crashed the proxy ([Cloudflare](https://blog.cloudflare.com/18-november-2025-outage/)); the controls are schema and size validation of generated artefacts, progressive rollout with health checks, and fail-safe handling of malformed input instead of a crash. The general lesson: automation increases blast radius, so the value is in verification between steps, not in pushing faster — batches, canary devices, state comparison, and an owner watching the first batch.
- **Common mistakes:** concluding that automation is unsafe; naming the outage without naming a control.
- **Follow-ups:** your pipeline's verification depends on the network it just changed. How do you solve that?
</details>

**Q23 · Mid · Plan an audit script across 400 devices. What makes it safe to run on a Monday morning?**

<details><summary>Answer guide</summary>

- **Testing:** automation judgement, often as a coding exercise for automation roles.
- **Strong answer:** read-only by design — an explicit allow-list of show commands, no configuration mode — with inventory and credentials from the source of truth and a secret store, and per-device timeouts. Concurrency limited and polite, because devices have small control planes: cap parallelism, stagger, back off on failure rather than retrying hard. Idempotent and resumable: write results per device as you go, recording device, timestamp, command, raw output and parsed result, so the evidence survives a failure. Parse defensively, since output varies by platform and version — prefer structured interfaces (NETCONF, RESTCONF, gNMI) and templates such as TextFSM otherwise. Report unreachable devices separately, because silence must never read as compliance. Then test against a lab and a handful of production devices first, log what the script did, and have someone watch the first run.
- **Common mistakes:** 400 simultaneous SSH sessions; silently skipping failures and reporting 100% compliant.
- **Follow-ups:** the audit must now fix what it finds. What changes about the design?
</details>

**Q24 · Mid · An AIOps platform reports a root cause for last night's incident. How do you verify it, and how would you prove the tool is worth its licence?**

<details><summary>Answer guide</summary>

- **Testing:** verification of machine judgement, now standard for operations roles.
- **Strong answer:** verification: read the underlying evidence (which telemetry, which window, which topology view), check whether the tool had access to the data that mattered, confirm the timeline independently (change record, interface counters, application errors), and look for the signal that would disprove the claim — correlation in time is not causation, and a plausible narrative is the easiest thing these systems produce. Proving value needs a before-and-after design, not a demonstration: define the metric (time to detect, time to assign correctly, time to restore, share of pages that were actionable, false-correlation rate), take a baseline, run the tool in advisory mode on real incidents while humans work as before, and compare its conclusion with the eventual root cause on a meaningful sample. Vendors ship agents claiming to reason "from telemetry to root cause" and to tune the network autonomously ([Cisco, Feb 2026](https://newsroom.cisco.com/content/r/newsroom/en/us/a/y2026/m02/cisco-expands-agenticops-innovations-across-portfolio.html)); keep the write path human-approved until measurement justifies otherwise, with every automated action logged and reversible.
- **Common mistakes:** accepting the root cause because it is specific; evaluating the tool on a vendor demo.
- **Follow-ups:** the tool is right 80% of the time. Would you let it make changes? Which ones?
</details>

**Q25 · Mid · Review this AI-generated playbook. Intent: "tighten the inbound access list on branch routers so only the ERP subnets are allowed."**

```yaml
- name: Update branch ACL
  hosts: branch_routers
  gather_facts: no
  tasks:
    - name: Push ACL
      cisco.ios.ios_config:
        lines:
          - no ip access-list extended BRANCH_IN
          - ip access-list extended BRANCH_IN
          - permit ip any any
        save_when: always
```

<details><summary>Answer guide</summary>

- **Testing:** reading generated automation before it reaches production — how AI-on rounds are scored here.
- **Strong answer:** (1) it does not implement the intent at all: `permit ip any any` is the opposite of tightening and no ERP subnet appears. (2) Deleting the list and rebuilding leaves a window with no filter, and if the session drops between the two lines the device is left with no list or an empty one, depending on platform behaviour. (3) It runs on every branch router at once: no `serial`, no batch, no canary. (4) No check mode or diff, no configuration backup, no verification after the change. (5) `save_when: always` writes a possibly broken configuration to startup, removing the reload-recovers-us escape. (6) Not idempotent, so every run reports a change and recreates the removal window. (7) Nothing checks whether the list is applied to the interface carrying the management session — how engineers lock themselves out of 200 sites. (8) No change-window guard and no record of who ran it. Fix: express the full list declaratively with explicit ERP permits and a final logged deny, build it under a new name and swap the interface binding in one operation, run with diff and check mode first, batch with verification between batches, back up and roll back automatically, and never save until verification passes.
- **Common mistakes:** fixing the permit line and missing the delete-then-rebuild window and the fleet-wide blast radius.
- **Follow-ups:** write the verification step that proves the change worked without trusting the device's own configuration output.
</details>

### Operations and process

**Q26 · NG · What goes into the change plan for a core router software upgrade?**

<details><summary>Answer guide</summary>

- **Testing:** the process questions that decide NOC and operations offers.
- **Strong answer:** the business case and risk classification; the window and who approved it; pre-checks (current state captured — routing table size, adjacencies, counters, configuration backup; image verified by checksum; release notes and known caveats read; compatibility with peers and the features in use); the step-by-step method with timings and a drain procedure (shift traffic away first by adjusting routing cost or shutting peering gracefully); verification steps with pass criteria rather than opinions; a rollback plan with its own trigger and time limit ("if adjacencies are not full by T+20, roll back"); communications; who is on the bridge and who decides; and post-change checks the next morning. Upgrade one side of a pair, verify, then the other — never both. Use the ITIL vocabulary if the role does, without hiding behind it.
- **Common mistakes:** a rollback plan with no trigger; verification by "it looks fine".
- **Follow-ups:** the upgrade succeeds but one feature behaves differently. Roll back or keep going?
</details>

**Q27 · Mid · The NOC receives 600 alerts a day and there are three real incidents a week. Redesign the monitoring.**

<details><summary>Answer guide</summary>

- **Testing:** operations design and alert hygiene.
- **Strong answer:** separate the two jobs — *pages* (a human must act now) and *data* (dashboards and reports). Derive pages from user-visible symptoms and service availability, not from every device event: a branch unreachable, a synthetic transaction failing, a circuit down with no redundancy left, a utilisation trend that will breach capacity in a week. Suppress and correlate properly: dependency-aware suppression so one failed uplink does not page for 40 devices behind it, maintenance windows that mute planned work, flap damping, and thresholds from a baseline per device type rather than one global number. Give every alert an owner, a runbook link and a documented expected action, and delete any alert nobody has acted on in a quarter. Then measure the system: pages per shift, share of pages that led to action, incidents found by monitoring versus by users, and time to detect. Add synthetic monitoring from the branch's point of view, because device-up is not service-up.
- **Common mistakes:** raising thresholds until it is quiet; keeping alerts "just in case".
- **Follow-ups:** which three alerts would you keep if you were allowed only three?
</details>

**Q28 · Mid · Tell me about a change you made that caused an outage.**

<details><summary>Answer guide</summary>

- **Testing:** honesty and the ability to generalise a lesson.
- **Strong answer:** the context and what you intended; what happened and how you noticed (ideally monitoring, honestly if it was a user call); how you chose between fixing forward and rolling back, and how long each took; user impact in plain terms; the root cause including the process gap that let it through (a missing pre-check, stale documentation, a verification step skipped under time pressure); and the change you made afterwards to the process, not only to the device. Strong candidates name what they would still get wrong and what control now prevents it. Interviewers are not looking for a flawless record; they want someone who tells them early, acts calmly and leaves the system better.
- **Common mistakes:** blaming a vendor or a colleague; an incident with no follow-up action.
- **Follow-ups:** who did you tell, and when?
</details>

## Sources

Checked October 2026.

- IETF: [RFC 2328](https://www.rfc-editor.org/rfc/rfc2328.html) OSPFv2; [RFC 4271](https://www.rfc-editor.org/rfc/rfc4271.html) BGP-4; [RFC 6811](https://www.rfc-editor.org/rfc/rfc6811.html) BGP prefix origin validation; [RFC 7348](https://www.rfc-editor.org/rfc/rfc7348.html) VXLAN; [RFC 8365](https://www.rfc-editor.org/rfc/rfc8365.html) EVPN network virtualisation overlays; [RFC 5880](https://www.rfc-editor.org/rfc/rfc5880.html) BFD; [RFC 6241](https://www.rfc-editor.org/rfc/rfc6241.html) NETCONF; [RFC 8040](https://www.rfc-editor.org/rfc/rfc8040.html) RESTCONF.
- Public post-incident reports: AWS, *DynamoDB us-east-1 DNS automation* (Oct 2025) https://aws.amazon.com/message/101925/ ; Cloudflare, *18 November 2025 outage* https://blog.cloudflare.com/18-november-2025-outage/ ; Meta Engineering, *More details about the October 4 outage* (2021) https://engineering.fb.com/2021/10/04/networking-traffic/outage/ ; CRTC review of the July 2022 Rogers outage, summarised https://mobilesyrup.com/2024/07/05/july-2022-rogers-outage-report-crtc/
- Automation and verification tooling: [Batfish](https://batfish.org/) ; [NetBox](https://netbox.dev/) ; [OpenConfig](https://openconfig.net/) ; [Nornir](https://github.com/nornir-automation/nornir) ; [Netmiko](https://github.com/ktbyers/netmiko) ; Ansible network collections (https://docs.ansible.com/).
- Reliability of models on network configuration: Mondal et al. (arXiv 2307.04945, 2023) https://arxiv.org/abs/2307.04945 ; NetConfEval (CoNEXT 2024) https://github.com/NetConfEval/NetConfEval
- Vendor AI operations claims: Cisco, *AgenticOps across the portfolio* (10 Feb 2026) https://newsroom.cisco.com/content/r/newsroom/en/us/a/y2026/m02/cisco-expands-agenticops-innovations-across-portfolio.html
- Demand and pay context: US BLS, *Computer network architects* https://www.bls.gov/ooh/computer-and-information-technology/computer-network-architects.htm and *Network and computer systems administrators* https://www.bls.gov/ooh/computer-and-information-technology/network-and-computer-systems-administrators.htm
- India: CERT-In *Directions under section 70B(6)* (28 Apr 2022; 6-hour reporting, 180-day logs, NIC/NPL time synchronisation) https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf ; lower 6 GHz delicensed for indoor use (Jan 2026) https://indianinfrastructure.com/?p=265331
- Reference reading: W. Richard Stevens, *TCP/IP Illustrated, Volume 1* (2nd edition, Addison-Wesley, 2011); Russ White and Ethan Banks, *Computer Networking Problems and Solutions* (Addison-Wesley, 2017).
- Loop structure: [NET role page](../../01_market_map/roles/NET_it_infrastructure_networking.md) and [IT Infrastructure and Networking major, section 8](../../../03_majors/it_infrastructure_networking/README.md#8-the-interview-loop-for-infrastructure-and-network-roles); company AI policies: [section README](../README.md#6-company-policies-allowed-required-or-banned).

_Last reviewed: 2026-10_
