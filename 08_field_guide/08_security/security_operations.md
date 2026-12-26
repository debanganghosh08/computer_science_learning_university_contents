# Security operations: SOC, SIEM and detection

> Noticing that something is wrong while there is still time to limit the damage.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Network security](network_security.md), [Observability](../05_cloud_and_operations/observability.md), [Linux administration](../05_cloud_and_operations/linux_administration.md) | [SEC302](../../03_majors/cybersecurity_defense/year_3/SEC302_security_operations_soc_siem_and_monitoring/README.md), [SEC401](../../03_majors/cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) |

## What it is and why it exists

A college mail server records every sign-in. One night, one address fails to sign in to a staff account forty times, then succeeds. The record is there. Nobody reads it. Three weeks later the account is sending scam messages to every student.

Prevention fails sometimes: a password leaks, a patch is late, a setting is wrong. **Security operations** is the daily work of collecting evidence about what systems are doing, spotting what should not be happening, and responding.

- **SOC** (security operations centre): the team that does this work. In a small company it may be two engineers on a rota.
- **SIEM** (security information and event management): the system that collects logs from many places, lets you search them and runs detection rules.
- **Event:** one recorded thing that happened.
- **Detection:** logic that looks for a behaviour in events.
- **Alert:** the message raised when a detection matches.
- **Incident:** a confirmed problem that needs handling. See [incident response](incident_response_and_forensics.md).

Most alerts are not incidents. Most of the skill lies in telling them apart quickly.

## How it works

### From events to decisions

```mermaid
flowchart LR
    S["Sources: identity, endpoints, network, cloud, apps"] --> C["Collect and normalise"]
    C --> ST["Store and search (SIEM)"]
    ST --> D["Detection rules"]
    D --> A["Alert with context"]
    A --> T["Analyst triage"]
    T --> I["Incident response"]
    T --> F["Tune the rule"]
    F --> D
```

**Normalising** means turning different log formats into common field names, so that "source address" is the same field whether it came from a firewall or a web server.

### Log sources

| Source | Answers | Typical signal |
|---|---|---|
| Identity provider and sign-in logs | Who got in, from where, how | Many failures then a success, a new device |
| Endpoint and server logs | What ran on a machine | An unusual program, a new scheduled task |
| Network: DNS, firewall, proxy | Who talked to whom | A server contacting a destination it never used |
| Cloud audit logs | Who changed what in the account | A new access key, logging switched off |
| Application logs | What users did in your product | Refused access attempts, mass export |

Two rules about logs matter from the start. Record security events such as sign-ins, access refusals and administrator actions. Never record passwords, access tokens, keys or card numbers, because the log store then becomes a target itself. Keep clocks synchronised, keep logs where an intruder on the source machine cannot delete them, and decide how long to keep them (some laws set a minimum).

### MITRE ATT&CK: a shared vocabulary

**ATT&CK** is a public catalogue, maintained by MITRE, of behaviours seen in real intrusions. **Tactics** are the attacker's goals, such as Initial Access or Exfiltration (taking data out). **Techniques** are the ways to reach a goal, with IDs. For example, T1110 is Brute Force, under the Credential Access tactic.

Version 20 was released in October 2026. The Enterprise matrix now lists 15 tactics: earlier in 2026, the old "Defense Evasion" tactic was split into **Stealth** and **Defense Impairment**, so older coverage charts need updating.

Use ATT&CK to label detections and to find blind spots. Do not treat it as a score to fill. One weak rule under a technique does not mean you would catch it.

### Detection as code

Treat detections like software: a file per rule, in version control, with review, tests and an owner. **Sigma** is an open, vendor-neutral YAML format for log detections. Converters turn a Sigma rule into the query language of a particular SIEM.

Below, two basic rules describe single events. Two **correlation** rules then combine them: five failures, followed by a success, for the same source and account. Support for correlation types differs between tools, so test the converted query.

```yaml
title: Failed sign-in
name: failed_signin
logsource:
  category: authentication
detection:
  selection:
    result: fail
  condition: selection
---
title: Successful sign-in
name: successful_signin
logsource:
  category: authentication
detection:
  selection:
    result: success
  condition: selection
---
title: Many failed sign-ins for one account
name: many_failures
correlation:
  type: event_count
  rules:
    - failed_signin
  group-by:
    - src_ip
    - user
  timespan: 5m
  condition:
    gte: 5
---
title: Repeated failures followed by a success
status: experimental
tags:
  - attack.credential-access
  - attack.t1110
correlation:
  type: temporal_ordered
  rules:
    - many_failures
    - successful_signin
  group-by:
    - src_ip
    - user
  timespan: 5m
falsepositives:
  - A job still using an old password after a password change
level: high
```

A good rule file also says what to do when it fires: what to check, what counts as harmless, and who to call.

### Triage

**Triage** is the first decision about an alert: how urgent, and real or not.

```mermaid
stateDiagram-v2
    [*] --> New
    New --> Investigating: analyst takes it
    Investigating --> FalsePositive: rule was wrong
    Investigating --> Benign: real behaviour, but allowed
    Investigating --> Incident: harm or likely harm
    FalsePositive --> Tuning
    Benign --> Tuning
    Tuning --> [*]
    Incident --> [*]
```

An analyst asks: Which account and machine? Is this normal for them? What happened just before and after? How much could this reach? Good alerts arrive with that context attached, such as the asset's owner and whether the account is privileged.

### Alert fatigue and base rates

**Alert fatigue** is what happens when people receive so many poor alerts that they stop reading them. The cause is often arithmetic. Take an example: 1,000,000 events a day, of which 10 are bad. A rule catches all 10 and wrongly flags only 0.1% of the good ones. That is about 1,000 false alarms for 10 real ones, so roughly 1 alert in 100 is real. Rare events need very precise rules, or several weak signals combined.

### Threat hunting

Detections wait for something to match. **Threat hunting** goes looking. It starts with a hypothesis ("if someone had stolen a service account, we would see it sign in from a new place"), searches the data, and ends in one of three ways: an incident, a new detection, or a recorded gap in logging.

### Measuring the work

| Measure | Question | Trap |
|---|---|---|
| Time to detect | How long from the first bad action to an alert? | Only known incidents are counted |
| Time to respond | How long from alert to containment? | Closing tickets fast is not containing |
| Precision per rule | What share of its alerts were worth acting on? | A rule that never fires looks perfect |
| Coverage | Which important behaviours could we see? | Counting rules instead of testing them |

## Worked example

The same idea as the Sigma rule, evaluated in plain Python over made-up log lines. The addresses come from ranges reserved for documentation.

```python
from collections import defaultdict, deque
from datetime import datetime, timedelta

def sample_log(minute, user, src, outcomes):
    """F is a failed sign-in, S a successful one, a few seconds apart."""
    return [f"2026-12-01T10:{minute:02d}:{i * 5:02d} user={user} src={src} "
            f"result={'fail' if o == 'F' else 'success'}" for i, o in enumerate(outcomes)]

lines = (sample_log(1, "asha", "203.0.113.9", "FFFFFFFS")       # guessing, then in
         + sample_log(3, "ravi", "198.51.100.7", "FFS")          # typing mistake
         + sample_log(6, "backup-job", "198.51.100.50", "FFFFFS")  # old password, then fixed
         + sample_log(9, "meera", "192.0.2.44", "FFF"))          # failures only

def parse(line):
    stamp, *pairs = line.split()
    event = dict(pair.split("=", 1) for pair in pairs)
    event["time"] = datetime.fromisoformat(stamp)
    return event

def detect(events, threshold, window=timedelta(minutes=5), allowed=()):
    failures, alerts = defaultdict(deque), []
    for event in sorted(events, key=lambda e: e["time"]):
        key = (event["src"], event["user"])
        recent = failures[key]
        while recent and event["time"] - recent[0] > window:
            recent.popleft()
        if event["result"] == "fail":
            recent.append(event["time"])
        else:
            if len(recent) >= threshold and key not in allowed:
                alerts.append((event["user"], event["src"], len(recent)))
            recent.clear()
    return alerts

events = [parse(line) for line in lines]
print(lines[0])
print(f"{len(events)} events")
for user, src, count in detect(events, threshold=5):
    print(f"ALERT {user} from {src}: {count} failures then success")

truly_bad = {"asha"}                                   # labels from investigation
print("threshold alerts real false")
for threshold in (2, 5, 7, 8):
    users = [user for user, _, _ in detect(events, threshold)]
    real = sum(user in truly_bad for user in users)
    print(f"{threshold:9} {len(users):6} {real:4} {len(users) - real:5}")

exception = {("198.51.100.50", "backup-job")}
print("with one reviewed exception:", [a[0] for a in detect(events, 5, allowed=exception)])
```

Output:

```text
2026-12-01T10:01:00 user=asha src=203.0.113.9 result=fail
20 events
ALERT asha from 203.0.113.9: 7 failures then success
ALERT backup-job from 198.51.100.50: 5 failures then success
threshold alerts real false
        2      3    1     2
        5      2    1     1
        7      1    1     0
        8      0    0     0
with one reviewed exception: ['asha']
```

Raising the threshold to 7 removes the noise, but 8 misses the intruder entirely, and a patient one could stay under 5. A narrow, documented exception for one known job often works better than a looser rule for everyone.

## Where it is used

- **Banks, hospitals, cloud and SaaS companies** run monitoring themselves or buy it as a managed service (MDR, managed detection and response).
- **Small teams** can start with the identity provider's sign-in alerts, cloud audit logs and a handful of rules.
- **Compliance.** Several standards and laws expect logging, monitoring and timely reporting. See [privacy and compliance](privacy_and_compliance.md).
- **Testing detections.** Teams run agreed, harmless simulations of techniques to see whether alerts fire. This is testing: it needs written permission and a defined scope. See [penetration testing](penetration_testing.md), which also lists legal labs.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Collect everything | Rich investigations later | High storage cost, more sensitive data to protect |
| Collect what rules and investigators need | Lower cost, clearer signal | Some questions cannot be answered afterwards |
| Signature-like rules | Precise, easy to explain | Miss new variations |
| Anomaly detection | Can notice the unexpected | Noisy, hard to explain, needs a stable baseline |
| Automatic response (lock account, isolate machine) | Stops damage in seconds | A wrong match disrupts real work |
| Outsourced monitoring | Night and weekend cover | The provider knows your systems less than you do |

Automate the enrichment first (look up the owner, recent sign-ins, related alerts). Automate containment only for rules that have proved precise.

## Common mistakes

1. **Buying a SIEM before deciding what to detect.** Start from the few harms you most fear and work back to the logs needed.
2. **Trusting that logs arrive.** A source that silently stops looks like a quiet day. Alert on missing data.
3. **Never testing rules.** A renamed field can disable a detection for months.
4. **Closing false positives without fixing them.** The same alert returns tomorrow and teaches people to ignore it.
5. **Writing broad exceptions.** "Ignore all service accounts" hides exactly the accounts worth stealing.
6. **Logging secrets or unnecessary personal data.** It widens the damage of any leak of the logs.

## What strong engineers know

- **Identity signals are often the best ones.** Many intrusions use valid accounts, so the program that runs looks normal while the sign-in does not. Good identity logging is worth more than another network sensor.
- **A detection has a lifetime.** Systems change, so rules decay. Each needs an owner, a test with sample events and a date for review, or it becomes noise or a blind spot.
- **Detect behaviour that is hard to change.** An attacker can switch addresses and file names in minutes. The need to gain a privilege, reach data and move it out is much harder to avoid.
- **Make the normal environment narrow.** Where admins use one path and servers talk to few destinations, anything else stands out. Good architecture makes detection cheap.
- **The analyst's time is the real budget.** A rule that costs an hour a day to triage must earn that hour. Retiring a bad rule is good engineering, not lost coverage, if you record the gap.

## Practice

1. **Add a second rule (45 min).** In the sample, detect one source failing against five or more different accounts in five minutes. *Done when* new log lines trigger it and the existing lines do not.
2. **Turn it into tests (1 hour).** Write cases that must alert and cases that must not, including failures spread over ten minutes. *Done when* changing the window breaks a test.
3. **Map your own logs (1 to 2 hours).** For a project you run, list each log source, what it records and how long it is kept. *Done when* you can name one attack-like behaviour you could see and one you could not.
4. **Investigate in a lab (half a day).** Use a defensive training room on TryHackMe or a similar legal lab that provides logs. *Done when* you have written a short timeline and a verdict.

## Check yourself

<details><summary>1. What is the difference between an event, an alert and an incident?</summary>

An event is anything recorded. An alert is raised when detection logic matches events. An incident is a confirmed or likely harm that needs a response.
</details>

<details><summary>2. A rule is 99% accurate. Why might almost all its alerts still be false?</summary>

If bad events are very rare, 1% of the huge number of good events is far more than the number of bad ones.
</details>

<details><summary>3. Your dashboard shows no alerts from one server for a week. Good news?</summary>

Not necessarily. Check that its logs are still arriving and that the rules still match their format.
</details>

<details><summary>4. Why keep detections in version control?</summary>

Changes are reviewed, tested and reversible, and you can tell what logic was active on the day of an incident.
</details>

<details><summary>5. When is automatic account locking risky?</summary>

When the rule has false positives, or when someone could trigger it on purpose to lock real users out.
</details>

## Watch and read

- [The KGB, the Computer, and Me](https://www.youtube.com/watch?v=PGv5BqNL164), a NOVA re-enactment of Clifford Stoll's hunt. It begins with a 75-cent accounting difference and shows patient evidence gathering.
- [MITRE ATT&CK](https://attack.mitre.org/tactics/enterprise/). Browse the tactics, then read one technique's detection advice.
- [Sigma rule basics](https://sigmahq.io/docs/basics/rules.html). The format, field by field.
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). What to record and what to keep out.

## Sources

Checked December 2026.

- [MITRE ATT&CK: version history](https://attack.mitre.org/resources/versions/)
- [MITRE ATT&CK: Enterprise tactics](https://attack.mitre.org/tactics/enterprise/)
- [MITRE ATT&CK: April 2026 updates](https://attack.mitre.org/resources/updates/updates-april-2026/) (the tactic split)
- [MITRE ATT&CK: T1110 Brute Force](https://attack.mitre.org/techniques/T1110/)
- [Sigma: rules](https://sigmahq.io/docs/basics/rules.html)
- [Sigma: correlations](https://sigmahq.io/docs/meta/correlations.html)
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

_Last reviewed: 2026-12_
