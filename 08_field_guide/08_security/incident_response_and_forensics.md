# Incident response and digital forensics

> What to do when something has gone wrong, and how to find out what happened without destroying the answer.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Security operations](security_operations.md), [Operating systems](../03_cs_core/operating_systems.md), [Site reliability engineering](../05_cloud_and_operations/site_reliability_engineering.md) | [SEC402](../../03_majors/cybersecurity_defense/year_4/SEC402_digital_forensics_and_incident_response/README.md), [SEC403](../../03_majors/cybersecurity_defense/year_4/SEC403_malware_analysis_for_defenders/README.md) |

## What it is and why it exists

At 2 a.m. your site starts sending customers to an unknown page. A tired developer logs in, deletes the strange files, restarts the server and goes back to bed. The next night it happens again. How did the intruder get in? What did they read? Nobody can say, because the files and the running processes that held the answer are gone.

**Incident response** is the organised way of handling a security event: limit the harm, remove the cause, restore service, tell the people who must know, and learn. **Digital forensics** is collecting and examining digital evidence so that conclusions can be trusted, possibly by a court.

- **Incident:** an event that harms, or is likely to harm, data or systems.
- **Containment:** stopping it from spreading or continuing.
- **Eradication:** removing the cause, such as malicious files and stolen credentials.
- **Recovery:** returning to normal service safely.
- **Evidence:** data used to support a conclusion.
- **Chain of custody:** the record of who held a piece of evidence, when, and what they did with it.

## How it works

### The life cycle

NIST SP 800-61 is a widely used guide. **Revision 3**, published in April 2025, replaced the older four-phase circle (preparation, detection and analysis, containment to recovery, post-incident activity). It maps incident response onto the six functions of the NIST Cybersecurity Framework 2.0, and treats improvement as continuous.

```mermaid
flowchart TD
    subgraph P["Preparation, all the time"]
        G["Govern"]
        I["Identify"]
        PR["Protect"]
    end
    subgraph R["Incident response"]
        D["Detect"] --> RS["Respond"] --> RC["Recover"]
    end
    P --> R
    R --> IM["Improvement: lessons as soon as they are learned"]
    IM --> P
```

You will still meet the older phase names in many playbooks. The work is the same. The change in thinking is that lessons should not wait for a meeting after everything is over.

### Before the incident

Preparation decides how the night goes:

- A **contact list** that works when email and chat are down.
- **Named authority:** who may take the shop offline or block all sign-ins, without a committee.
- **Playbooks** for likely cases: leaked key, stolen laptop, ransomware, data exposed by a setting.
- **Logs** that are collected centrally, time-synchronised and kept long enough.
- **Backups** that an intruder cannot delete, and that have been restored in practice.
- A **practice run** (tabletop exercise) where the team talks through a made-up case.

### Roles and severity

Even a team of four should split the work. The **incident commander** coordinates and decides. **Investigators** find out what happened. A **communications** person writes to users, leaders and authorities. A **scribe** records every decision with its time.

Agree severity levels in advance, for example: SEV1 is customer data or core service affected now, SEV2 is serious but contained, SEV3 is minor. Severity decides who is woken up.

### Containment, eradication, recovery

Containment is a trade. Acting fast limits harm but may alert the intruder or destroy evidence. Typical first moves are isolating a machine from the network while leaving it powered on, disabling accounts, revoking sessions and keys, and blocking a destination.

Find every way in before you clean up. If you remove one backdoor and leave a second stolen key, the intruder returns, now aware that you are looking. For a compromised server, rebuild it from a known good source. Rotate the credentials it could reach. Then watch closely for a while.

### Evidence

Some evidence disappears faster than other evidence. RFC 3227, the internet guideline on evidence collection, lists an **order of volatility**. Collect the short-lived things first: processor registers and cache, then memory and network tables, then temporary files, then disk, then remote logs, and finally archives.

Good practice:

- Take a **bit-for-bit copy** (an image) and work on the copy.
- Compute a **cryptographic hash** when you collect. A matching hash later shows the data is unchanged.
- Record who, what, when, where and why for every hand-over.
- Do not switch a machine off by habit, since memory is lost. Do not run unknown tools on it.
- Collect only what you are authorised to collect. Evidence often contains personal data.

In the cloud you often cannot touch the hardware. You take disk snapshots, export audit logs and keep copies in a separate account. Containers may vanish in seconds, so send their logs out while they run.

If there may be a court case, involve legal advisers and trained examiners early. This page is not legal advice.

### Timelines

The central product of an investigation is a **timeline**: what happened, in order, with the source of each fact. Convert every time to UTC, note which clocks might be wrong, and mark the difference between what you know ("this account signed in at 04:31") and what you infer ("the password was probably reused").

### Malware, at concept level

**Malware** is software written to cause harm. Common kinds are ransomware (encrypts or steals data and demands payment), trojans (look useful, do something else), worms (spread by themselves), and information stealers (collect saved passwords and session tokens).

Analysts study a sample in two ways. **Static analysis** examines the file without running it. **Dynamic analysis** runs it inside an isolated lab built for that purpose and watches what it touches. The defender wants **indicators** (file hashes, domain names) and, more usefully, behaviours to detect. Never run a suspicious file on your own computer, and do not upload a company's file to a public scanning site without permission, because it may contain private data.

### Telling people

Write plain, factual updates: what is known, what is not known yet, what you are doing, when the next update comes. Do not guess at the cause in public.

Some reports are required by law, with short clocks. Status as of December 2026, **not legal advice**:

| Rule | Who and what | Clock |
|---|---|---|
| **CERT-In Directions** (India, 28 April 2022) | Service providers, intermediaries, data centres, body corporates and government bodies report listed cyber incidents | **6 hours** from noticing or being told |
| Same directions, logs | Keep ICT system logs within India | Rolling **180 days** |
| **GDPR Article 33** (EU) | A controller reports a personal data breach to the authority, unless it is unlikely to risk people's rights | Without undue delay, where feasible within **72 hours** |
| **India DPDP Rules 2025** | Report personal data breaches to affected people and the Data Protection Board | Applies from about **May 2027**. See [privacy and compliance](privacy_and_compliance.md) |

The CERT-In list is broad: unauthorised access, malicious code, phishing, denial of service, data breaches and leaks, attacks on cloud and AI systems, and more. Read the current text, and contracts too, which often set their own deadlines.

### After the incident

Hold a **blameless review**. Ask how the system allowed the action and what made it seem reasonable at the time, not who to punish. People who fear blame hide details. End with a few actions that have owners and dates.

## Worked example

**Part 1: one timeline from three clocks.** The entries are made up. One system writes Indian time.

```python
from datetime import datetime, timezone

events = [
    ("app",   "2026-12-01T10:03:10+05:30", "export of 4,000 records"),
    ("cloud", "2026-12-01T04:36:40+00:00", "new access key created"),
    ("auth",  "2026-12-01T04:31:05+00:00", "admin sign-in from a new address"),
]

def to_utc(stamp):
    return datetime.fromisoformat(stamp).astimezone(timezone.utc)

for source, stamp, what in sorted(events, key=lambda e: to_utc(e[1])):
    print(f"{to_utc(stamp):%H:%M:%S}Z  {source:5}  {what}")
```

Output:

```text
04:31:05Z  auth   admin sign-in from a new address
04:33:10Z  app    export of 4,000 records
04:36:40Z  cloud  new access key created
```

Sorted as plain text, the export would seem to happen last, at "10:03". In UTC it came two minutes after the sign-in and before the new key.

**Part 2: an evidence log that shows tampering.** Each entry stores the hash of the one before it, so the entries form a chain.

```python
import hashlib
import json

def digest(data):
    return hashlib.sha256(data).hexdigest()

def entry_hash(entry):
    body = {k: v for k, v in entry.items() if k != "hash"}
    return digest(json.dumps(body, sort_keys=True).encode())

def append(log, when, who, action, item):
    entry = {"when": when, "who": who, "action": action, "item": item,
             "previous": log[-1]["hash"] if log else "0" * 64}
    entry["hash"] = entry_hash(entry)
    log.append(entry)

def verify(log, trusted_head=None):
    previous = "0" * 64
    for number, entry in enumerate(log, 1):
        if entry["previous"] != previous or entry["hash"] != entry_hash(entry):
            return f"broken at entry {number}"
        previous = entry["hash"]
    if trusted_head and previous != trusted_head:
        return "chain is consistent but does not match the recorded head"
    return "ok"

image = digest(b"pretend these bytes are a disk image")
log = []
append(log, "2026-12-01T05:00Z", "asha", "collected disk image", image)
append(log, "2026-12-01T05:40Z", "asha", "handed image to ravi", image)
append(log, "2026-12-01T06:10Z", "ravi", "made working copy", image)
head = log[-1]["hash"]                       # written on paper, or stored elsewhere

print("original:     ", verify(log, head))

edited = [dict(e) for e in log]
edited[1]["who"] = "meera"
print("one edit:     ", verify(edited, head))
print("entry removed:", verify([log[0], log[2]], head))
print("cut short:    ", verify(log[:2], head))

forged = []
for e in edited:                             # rebuild every hash after editing
    append(forged, e["when"], e["who"], e["action"], e["item"])
print("rebuilt, no recorded head:", verify(forged))
print("rebuilt, with head:       ", verify(forged, head))
```

Output:

```text
original:      ok
one edit:      broken at entry 2
entry removed: broken at entry 2
cut short:     chain is consistent but does not match the recorded head
rebuilt, no recorded head: ok
rebuilt, with head:        chain is consistent but does not match the recorded head
```

The fifth line is the important one. A hash chain alone does not stop someone who can rewrite the whole log. It becomes strong when the latest hash is recorded somewhere that person cannot change.

## Where it is used

- **Every organisation that runs software**, from a college lab to a bank, though the formality differs.
- **Response firms** hired when a case is larger than the in-house team, and **national teams** such as CERT-In that receive reports.
- **Courts and internal inquiries**, where evidence handling decides whether findings are accepted.
- **Outage handling.** Reliability teams use the same roles, timelines and blameless reviews. See [site reliability engineering](../05_cloud_and_operations/site_reliability_engineering.md).

Investigate only systems you own or have written authority to examine. Opening someone else's device or account "to check" can itself be an offence. To practise, use prepared images and challenges on legal platforms such as picoCTF, TryHackMe or Hack The Box. See [penetration testing](penetration_testing.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Isolate at once | Harm stops quickly | The intruder notices, and some live evidence may be lost |
| Watch for a while first | Better picture of their access | More time for damage, needs skill and approval |
| Clean the machine in place | Faster return | You may miss what was planted |
| Rebuild from known good sources | High confidence | Needs automation and good backups |
| In-house response | Knows the systems | Rare practice of rare skills |
| External responders on retainer | Experience and independence | Cost, and they need access prepared in advance |

## Common mistakes

1. **Rebooting or wiping first.** Capture what you can before you change anything, unless harm is continuing and cannot be stopped otherwise.
2. **Investigating on the intruder's channel.** If email may be compromised, do not plan the response over it.
3. **Backups that live beside the data.** An intruder with admin rights deletes both. Keep a separate, protected copy and test restoring it.
4. **No single coordinator.** Five people changing things at once destroy evidence and contradict each other.
5. **Missing a reporting deadline while waiting for certainty.** Early reports may be incomplete. Report what you know and update it.
6. **Closing the case at "service restored".** Without the root cause and follow-up actions, you have only reset the clock.

## What strong engineers know

- **The first hour is decided months earlier.** Logging, access to it, a way to revoke all sessions and a tested restore cannot be built during the incident.
- **Know how to rotate everything.** Teams often discover that nobody knows what breaks when a key changes. Practise rotation on a normal day, when mistakes are cheap.
- **Write down hypotheses as hypotheses.** A confident early story pulls every later fact towards it. Keep a short list of explanations and what would disprove each.
- **A backup is a rumour until restored.** Public postmortems show teams with several backup methods that failed when needed. Test restores on a schedule and time them.
- **Calm is a technique.** Short update cycles, one decision maker and a written log reduce panic more than any tool.

## Practice

1. **Write a one-page playbook (45 min).** Case: an API key appears in a public repository. *Done when* it names the first three actions, who may take them, what to check in the logs and who to tell.
2. **Build a timeline (1 hour).** Extend part 1 to read lines from three made-up log files with different time formats. *Done when* the merged order is correct and each row shows its source.
3. **Tabletop (1 to 2 hours).** With friends or a team, walk through "a laptop with production access was stolen" and add new facts every ten minutes. *Done when* you have a list of gaps with owners.
4. **Restore drill (half a day).** Restore a project of your own from its backup into an empty environment. *Done when* it runs, and you know how long it took and how much data was missing.

## Check yourself

<details><summary>1. Why copy memory before powering off a compromised machine?</summary>

Memory loses its contents without power. It can hold running processes, network connections and keys that never reach the disk.
</details>

<details><summary>2. What did revision 3 of NIST SP 800-61 change about the life cycle?</summary>

It replaced the four-phase circle with a model based on the CSF 2.0 functions: Govern, Identify and Protect as ongoing preparation, Detect, Respond and Recover as incident response, with continuous improvement linking them.
</details>

<details><summary>3. An evidence file's hash matches. What does that prove?</summary>

It is the same data that was hashed. It does not prove the data was true or complete when collected.
</details>

<details><summary>4. You noticed an intrusion at an Indian company at 14:00 and do not yet know its size. Can the report wait until tomorrow?</summary>

No. If it is a listed incident type and the company is covered by the CERT-In directions, the window is 6 hours. Report what is known. Get legal advice for your case.
</details>

<details><summary>5. Why can deleting one malicious file make things worse?</summary>

Other ways in may remain. The intruder learns they were noticed, and you may have removed evidence of how they arrived.
</details>

## Watch and read

- [How Complex Systems Fail](https://www.youtube.com/watch?v=2S0k12uZR14), Richard Cook, Velocity 2012. Why hunting for one guilty cause usually misleads.
- [Debugging Under Fire](https://www.youtube.com/watch?v=30jNsCVLpAE), Bryan Cantrill, GOTO 2017. Keeping your head during a production incident.
- [Dev Deletes Entire Production Database](https://www.youtube.com/watch?v=tLdRBsuvVKc), Kevin Fang. A humorous retelling of GitLab's 2017 data loss, with its failed backups.
- [NIST SP 800-61 Revision 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final). The current guide, with a table of outcomes to check your plan against.

## Sources

Checked December 2026. Legal points are summaries, not legal advice.

- [NIST SP 800-61r3, Incident Response Recommendations and Considerations](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-61r3.pdf) (April 2025)
- [RFC 3227, Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227.html)
- [CERT-In Directions under section 70B(6), 28 April 2022](https://www.cert-in.org.in/PDF/CERT-In_Directions_70B_28.04.2022.pdf)
- [CERT-In FAQs on the directions](https://www.cert-in.org.in/PDF/FAQs_on_CyberSecurityDirections_May2022.pdf)
- [GDPR Article 33](https://gdpr-info.eu/art-33-gdpr/)
- [PIB: DPDP Rules, 2025 Notified](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)

_Last reviewed: 2026-12_
