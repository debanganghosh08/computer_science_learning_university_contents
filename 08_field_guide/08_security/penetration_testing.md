# Penetration testing: how professionals do it

> A permitted, planned attempt to find and prove security weaknesses, so that the owner can fix them.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 25 minutes | [Security principles](security_principles.md), [Web application security](web_application_security.md) | [OFF301](../../03_majors/ethical_hacking_offensive_security/year_3/OFF301_ethics_law_rules_of_engagement_and_methodology/README.md), [OFF303](../../03_majors/ethical_hacking_offensive_security/year_3/OFF303_network_and_infrastructure_security_testing/README.md), [OFF305](../../03_majors/ethical_hacking_offensive_security/year_3/OFF305_reporting_remediation_and_bug_bounty_practice/README.md) |

## What it is and why it exists

A company has code reviews, scanners and a firewall. Is it safe? Nobody knows until someone skilled tries to get past them. A **penetration test** (pentest) is that attempt, done with the owner's written permission, within agreed limits, and ending in a report.

The permission is the whole difference. The same action, done without it, can be a crime, even with good intentions.

Related services are often confused:

| Service | Question answered | Who does it | Result |
|---|---|---|---|
| Vulnerability scan | What known weaknesses are visible? | Mostly tools | A long list, with false alarms |
| Penetration test | Which weaknesses can really be used, and what follows? | Testers, in a fixed window | Proven findings with fixes |
| Red team exercise | Can we notice and stop a determined attacker? | A small team, over longer periods | Lessons for detection and response |
| Bug bounty | What can many independent researchers find? | The public, under published rules | Individual reports, rewarded |

A test also differs by how much the testers are told. **Black box** means almost nothing, **grey box** means some accounts and documents, and **white box** means code and design too. More knowledge usually finds more problems for the same money.

A pentest proves that weaknesses exist. It can never prove that none are left.

## How it works

### Authorisation and scope come first

Before any testing, both sides sign documents. The key one is often called the **rules of engagement**. It should answer:

- **Who authorises the test**, and do they own the systems? A company renting cloud or hosting services must also follow that provider's testing rules.
- **What is in scope?** Exact addresses, domains, apps and accounts. Everything else is out.
- **What is forbidden?** For example, disrupting service, touching real customer data, or testing staff and buildings.
- **When** may testing happen, and from which source addresses?
- **Who do testers call** if something breaks or they find signs of a real intrusion?
- **How is data handled**, and when is it deleted?

If the testers find something outside the scope, they stop and ask. They do not look "just a bit".

### The law

This is a summary for learning, not legal advice.

**India.** The Information Technology Act, 2000 lists acts done without permission of the owner or person in charge of a computer in **section 43**. They include accessing it, copying data, introducing malicious code, causing damage or disruption, and denying access. Section 43 makes the person pay compensation. Under **section 66**, doing any of those acts dishonestly or fraudulently is an offence, punishable with up to three years in prison, a fine of up to five lakh rupees, or both.

**Elsewhere.** The UK has the Computer Misuse Act 1990, whose first section covers unauthorised access. The United States has the Computer Fraud and Abuse Act (18 U.S.C. 1030). Other countries have their own laws, and a test can involve several countries at once.

Reporting a flaw you came across is a separate matter. CERT-In, India's national incident response team, runs a coordinated vulnerability disclosure policy that explains how to report one. Making a report does not give you permission to go looking.

### The phases

NIST SP 800-115, a US government guide from 2008, describes four phases. Testers loop back as they learn more.

```mermaid
flowchart LR
    P["Planning: scope, rules, signed approval"] --> D["Discovery: map the target, find weaknesses"]
    D --> A["Attack: confirm what is really exploitable"]
    A -->|"new information"| D
    A --> R["Reporting: findings, risk, fixes"]
    D --> R
```

The Penetration Testing Execution Standard (PTES) splits the same work into seven parts:

| PTES section | Purpose | Matching NIST phase |
|---|---|---|
| Pre-engagement interactions | Agree scope, rules and goals | Planning |
| Intelligence gathering | Learn what exists | Discovery |
| Threat modelling | Decide what matters most to this owner | Discovery |
| Vulnerability analysis | Find likely weaknesses | Discovery |
| Exploitation | Confirm a weakness with the least intrusive proof | Attack |
| Post-exploitation | Judge what the access would be worth | Attack |
| Reporting | Explain and prioritise | Reporting |

For web applications, the OWASP Web Security Testing Guide lists what to check, so coverage does not depend on memory.

### Tool categories

Tools save time. They do not replace judgement.

| Category | What it helps with |
|---|---|
| Asset and network mapping | Learning which hosts and services exist |
| Vulnerability scanners | Spotting known weak versions and settings |
| Web proxies | Viewing and studying the requests an app makes |
| Code and dependency analysis | Finding risky code and outdated libraries |
| Credential auditing | Checking password strength, only where agreed |
| Notes and evidence | Recording what was done and when |

### Evidence

Testers keep a timestamped log of their actions. For each finding they save the minimum proof: a screenshot or a record of a request and response, with personal data hidden. Evidence is encrypted, shared only with named people and deleted when the agreement says. Test accounts and files they created are removed, and anything that could not be removed is listed.

### Severity with CVSS 4.0

The **Common Vulnerability Scoring System** (CVSS), maintained by FIRST, gives a vulnerability a score from 0.0 to 10.0. Version 4.0 has four metric groups:

- **Base:** properties of the flaw itself, such as whether it is reachable over a network and whether login or user action is needed.
- **Threat:** whether exploitation is being seen.
- **Environmental:** your own situation, such as how important the affected system is.
- **Supplemental:** extra context that does not change the score.

| Score | 0.0 | 0.1 to 3.9 | 4.0 to 6.9 | 7.0 to 8.9 | 9.0 to 10.0 |
|---|---|---|---|---|---|
| Rating | None | Low | Medium | High | Critical |

The name says what went into a score: CVSS-B (Base only), CVSS-BT, CVSS-BE or CVSS-BTE. The score is written with a **vector string** that records each choice, so others can check it. FIRST warns that Base scores "should not be used alone to assess risk".

### The report

The report is the product. A good one has a short summary in plain language for leaders, the scope and the dates, what was **not** tested, and then each finding: title, severity with vector, affected system, evidence, business impact and a specific fix.

```mermaid
stateDiagram-v2
    [*] --> Reported
    Reported --> Accepted: owner confirms
    Reported --> Disputed: owner disagrees
    Disputed --> Accepted: evidence reviewed
    Accepted --> Fixed: team changes code or settings
    Accepted --> RiskAccepted: owner signs off the risk
    Fixed --> Retested
    Retested --> Closed: fix holds
    Retested --> Accepted: still present
    Closed --> [*]
```

## Worked example

Two small programs support the paperwork side of testing. Neither touches a network.

**A scope guard.** Before any planned activity, check the target and the time against the signed letter. The addresses are from ranges reserved for documentation.

```python
import ipaddress
from datetime import datetime

# Scope copied from a signed authorisation letter. All values are examples.
ALLOWED_NETWORKS = [ipaddress.ip_network("192.0.2.0/24")]
EXCLUDED_HOSTS = {ipaddress.ip_address("192.0.2.10")}             # payment server: never touch
WINDOW = (datetime(2027, 1, 9, 22, 0), datetime(2027, 1, 10, 4, 0))


def allowed(ip, when):
    address = ipaddress.ip_address(ip)
    if not any(address in net for net in ALLOWED_NETWORKS):
        return "STOP: not in scope"
    if address in EXCLUDED_HOSTS:
        return "STOP: excluded host"
    if not WINDOW[0] <= when <= WINDOW[1]:
        return "STOP: outside the agreed time"
    return "ok to test"


planned = [
    ("192.0.2.25", datetime(2027, 1, 9, 23, 30)),
    ("192.0.2.10", datetime(2027, 1, 9, 23, 30)),
    ("198.51.100.7", datetime(2027, 1, 9, 23, 30)),
    ("192.0.2.25", datetime(2027, 1, 10, 9, 0)),
]
for ip, when in planned:
    print(f"{ip:<13} {when:%d %b %H:%M}  {allowed(ip, when)}")
```

Output:

```text
192.0.2.25    09 Jan 23:30  ok to test
192.0.2.10    09 Jan 23:30  STOP: excluded host
198.51.100.7  09 Jan 23:30  STOP: not in scope
192.0.2.25    10 Jan 09:00  STOP: outside the agreed time
```

**Reading a severity vector.** The two entries are published FIRST examples.

```python
# Reads a CVSS 4.0 vector and labels a published score. It does NOT calculate the score:
# use the official FIRST calculator for that.
NAMES = {"AV": "attack vector", "AC": "attack complexity", "AT": "attack requirements",
         "PR": "privileges required", "UI": "user interaction"}
VALUES = {"AV": {"N": "network", "A": "adjacent", "L": "local", "P": "physical"},
          "AC": {"L": "low", "H": "high"}, "AT": {"N": "none", "P": "present"},
          "PR": {"N": "none", "L": "low", "H": "high"}, "UI": {"N": "none", "P": "passive", "A": "active"}}


def parse(vector):
    prefix, *parts = vector.split("/")
    if prefix != "CVSS:4.0":
        raise ValueError("not a CVSS 4.0 vector")
    return dict(part.split(":") for part in parts)


def band(score):
    if score == 0.0:
        return "None"
    return "Low" if score < 4.0 else "Medium" if score < 7.0 else "High" if score < 9.0 else "Critical"


def kind(metrics):
    threat = metrics.get("E", "X") != "X"
    environment = any(k.startswith("M") or k in ("CR", "IR", "AR") for k, v in metrics.items() if v != "X")
    return "CVSS-B" + ("T" if threat else "") + ("E" if environment else "")


# Vectors and scores are published examples from FIRST.
for cve, vector, score in [
    ("CVE-2014-0160", "CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N/E:A", 8.7),
    ("CVE-2021-44714", "CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:A/VC:L/VI:N/VA:N/SC:N/SI:N/SA:N", 4.6),
]:
    m = parse(vector)
    print(f"{cve}: {kind(m)} {score} {band(score)}")
    print("   " + ", ".join(f"{NAMES[k]}={VALUES[k][m[k]]}" for k in NAMES))
```

Output:

```text
CVE-2014-0160: CVSS-BT 8.7 High
   attack vector=network, attack complexity=low, attack requirements=none, privileges required=none, user interaction=none
CVE-2021-44714: CVSS-B 4.6 Medium
   attack vector=local, attack complexity=low, attack requirements=none, privileges required=none, user interaction=active
```

**How a finding reads.** An example, not from a real test:

> **Students can read other students' results (High).** A signed-in student account received another test account's marks by requesting its record ID. Shown with two test accounts, no real data viewed. **Impact:** personal data of any student could be exposed. **Fix:** check record ownership on the server in every result route, and add a two-user test. **Retest:** pending.

## Where it is used

- **Before a launch or after a major change**, to catch what reviews missed.
- **Compliance.** Some standards and customer contracts require regular testing. See [privacy and compliance](privacy_and_compliance.md).
- **Bug bounty programmes.** Companies publish scope and rules, and some add a safe harbour statement promising not to take legal action against research that follows them. Read the rules of each programme; they differ.
- **Improving defence.** Running tests together with the monitoring team shows which actions were noticed. See [security operations](security_operations.md).

### Practising legally, and the career path

Practise only on your own machines or on services built to be tested:

- [PortSwigger Web Security Academy](https://portswigger.net/web-security): free web security lessons and labs.
- [OWASP Juice Shop](https://owasp.org/projects/juice-shop): a weak web app you run locally.
- [OverTheWire](https://overthewire.org/wargames/): wargames. Start with Bandit for Linux basics.
- [TryHackMe](https://tryhackme.com/module/start-your-cyber-security-journey) and [Hack The Box](https://www.hackthebox.com/hacker/hacking-labs): guided rooms and practice machines, under their platform rules.
- picoCTF: beginner-friendly capture-the-flag challenges.

A common route into the work: learn Linux, networking and one programming language; learn how web apps are built; work through labs and write up what you learned; then join a testing, security or development team. Clear writing is a hiring skill here, because the client pays for the report. In India, CERT-In keeps a panel of security auditing organisations and publishes audit guidelines.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| White box over black box | Deeper findings per day | Less like a real outsider |
| Production target | Tests what really runs | Risk of disruption and exposure of real data |
| Staging target | Safe to stress | May differ from production |
| Point-in-time pentest | Focused depth, a clear report | Out of date after the next release |
| Bug bounty | Many viewpoints, continuous | Triage workload, duplicates, uneven coverage |
| Automated scanning | Cheap and frequent | Misses logic and access control flaws |

## Common mistakes

1. **Testing on a verbal "go ahead".** Get it in writing, from someone with the authority to give it.
2. **Drifting out of scope.** A linked third-party service is not yours to test.
3. **Collecting more data than needed.** Showing that one test record is readable is enough.
4. **Reporting raw scanner output.** Unverified findings waste the fixing team's time.
5. **Advice like "validate input".** Say which input, where, and how.
6. **Skipping the retest.** A finding is closed when the fix is checked, not when a ticket is.

## What strong engineers know

- **Scope is a safety system.** Good testers check the address and the clock before acting, especially late at night when tired. One mistake can hit a stranger's server.
- **Restraint is a skill.** The goal is to prove impact with the smallest possible action. "I could have gone further" is a fine sentence in a report.
- **A score is not a priority.** A Medium flaw on the payment path may matter more than a High one on an isolated test server. Explain the business impact and let the owner decide.
- **Chains matter.** Three small weaknesses can add up to a serious one. Describe the chain, and point to the cheapest link to break.
- **Repeat findings show a process problem.** If the same access control flaw appears every year, the fix belongs in the framework, templates and tests, not only in one route.

## Practice

1. **Write rules of engagement (1 hour).** For an imaginary college portal, answer every question in the list above. *Done when* a friend cannot find an action whose permission is unclear.
2. **Extend the scope guard (45 min).** Add a list of allowed domain names and a test for each refusal. *Done when* an unknown target is refused by default.
3. **Score and compare (1 hour).** Use the FIRST calculator on a flaw in your own practice app. *Done when* you can justify every metric and say what would change in your environment.
4. **Report a lab finding (2 hours).** Solve one access control lab and write it up like the example. *Done when* a developer could fix it from your text alone.

## Check yourself

<details><summary>1. A friend says, "Check whether my college website is secure." May you?</summary>

No. Your friend does not own it and cannot authorise a test. Written permission must come from someone at the college with that authority.
</details>

<details><summary>2. During a test you reach a server that is not listed in the scope. What now?</summary>

Stop, record how you reached it, and tell the agreed contact. Continue only if the scope is changed in writing.
</details>

<details><summary>3. What is the difference between a vulnerability scan and a penetration test?</summary>

A scan lists possible known weaknesses, mostly automatically. A test has people confirm which can be used, combine them and explain the impact.
</details>

<details><summary>4. A flaw has a CVSS-B score of 9.8. Is it your most urgent item?</summary>

Not necessarily. Base describes the flaw in general. Check whether it is being exploited, whether your system is exposed and what it holds. Those are the Threat and Environmental parts.
</details>

<details><summary>5. Why does a report list what was not tested?</summary>

So readers do not assume untested parts are safe. The report only speaks for what was examined, in that window.
</details>

## Watch and read

- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final). The planning, discovery, attack and reporting model. Older, but clear on process.
- [PTES](https://pentest-standard.readthedocs.io/). The seven sections of an engagement.
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/). What to cover for web applications.
- [CVSS 4.0 user guide](https://www.first.org/cvss/v4.0/user-guide). How to score and how not to use a score.

## Sources

Checked December 2026.

- [NIST SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf) (phases, rules of engagement)
- [PTES](https://pentest-standard.readthedocs.io/)
- [Information Technology Act, 2000, India Code, as on June 2025](https://indiacode.gov.in/server/api/core/bitstreams/770a7d02-48f2-4274-bab9-10d0f48ee264/content) (sections 43 and 66)
- [Computer Misuse Act 1990, section 1](https://www.legislation.gov.uk/ukpga/1990/18/section/1?view=plain)
- [18 U.S. Code 1030](https://www.law.cornell.edu/uscode/text/18/1030)
- [CERT-In: Responsible Vulnerability Disclosure and Coordination Policy](https://www.cert-in.org.in/RVDCP.jsp)
- [CERT-In: Cyber Security Audit Policy Guidelines](https://www.cert-in.org.in/PDF/Comprehensive_Cyber_Security_Audit_Policy_Guidelines.pdf)
- [FIRST: CVSS 4.0 specification](https://www.first.org/cvss/v4.0/specification-document), [user guide](https://www.first.org/cvss/v4.0/user-guide), [examples](https://www.first.org/cvss/v4.0/examples)
- [HackerOne: Safe Harbor overview](https://docs.hackerone.com/en/articles/8494502-safe-harbor-overview-faq)

_Last reviewed: 2026-12_
