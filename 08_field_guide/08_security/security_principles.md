# Security principles and threat modelling

> A way to decide what you are protecting, from whom, and which defences are worth building first.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [HTTP and TLS](../03_cs_core/dns_http_tls.md), [Backend services](../04_software_engineering/backend_services.md) | [CS213](../../02_year_2_core_computer_science/semester_4/CS213_security_foundations/README.md), [SAR301](../../03_majors/security_architecture/year_3/SAR301_security_architecture_principles_and_frameworks/README.md), [SAR302](../../03_majors/security_architecture/year_3/SAR302_threat_modeling/README.md) |

## What it is and why it exists

Your college launches a portal where students check marks. It works. Then one student changes the number in the address bar from their roll number to a friend's, and the friend's marks appear. Nothing crashed. No password was guessed. The portal did exactly what its code said, and the code never asked "is this your record?".

Security is the work of making a system keep behaving correctly when someone is **trying** to make it misbehave. Ordinary testing checks that the right input gives the right output. Security asks what happens with the wrong person, the wrong order, the wrong size or the wrong time.

Three goals describe what you protect. Together they are called the **CIA triad**:

| Goal | Question it asks | Broken when | Typical defence |
|---|---|---|---|
| **Confidentiality** | Can only the right people read it? | A student reads another student's result | Access checks, encryption |
| **Integrity** | Can only the right people change it, and would we notice? | Marks are edited without permission | Access checks, signatures, audit logs |
| **Availability** | Is it there when needed? | The portal is down on result day | Redundancy, limits, backups |

A few more words appear everywhere:

- **Asset:** anything worth protecting, such as data, money, a service or a reputation.
- **Vulnerability:** a weakness, such as a missing access check.
- **Threat:** something that could go wrong, caused by a person, a mistake or an accident.
- **Control:** a measure that makes a threat less likely or less harmful.
- **Risk:** how likely a threat is, combined with how much damage it would do.

You cannot remove all risk. You choose which risks to reduce, which to accept, which to transfer (for example with insurance) and which to avoid by not building the feature.

## How it works

### Principles that have lasted

In 1975 Jerome Saltzer and Michael Schroeder published design principles for protecting information in computers. Most current advice still traces back to them.

| Principle | Plain meaning | Example |
|---|---|---|
| **Least privilege** | Give each user and program only what the job needs | The report service gets a read-only database account |
| **Fail-safe defaults** | If nothing says yes, the answer is no | A new role starts with no permissions |
| **Complete mediation** | Check permission on every access, not only the first | The server checks ownership on each request |
| **Economy of mechanism** | Keep the protection small and simple | One authorisation function, not forty copies |
| **Open design** | Safety must not depend on the design being secret | Publish the algorithm, protect the key |
| **Separation of privilege** | Require two conditions for dangerous actions | One person writes a release, another approves it |
| **Least common mechanism** | Share as little as possible between users | Separate temporary folders per user |
| **Psychological acceptability** | The secure way must also be the easy way | Single sign-on instead of ten passwords |

Two newer terms belong beside them.

**Defence in depth** means several independent layers, so that one failure is not the end. A password is not enough if it leaks, so you add a second factor. The second factor can be tricked, so you watch for unusual logins. That can be missed, so you keep backups.

```mermaid
flowchart LR
    A["Request"] --> B["Network: firewall, rate limit"]
    B --> C["Identity: login with a second factor"]
    C --> D["Application: input checks, ownership check"]
    D --> E["Data: encryption, limited database account"]
    E --> F["Detection: logs and alerts"]
    F --> G["Recovery: tested backups"]
```

**Attack surface** means every point where data or commands can enter or leave a system, plus the code that guards those points. Each open port, form, upload, API route, admin page, library and forgotten test server adds to it. The cheapest defence is often deletion: a feature that does not exist cannot be attacked.

**Secure defaults** means the product is safe before anyone configures it. Most users never change settings, so whatever ships is what most people run. The US agency CISA and its partners ask software makers to take this burden on themselves in their "Secure by Design" guidance, and not to leave it to customers.

### Threat modelling: four questions

A **threat model** is a short, structured answer to four questions, a framing made popular by Adam Shostack:

1. What are we working on?
2. What can go wrong?
3. What are we going to do about it?
4. Did we do a good job?

For question 1 you draw how data moves. The most useful thing on the drawing is a **trust boundary**: a line where data passes from something you control less to something you control more. Every arrow that crosses a boundary needs a check.

```mermaid
flowchart LR
    subgraph O["Outside: not trusted"]
        S["Student browser"]
        T["Teacher browser"]
    end
    subgraph I["College server: more trusted"]
        W["Web application"]
        L["Audit log"]
    end
    subgraph P["Private network"]
        D["Marks database"]
    end
    S -->|"login, view result"| W
    T -->|"login, edit marks"| W
    W -->|"queries"| D
    W -->|"who did what"| L
```

For question 2 many teams use **STRIDE**, a checklist from Microsoft. Each letter is a way to break one property.

| Letter | Threat | Property broken | Question to ask at each arrow |
|---|---|---|---|
| S | Spoofing | Authentication | Can someone pretend to be another user or service? |
| T | Tampering | Integrity | Can data be changed on the way or at rest? |
| R | Repudiation | Accountability | Can someone deny an action, with no proof either way? |
| I | Information disclosure | Confidentiality | Can data reach the wrong person? |
| D | Denial of service | Availability | Can someone exhaust a resource? |
| E | Elevation of privilege | Authorisation | Can someone gain rights they should not have? |

## Worked example

Apply STRIDE to the marks portal. For each threat, estimate **likelihood** and **impact**. The OWASP Risk Rating Methodology scores several factors from 0 to 9, averages them, puts each average in a band (below 3 is low, 3 to below 6 is medium, 6 and above is high) and reads the severity from a grid:

| Impact \ Likelihood | Low | Medium | High |
|---|---|---|---|
| **High** | Medium | High | Critical |
| **Medium** | Low | Medium | High |
| **Low** | Note | Low | Medium |

The program below is a small worksheet. All scores are **example values**. Your team supplies real ones by discussing each threat.

```python
# A STRIDE worksheet for a college results portal. All scores are example values from 0 to 9.
THREATS = [
    # (category, what can go wrong, likelihood factors, impact factors, planned control)
    ("Spoofing", "Someone signs in as a student with a reused password", [7, 6, 8], [6, 5, 5], "MFA, rate limit"),
    ("Tampering", "A request changes marks without permission", [4, 5, 3], [9, 8, 7], "server-side role check"),
    ("Repudiation", "A teacher denies changing a grade", [3, 3, 4], [6, 6, 5], "append-only audit log"),
    ("Information disclosure", "A student reads another student's result", [8, 7, 8], [8, 7, 6], "ownership check"),
    ("Denial of service", "Result day traffic takes the portal down", [9, 8, 7], [5, 4, 3], "cache, queue, limits"),
    ("Elevation of privilege", "A student account gains teacher rights", [2, 3, 2], [9, 9, 9], "roles set by admin only"),
]
MATRIX = {  # (likelihood band, impact band) -> severity, as in the OWASP Risk Rating Methodology
    ("LOW", "LOW"): "Note", ("LOW", "MEDIUM"): "Low", ("LOW", "HIGH"): "Medium",
    ("MEDIUM", "LOW"): "Low", ("MEDIUM", "MEDIUM"): "Medium", ("MEDIUM", "HIGH"): "High",
    ("HIGH", "LOW"): "Medium", ("HIGH", "MEDIUM"): "High", ("HIGH", "HIGH"): "Critical",
}
ORDER = ["Critical", "High", "Medium", "Low", "Note"]


def band(score):
    return "LOW" if score < 3 else "MEDIUM" if score < 6 else "HIGH"


rows = []
for category, threat, likelihood, impact, control in THREATS:
    l, i = sum(likelihood) / len(likelihood), sum(impact) / len(impact)
    rows.append((MATRIX[band(l), band(i)], l * i, category, l, i, control))

rows.sort(key=lambda r: (ORDER.index(r[0]), -r[1]))
print(f"{'severity':<9} {'L':>3} {'I':>3}  {'category':<23} first control")
for severity, _, category, l, i, control in rows:
    print(f"{severity:<9} {l:>3.1f} {i:>3.1f}  {category:<23} {control}")
```

Output:

```text
severity    L   I  category                first control
Critical  7.7 7.0  Information disclosure  ownership check
High      7.0 5.3  Spoofing                MFA, rate limit
High      4.0 8.0  Tampering               server-side role check
High      8.0 4.0  Denial of service       cache, queue, limits
Medium    2.3 9.0  Elevation of privilege  roles set by admin only
Medium    3.3 5.7  Repudiation             append-only audit log
```

The order tells you where to start: the ownership check, which is a few lines of code, comes before any clever tooling.

Now look at elevation of privilege. Its impact is the maximum, yet it lands at "Medium" because it is unlikely. A grid is a sorting aid, not a judge. Read the high-impact rows yourself before you accept the order.

**Fail-safe defaults in code.** The safe way to write a permission check is to list what is allowed. Anything you forgot is then refused, not permitted.

```python
ALLOWED = {("teacher", "marks:write"), ("teacher", "marks:read"), ("student", "marks:read")}


def can(role, action):
    return (role, action) in ALLOWED      # anything not listed is refused


for role, action in [("teacher", "marks:write"), ("student", "marks:write"),
                     ("intern", "marks:read"), ("teacher", "marks:delete")]:
    print(f"{role:<8} {action:<13} {'allow' if can(role, action) else 'deny'}")
```

Output:

```text
teacher  marks:write   allow
student  marks:write   deny
intern   marks:read    deny
teacher  marks:delete  deny
```

The opposite style, a list of forbidden pairs, would have allowed the intern and the delete. A real system also checks **which** record is asked for: a student may read marks, but only their own. See [authentication and authorisation](../04_software_engineering/authentication_and_authorization.md).

## Where it is used

- **Design reviews.** A one-hour threat model before building is cheaper than redesigning after release.
- **Cloud architecture.** Least privilege becomes narrow roles for every service. See [cloud and container security](cloud_and_container_security.md).
- **Product defaults.** Windows 11 turned more protections on by default. A Microsoft security leader, David Weston, explains in the talk below that features people had to switch on were rarely used.
- **Audits.** Standards and laws ask you to show that you identified risks and chose controls. See [privacy and compliance](privacy_and_compliance.md).
- **Operations.** Detection and response plans start from the threats you listed. See [incident response](incident_response_and_forensics.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Lightweight STRIDE on a whiteboard | Fast, the whole team joins in | Depends on who is in the room |
| Detailed model with a tool | A record you can review and track | Time, and documents that go stale |
| Numeric risk scores | A repeatable way to compare | False precision if the inputs are guesses |
| Simple High, Medium, Low | Quick agreement | Hard to defend or compare across teams |
| Strict controls (short sessions, many approvals) | Less exposure | Friction, and users who invent shortcuts |
| Accepting a risk in writing | Honest, and saves effort | Someone must own it and review it later |

Do a threat model when you design something new, add a way in (an API, an upload, a partner connection), change who can reach data, or after an incident. Skip the ceremony for a change that touches no boundary and no sensitive data.

## Common mistakes

1. **Trusting the client.** Hiding a button in the browser is not access control. The server must check.
2. **Protecting only the front door.** Internal admin pages, staging servers and log files often hold the same data with weaker rules.
3. **Treating a tool's report as the threat model.** Scanners find known weaknesses. They do not know that a student must not see another student's marks.
4. **Listing threats and assigning nobody.** A threat without an owner and a date stays open.
5. **Adding layers that fail together.** Two checks that read the same broken setting are one check.
6. **Forgetting availability.** Deleted or encrypted data with no tested backup is a security failure too.

## What strong engineers know

- **Most serious flaws are dull.** A missing ownership check, a public storage bucket, a shared admin password. Checking the boring things on every change beats knowing exotic attacks.
- **Make the wrong thing hard to write.** A data access layer that requires the current user in every query prevents a whole family of bugs. Telling developers to remember does not.
- **A control you cannot observe is a hope.** If nobody would notice that a check stopped working, add a test that tries the forbidden action and expects a refusal.
- **Security is judged at the weakest path, not the average.** Strong login means little if password reset asks only for a date of birth.
- **Trust is a chain.** Your system also trusts its libraries, build server, cloud provider and the people with production access. Put them on the diagram. See [secure coding and supply chain](secure_coding_and_supply_chain.md).

## Practice

1. **Draw your own boundaries (30 min).** Take a project you built. Draw its data flow and mark every trust boundary. *Done when* each arrow crossing a boundary has a named check or a written "none yet".
2. **Fill the worksheet (1 hour).** Add eight threats from your project to the STRIDE program. *Done when* the top three have a control, an owner and a date.
3. **Shrink the surface (1 hour).** List every route, port and account in your project. Remove one you do not need. *Done when* the list is shorter and the app still passes its tests.
4. **Test the refusal (2 hours).** Write tests in which user A requests user B's data through every read and write route. *Done when* every test expects a refusal and passes.

## Check yourself

<details><summary>1. A database backup is copied to a public folder. Which of C, I and A is broken?</summary>

Confidentiality. The data can be read by people who should not read it. Integrity and availability are not affected unless the copy can also change or delete the original.
</details>

<details><summary>2. Why is "allow everything except this list" weaker than "allow only this list"?</summary>

Anything you forgot, including features added later, is allowed. With an allow list the forgotten case is refused, which gets reported as a bug and fixed safely.
</details>

<details><summary>3. An app requires a password and then a security question. Is this a second factor?</summary>

No. Both are things you know, and both can be phished or guessed in the same way. A second factor is a different kind of proof, such as a device you hold.
</details>

<details><summary>4. What is a trust boundary, and why does it matter?</summary>

It is a line where data moves between parts with different levels of trust. Data crossing into the more trusted side must be authenticated, checked and limited there.
</details>

<details><summary>5. A threat has high impact and very low likelihood. What are your options?</summary>

Reduce it with a cheap control, transfer part of it (insurance or a provider), accept it in writing with an owner and review date, or avoid it by removing the feature.
</details>

## Watch and read

- [The (fictional) day Google forgot to check passwords](https://www.youtube.com/watch?v=y4GB_NDU43Q), Tom Scott. An invented story about what one missing check could cause.
- [Default Security, BlueHat IL 2023](https://www.youtube.com/watch?v=8T6ClX-y2AE), David Weston, Microsoft. Secure defaults and least privilege in an operating system used by many people.
- [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html). A practical walk through the four questions.
- [The Protection of Information in Computer Systems](https://web.mit.edu/saltzer/www/publications/protection/), Saltzer and Schroeder. The original principles.

## Sources

Checked December 2026.

- [NIST ITL Bulletin, March 2004: FIPS 199](https://csrc.nist.gov/files/pubs/shared/itlb/itlbul2004-03.pdf) (confidentiality, integrity, availability)
- [Saltzer and Schroeder, basic principles](https://web.mit.edu/saltzer/www/publications/protection/Basic.html) (the 1975 design principles)
- [Microsoft: Threat Modeling Tool threats](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats) (STRIDE)
- [Shostack: The Four Question Framework](https://shostack.org/files/papers/The_Four_Question_Framework.pdf)
- [OWASP Risk Rating Methodology](https://community.owasp.org/OWASP_Risk_Rating_Methodology) (factors, bands, severity grid)
- [OWASP Attack Surface Analysis Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Attack_Surface_Analysis_Cheat_Sheet.html)
- [CISA: Secure by Design](https://www.cisa.gov/securebydesign)

_Last reviewed: 2026-12_
