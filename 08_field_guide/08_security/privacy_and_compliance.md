# Privacy, compliance and governance

> Handling people's data fairly, following the rules that apply to you, and being able to show that you did.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L1 → L3 | 25 minutes | [Security principles](security_principles.md), [Identity and access management](identity_and_access_management.md), [Data modelling](../06_data/data_modeling_warehousing.md) | [OV07A](../../04_overlaps/OV07_privacy_engineering/OV07A_privacy_by_design_and_privacy_enhancing/README.md), [OV07B](../../04_overlaps/OV07_privacy_engineering/OV07B_data_protection_law_for_engineers_in_practice/README.md), [SEC305](../../03_majors/cybersecurity_defense/year_3/SEC305_governance_risk_and_compliance/README.md) |

**Everything about law on this page is a short summary as of December 2026. It is not legal advice.** Laws and their dates change. Check the official text, and ask a qualified lawyer about your case.

## What it is and why it exists

You add a sign-up form for a college fest. You ask for name, email, phone, date of birth, home address and a photo of an ID card, because it might be useful later. A year on, the fest is over, the spreadsheet is still shared by link, and nobody remembers who has a copy.

Nothing has been attacked, and there is already a problem. You collected more than you needed, kept it longer than needed and cannot say who can read it.

- **Personal data:** information about a person who can be identified, directly or by combining facts.
- **Security** asks who can get at data. **Privacy** asks whether you should have it, what you use it for and what say the person has.
- **Compliance:** meeting the laws, contracts and standards that apply to you, with evidence.
- **Governance:** who decides, who is responsible and how decisions are checked.

A system can be very secure and still misuse data.

## How it works

### Principles that appear almost everywhere

Article 5 of the EU's **GDPR** (General Data Protection Regulation) states them clearly. In engineering terms:

| Principle | What you build |
|---|---|
| Lawful, fair, transparent | A valid basis for processing, and a notice people can understand |
| Purpose limitation | Data collected for one purpose is not quietly used for another |
| Data minimisation | Only the fields the feature needs |
| Accuracy | A way to correct wrong data |
| Storage limitation | Retention periods, and deletion that actually runs |
| Integrity and confidentiality | Access control, encryption, logging |
| Accountability | Records that show all of the above |

GDPR Article 25 also requires **data protection by design and by default**: protect data from the first design, and make the protective setting the default one.

### The data life cycle

```mermaid
flowchart LR
    C["Collect: only what is needed, with notice"] --> S["Store: classified, encrypted, access controlled"]
    S --> U["Use: for the stated purpose, logged"]
    U --> SH["Share: under contract, minimum fields"]
    U --> R["Retain: a set period per type of data"]
    R --> D["Delete: copies, exports and backups too"]
    Q["Person asks to see, correct or erase"] --> S
```

Start with a **data inventory**: each kind of personal data, why you have it, where it is, who receives it and when it goes. Without it you cannot answer a user's request or scope a breach.

### India: the DPDP Act and Rules

The **Digital Personal Data Protection Act** was passed in August 2023. The **DPDP Rules, 2025** were notified in November 2025 (the Gazette is dated 13 November, and the government announced them on 14 November), with a phased start.

| Phase | When | What starts |
|---|---|---|
| 1 | November 2025 | Definitions and the rules for the Data Protection Board |
| 2 | November 2026 | Registration of consent managers |
| 3 | About May 2027 (18 months after notification) | The main duties: notice, consent, security safeguards, breach notices, people's rights |

So in December 2026 most duties on companies **do not yet apply**, but they are close enough to build for now. Check for any later amendment to these dates.

Key terms and points:

- A **Data Principal** is the person the data is about. A **Data Fiduciary** decides why and how it is processed. A **Data Processor** processes it on the fiduciary's behalf.
- After a personal data breach, affected people must be told without delay, and the Board informed, with a detailed report within 72 hours.
- Requests to access, correct or erase must be answered within 90 days.
- Processing a child's data generally needs verifiable consent from a parent or guardian, with some exceptions.
- The highest penalty, for failing to keep reasonable security safeguards, is up to ₹250 crore. Failing to notify a breach, or breaking duties about children, can reach ₹200 crore.

Other Indian duties can apply at the same time, including the CERT-In reporting rules described in [incident response](incident_response_and_forensics.md), and rules from sector regulators.

### GDPR in brief

GDPR applies to organisations in the EU, and also to many outside it that offer goods or services to people in the EU or monitor their behaviour. It needs one of several **lawful bases** (consent is only one), gives people rights such as access and erasure, and requires many breaches to be reported to the authority within 72 hours where feasible. The top fines are up to €20 million or 4% of worldwide annual turnover, whichever is higher. The European Commission proposed amendments in the "Digital Omnibus". As of December 2026 the GDPR changes had not been adopted.

### Standards and audits

These are not the same kind of thing as laws.

| Name | What it is | You get |
|---|---|---|
| **ISO/IEC 27001:2022** (with a 2024 amendment) | An international standard for an information security management system: scope, risks, controls, review | A certificate from an accredited body |
| **SOC 2** | An audit report against the AICPA Trust Services Criteria: security, availability, processing integrity, confidentiality, privacy | A report for customers. Type 1 looks at a point in time, Type 2 at a period |
| **PCI DSS v4.0.1** | The card industry's standard for anyone who stores, processes or sends card data, required through contracts | A validated assessment or self-assessment |

In PCI DSS v4, several newer requirements became mandatory on 31 March 2025. The best way to reduce PCI work is not to touch card numbers: let a payment provider's hosted page collect them. See [payments and fintech](../09_specialist_fields/payments_and_fintech.md).

A certificate shows that a defined scope met defined requirements when checked. It does not show that you cannot be breached.

### Risk register

A **risk register** is a living list of what could go wrong, how bad it would be, what you are doing and who owns it. An example with made-up values, scored 1 to 5:

| Risk | Likelihood | Impact | Action | Owner | Review |
|---|---|---|---|---|---|
| Old sign-up exports shared by link | 4 | 4 | Delete, restrict sharing, set retention | Events lead | Monthly |
| Staff account without second factor | 3 | 5 | Enforce MFA | IT | Quarterly |
| Payment provider outage | 2 | 3 | Accept, publish a status notice | Product | Yearly |

Each risk is reduced, accepted, transferred or avoided, and an accepted risk has a named person who accepted it.

### Anonymous is harder than it looks

**Pseudonymised** data replaces names with codes that can still be linked back. It is usually still personal data. **Anonymous** data cannot reasonably be linked to a person. Removing names is often not enough, because other columns together point to one individual.

**Differential privacy** is a way to publish statistics with a measurable limit on what they reveal about any one person. It adds carefully sized random noise. A parameter **epsilon** sets the trade: smaller means more noise and more privacy. NIST's SP 800-226 (March 2025) is a guide to judging such claims.

## Worked example

**Part 1: names removed, people still visible.** All rows are invented. The measure used is **k-anonymity**: the size of the smallest group of rows that look alike.

```python
from collections import Counter

rows = [  # postcode, birth year, gender  (names already removed)
    ("700032", 2003, "F"), ("700032", 2004, "F"), ("700032", 2003, "M"),
    ("700032", 2002, "M"), ("700091", 2004, "F"), ("700091", 2003, "F"),
    ("700091", 2002, "M"), ("700091", 2004, "M"),
]

def report(label, keys):
    groups = Counter(keys)
    alone = sum(1 for size in groups.values() if size == 1)
    print(f"{label:22} smallest group = {min(groups.values())}, people alone = {alone}")

report("exact values", rows)
report("area and year", [(p, y) for p, y, g in rows])
report("3-digit area, gender", [(p[:3], g) for p, y, g in rows])
```

Output:

```text
exact values           smallest group = 1, people alone = 8
area and year          smallest group = 1, people alone = 4
3-digit area, gender   smallest group = 4, people alone = 0
```

With exact values every row is unique, so anyone who knows those three facts about a friend finds their row. Coarser values help, at the cost of detail. k-anonymity alone is still weak: if everyone in a group shares a sensitive value, it is revealed anyway.

**Part 2: a differentially private count.** A count changes by at most 1 when one person is added or removed, so Laplace noise with scale 1/epsilon is used.

```python
import math
import random
from statistics import mean

def private_count(true_count, epsilon, rng):
    u = rng.random() - 0.5
    noise = -math.copysign(math.log(1 - 2 * abs(u)), u) / epsilon
    return true_count + noise

TRUE_COUNT = 42                       # example: students who reported a health issue
rng = random.Random(7)

for epsilon in (0.1, 1.0, 10.0):
    answers = [private_count(TRUE_COUNT, epsilon, rng) for _ in range(10_000)]
    error = mean(abs(a - TRUE_COUNT) for a in answers)
    print(f"epsilon {epsilon:4}: one answer {answers[0]:6.1f}, typical error {error:5.2f}")

repeated = [private_count(TRUE_COUNT, 0.1, rng) for _ in range(10_000)]
print(f"average of 10,000 noisy answers: {mean(repeated):.1f}")
```

Output:

```text
epsilon  0.1: one answer   46.3, typical error 10.05
epsilon  1.0: one answer   41.7, typical error  1.00
epsilon 10.0: one answer   41.7, typical error  0.10
average of 10,000 noisy answers: 41.8
```

The last line is the lesson of the **privacy budget**. If someone may ask the same question again and again, the noise averages away. Each answer spends some epsilon, and a real system limits the total. This sample is for learning. In production use a reviewed library, because random number and rounding details can break the guarantee.

## Where it is used

- **Product design:** consent screens, account deletion, export of one's own data, retention jobs.
- **Data platforms:** classification labels, column-level access, masking in test environments.
- **Vendor management:** contracts with processors, and checking their audit reports.
- **Official statistics:** the US Census Bureau used differential privacy for the 2020 census.
- **AI projects:** recording what data trained or fed a model, and keeping personal data out of prompts where possible. See [AI security](ai_security.md) and [responsible AI](../07_ai_and_machine_learning/responsible_ai.md).

Finding personal data exposed on someone else's system does not give you the right to download or examine it. Testing needs written permission. Report it to the owner and practise only in legal labs. See [penetration testing](penetration_testing.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Collect less | Less to protect, less to report, simpler requests | Some future analysis is not possible |
| Short retention | Smaller breaches | Older history is gone |
| Consent as the basis | Clear user choice | Must be as easy to withdraw, and features must cope |
| Pseudonymise analytics data | Lower risk, still useful | The key must be protected, and duties remain |
| Delete from backups by expiry | Practical | Erasure is complete only after the backup cycle ends, so say so |
| Certification (ISO 27001, SOC 2) | Easier sales and a structure to follow | Time, fees and ongoing evidence |

## Common mistakes

1. **Treating a privacy notice as compliance.** The system has to do what the text says.
2. **Copying production data into test or AI tools.** Use generated or masked data.
3. **Deletion that misses copies.** Search indexes, caches, logs, exports and vendors hold data too.
4. **Pre-ticked boxes and bundled consent.** Consent should be a clear, separate choice.
5. **Buying a badge and stopping.** Controls that existed only in audit week fail in the other weeks.
6. **Assuming a foreign law cannot apply.** Check where your users are and what your customers' contracts require.

## What strong engineers know

- **Data you never collected cannot leak.** The strongest privacy control is often a question in design review: do we need this field, and for how long?
- **Design deletion at the start.** Adding erasure to a system with copies in ten places is a large project. A stable user identifier, known data flows and expiry on every store make it routine.
- **Encrypting per user can make deletion practical.** If each person's data has its own key, destroying the key can make old copies unreadable. Check that your legal and recovery needs accept this.
- **Evidence should come from the system.** Access reviews, change records and retention job logs produced automatically are more reliable than screenshots gathered before an audit.
- **Law is a floor.** Users judge you by surprise. If a use of data would upset them when they learned of it, rethink it even when it is allowed.

## Practice

1. **Inventory a form (30 min).** Take a form you have built or used. For each field write purpose, retention and who can see it. *Done when* you have removed or justified every field.
2. **Improve the grouping (45 min).** In part 1, find a generalisation with a smallest group of at least 2 that keeps the birth year. *Done when* you can say what detail you gave up.
3. **Budget queries (1 hour).** Extend part 2 with a class that refuses queries once total epsilon exceeds 1.0. *Done when* the fifth query at 0.25 is refused.
4. **Erasure drill (half a day).** In a project of your own, delete one test user completely. *Done when* you have listed every place their data was, including logs and backups, and how each is cleared.

## Check yourself

<details><summary>1. A database replaces names with random IDs and keeps the mapping table. Is it anonymous?</summary>

No. It is pseudonymised. The link can be restored, so it is usually still personal data.
</details>

<details><summary>2. In December 2026, must an Indian startup already follow the DPDP consent and breach notice rules?</summary>

Most of those duties start about May 2027. It should be preparing now, and other rules such as the CERT-In directions already apply. Confirm with a lawyer.
</details>

<details><summary>3. A vendor shows a SOC 2 Type 1 report. What is it missing that Type 2 gives?</summary>

Evidence that the controls operated over a period of time, not only that they were designed and in place on one date.
</details>

<details><summary>4. What happens to privacy as epsilon grows?</summary>

Noise gets smaller, answers get more accurate and the privacy protection gets weaker.
</details>

<details><summary>5. Why is "we take security seriously, so privacy is covered" wrong?</summary>

Perfectly protected data can still be collected without a basis, used for a new purpose or kept for ever.
</details>

## Watch and read

- [Protecting Privacy with MATH](https://www.youtube.com/watch?v=pT19VwBAqKA), minutephysics with the US Census Bureau. Why exact statistics leak and how noise helps.
- [gdpr-info.eu](https://gdpr-info.eu/art-5-gdpr/). The GDPR text, article by article. Start with Article 5.
- [NIST SP 800-226](https://csrc.nist.gov/pubs/sp/800/226/final). How to evaluate differential privacy guarantees.
- [PIB summary of the DPDP Rules](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf). A short official overview.

## Sources

Checked December 2026. Summaries only, not legal advice.

- [GDPR Article 5, principles](https://gdpr-info.eu/art-5-gdpr/)
- [GDPR Article 3, territorial scope](https://gdpr-info.eu/art-3-gdpr/)
- [GDPR Article 25, data protection by design and by default](https://gdpr-info.eu/art-25-gdpr/)
- [GDPR Article 33, breach notification](https://gdpr-info.eu/art-33-gdpr/)
- [GDPR Article 83, fines](https://gdpr-info.eu/art-83-gdpr/)
- [European Parliament legislative train: Digital Omnibus](https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package)
- [PIB: DPDP Rules, 2025 Notified](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)
- [MeitY: DPDP Rules, 2025, Gazette text](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf)
- [ISO/IEC 27001:2022](https://www.iso.org/standard/27001) and [Amendment 1:2024](https://www.iso.org/standard/88435.html)
- [AICPA: SOC for service organizations toolkit](https://www.aicpa-cima.com/resources/download/soc-for-service-organizations-toolkit)
- [PCI SSC: future-dated requirements of PCI DSS v4.x](https://blog.pcisecuritystandards.org/now-is-the-time-for-organizations-to-adopt-the-future-dated-requirements-of-pci-dss-v4-x)
- [NIST SP 800-226](https://csrc.nist.gov/pubs/sp/800/226/final)
- [US Census Bureau: Why the Census Bureau chose differential privacy](https://www2.census.gov/library/publications/decennial/2020/census-briefs/c2020br-03.pdf)

_Last reviewed: 2026-12_
