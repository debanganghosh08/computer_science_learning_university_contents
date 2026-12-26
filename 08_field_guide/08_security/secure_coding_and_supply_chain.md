# Secure coding and software supply chain

> Writing code that stays safe with bad input, and knowing that what you ship is made only of what you meant to include.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L4 | 25 minutes | [Security principles](security_principles.md), [Git](../02_programming/git.md), [CI/CD](../05_cloud_and_operations/ci_cd.md) | [SAR305](../../03_majors/security_architecture/year_3/SAR305_secure_sdlc_and_devsecops_architecture/README.md), [OV03A](../../04_overlaps/OV03_devsecops/OV03A_software_supply_chain_security/README.md) |

## What it is and why it exists

You write a small web service. You typed perhaps 500 lines. Then you run `pip install` or `npm install`, and hundreds of packages written by strangers arrive. Your build server turns all of it into one file, and that file runs with access to your database.

Two questions follow.

1. **Does my own code behave safely** when the input is hostile? This is **secure coding**.
2. **Is the thing I run really the thing I meant to build**, from parts I chose? This is **supply chain security**.

The **software supply chain** is everything between a developer's keyboard and a running program: source code, dependencies, build tools, the build server, package registries and the deployment step. A weakness at any point reaches the user. The OWASP Top 10 is a widely used list of web application risks. Its 2025 edition widened an older entry about outdated components into A03, Software Supply Chain Failures.

A few terms appear throughout:

- **Dependency:** code you did not write that your program needs.
- **Transitive dependency:** a dependency of a dependency. You never chose it, but you run it.
- **Artifact:** a file produced by a build, such as a package, a binary or a container image.
- **Provenance:** a record of how an artifact was built: from which source, by which system, with which steps.
- **Secret:** a password, API key, token or private key.

## How it works

### Secure coding: check at the boundary

Every value that comes from outside (a form, an API call, a file, a queue message, another service) is **untrusted** until your code has checked it.

The strongest habit is to **parse, not just check**. Turn raw input into a typed object in one place, and let the rest of the program accept only that object. Use an **allow-list**: describe what is permitted and reject everything else. A block-list of bad characters always misses one.

When data goes into a query, a page or a command, also use the safe interface for that destination, such as parameterised queries. [Web application security](web_application_security.md) shows these as vulnerable code next to fixed code.

Three more habits:

- **Deny by default.** Every endpoint checks who is calling and whether *this* caller may touch *this* record.
- **Fail closed.** If the permission service times out, refuse the request.
- **Say little in errors, log enough.** The user gets "something went wrong" and an ID. The log gets the detail, without passwords or tokens.

### Memory safety

In C and C++ the programmer manages memory by hand. Reading past the end of an array, or using memory after freeing it, are **memory safety bugs**. They often let crafted input crash a program or take control of it.

**Memory-safe languages** prevent most of these by design, through bounds checks, garbage collection or a compiler that tracks ownership. US and partner security agencies have asked software makers to publish a roadmap for moving to them, naming C#, Go, Java, Python, Rust and Swift as examples.

Rewriting everything is rarely realistic. Instead, teams write new components in a safe language, start with code that parses untrusted data, and harden the remaining C with compiler protections, sanitizers and fuzzing. **Fuzzing** means feeding a program huge amounts of random or mutated input to find crashes, on code you own or may test. See [the C language](../02_programming/c_language.md) and [Rust and Go](../02_programming/rust_and_go.md).

### Secrets

A secret in source code is copied into every clone and stays in Git history after you delete the line.

- Keep secrets in a secret manager, and hand them to the program at run time.
- Scan commits for secrets before they are pushed, and again on the server.
- Prefer short-lived credentials issued to a workload over long-lived keys. See [identity and access management](identity_and_access_management.md).
- If a secret leaks, **rotate it** (replace it and disable the old one). Deleting the commit is not enough.

### The supply chain, link by link

```mermaid
flowchart LR
    S["Source: review, branch protection, MFA"] --> B["Build: clean hosted builder, signed provenance"]
    D["Dependencies: pinned, hashed, reviewed"] --> B
    B --> A["Artifact: signed, SBOM attached"]
    A --> R["Registry: who may publish is controlled"]
    R --> V["Deploy: verify signature and provenance"]
    V --> P["Production: watch for new advisories"]
```

**Pinning and lockfiles.** A version range lets tomorrow's build include code nobody has seen. A **lockfile** records the exact version of every dependency, transitive ones included. It should also record a **hash**, a short fingerprint of the file's bytes, so that a changed file is rejected. Python's `pip` has a hash-checking mode (`--require-hashes`) for this.

**Choosing dependencies.** Before adding one, ask: do I need it, who maintains it, is the name spelled exactly right, what runs at install time, and how many packages does it bring along? **Typosquatting** is publishing a harmful package under a name close to a popular one.

**SBOM.** A **software bill of materials** is a machine-readable list of the components inside a product. The two common formats are SPDX and CycloneDX. When a new flaw is announced, an SBOM answers "are we affected, and where?" in minutes. In July 2026 CISA and partner agencies published updated minimum elements for SBOMs, replacing the 2021 list.

**Signing.** A signature shows who published an artifact and that it has not changed since. **Sigstore** offers another way: the signing tool (Cosign) creates a key pair for one use, the certificate authority Fulcio issues a short-lived certificate tied to your login identity, and the signature is recorded in a public append-only log called Rekor.

```mermaid
sequenceDiagram
    participant C as Build job
    participant F as Fulcio (certificate authority)
    participant L as Rekor (public log)
    participant D as Deploy step
    C->>F: Public key plus identity token
    F-->>C: Short-lived certificate for that identity
    C->>C: Sign the artifact, discard the private key
    C->>L: Record digest, signature and certificate
    D->>L: Fetch the log proof
    D->>D: Signature valid and identity the expected one?
```

"It is signed" means nothing until you check **who** signed it. Anyone can sign their own file.

**Build integrity.** SLSA (Supply-chain Levels for Software Artifacts, said "salsa") is a framework for this. In version 1.2 the Build track has these levels:

| Level | What is true |
|---|---|
| Build L0 | No guarantees |
| Build L1 | Provenance exists and says how the artifact was built |
| Build L2 | A hosted build platform generates and signs the provenance |
| Build L3 | The platform is hardened: builds cannot affect each other, and build steps cannot reach the signing key |

Version 1.2 also has a Source track, which covers how the source code itself is managed.

**Reproducible builds.** A build is reproducible when anyone with the same source, environment and instructions gets bit-for-bit the same output. Then a second, independent builder can check the first. Timestamps, file order and floating tool versions are the usual obstacles.

### The xz case

In March 2024 an engineer, Andres Freund, noticed that remote logins on a test system used unusual CPU time. He traced it to a compression library in XZ Utils. Versions 5.6.0 and 5.6.1 contained a deliberately planted backdoor (CVE-2024-3094). Someone had spent a long time contributing helpfully to a project with one tired maintainer, gained trust and release rights, and then added malicious code. The released archive files differed from what the Git repository showed.

The lessons are about process:

- Review what you **ship**, not only what is in the repository.
- A critical library maintained by one unpaid person is a risk for everyone who uses it. Fund it or help.
- Running the newest version immediately is not always safest. Most Linux distributions had taken the affected releases only into pre-release versions.
- A small unexplained slowdown is worth investigating.

In 2025 CISA warned of a self-spreading worm in the npm ecosystem that stole publishing tokens and used them to release infected versions of its victims' other packages. Short-lived publishing credentials and strong multi-factor authentication limit this kind of spread.

## Worked example

**Part 1: turn untrusted input into a trusted type.** One function decides what gets in. The account format is made up.

```python
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Transfer:
    to_account: str
    paise: int

ACCOUNT = re.compile(r"[A-Z]{4}[0-9]{8}")      # example format
MAX_PAISE = 10_000_000

def parse_transfer(body):
    """Return a Transfer or raise. Nothing unchecked leaves this function."""
    if not isinstance(body, dict) or set(body) != {"to_account", "paise"}:
        raise ValueError("expected exactly to_account and paise")
    account, paise = body["to_account"], body["paise"]
    if not isinstance(account, str) or not ACCOUNT.fullmatch(account):
        raise ValueError("bad account format")
    if type(paise) is not int or not 0 < paise <= MAX_PAISE:   # type(): True is also an int
        raise ValueError("amount must be a whole number in range")
    return Transfer(account, paise)

requests = [
    {"to_account": "DEMO12345678", "paise": 25000},
    {"to_account": "DEMO12345678", "paise": -25000},
    {"to_account": "DEMO12345678", "paise": "25000"},
    {"to_account": "DEMO12345678", "paise": True},
    {"to_account": "DEMO12345678\n", "paise": 100},
    {"to_account": "DEMO12345678", "paise": 100, "is_admin": True},
]
for body in requests:
    try:
        print("accept", parse_transfer(body))
    except ValueError as error:
        print("reject", error)
```

Output:

```text
accept Transfer(to_account='DEMO12345678', paise=25000)
reject amount must be a whole number in range
reject amount must be a whole number in range
reject amount must be a whole number in range
reject bad account format
reject expected exactly to_account and paise
```

**Part 2: a lockfile with hashes.** The team reviews some packages and records their hashes. Later the build downloads packages and compares. Names and contents are made up.

```python
import hashlib
import hmac

def fingerprint(data):
    return hashlib.sha256(data).hexdigest()

def write_lockfile(reviewed):
    return "\n".join(f"{name}=={version} {fingerprint(data)}"
                     for (name, version), data in sorted(reviewed.items()))

def verify(lockfile, downloaded):
    locked = {}
    for line in lockfile.splitlines():
        pin, digest = line.split()
        name, version = pin.split("==")
        locked[(name, version)] = digest
    findings = []
    for key in sorted(locked.keys() | downloaded.keys()):
        if key not in locked:
            status = "NOT IN LOCKFILE"
        elif key not in downloaded:
            status = "MISSING"
        elif hmac.compare_digest(fingerprint(downloaded[key]), locked[key]):
            status = "ok"
        else:
            status = "HASH MISMATCH"
        findings.append((f"{key[0]}=={key[1]}", status))
    return findings

reviewed = {
    ("colourlog", "2.1.0"): b"def log(msg): print(msg)\n",
    ("dateparse", "1.4.2"): b"def parse(s): return s.split('-')\n",
    ("httpmini", "0.9.1"): b"def get(url): ...\n",
}
lockfile = write_lockfile(reviewed)

downloaded = dict(reviewed)
downloaded[("dateparse", "1.4.2")] += b"# one line nobody reviewed\n"   # same name and version
del downloaded[("httpmini", "0.9.1")]
downloaded[("colourlogs", "2.1.0")] = b"def log(msg): print(msg)\n"    # one letter different

findings = verify(lockfile, downloaded)
for package, status in findings:
    print(f"{package:20} {status}")
problems = sum(status != "ok" for _, status in findings)
print("install blocked:" if problems else "install allowed:", problems, "problem(s)")
```

Output:

```text
colourlog==2.1.0     ok
colourlogs==2.1.0    NOT IN LOCKFILE
dateparse==1.4.2     HASH MISMATCH
httpmini==0.9.1      MISSING
install blocked: 3 problem(s)
```

A matching hash proves the bytes are the ones recorded, **not** that they are harmless.

## Where it is used

- **CI pipelines** run dependency scanning, secret scanning, static analysis (reading code for risky patterns without running it) and tests before merging.
- **Container platforms** can refuse to start images that lack an expected signature. See [cloud and container security](cloud_and_container_security.md).
- **Procurement.** Some customers ask suppliers for SBOMs and secure development evidence.
- **The NIST Secure Software Development Framework** (SSDF, SP 800-218) is a shared list of practices for that evidence. Version 1.1 is the final release; a 1.2 revision was published as a draft in December 2025.

Testing anything that is not yours needs written permission. See [penetration testing](penetration_testing.md) for legal labs.

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Pin and hash everything | Repeatable builds, surprise changes blocked | You must update on purpose, or you fall behind on fixes |
| Automatic update pull requests | Fixes arrive quickly | Review load, and a bad release arrives quickly too |
| Wait a few days before adopting a release | Time for others to notice a bad one | Urgent fixes need an exception path |
| Copy dependencies into your repository | Builds work offline, every change is visible | Large diffs, and you own the updates |
| Fail the build on every finding | Nothing slips past | People learn to bypass the gate |
| Block only new, serious, fixable findings | Developers keep trusting the gate | Old findings need a separate plan with owners |

A college project needs a lockfile, secret scanning and updates. A payment service also needs signed provenance, verified at deploy time.

## Common mistakes

1. **Checking input only in the browser.** Anyone can send a request without your page. Check on the server.
2. **Deleting a leaked key and moving on.** Assume it was copied. Rotate it, then check what it was used for.
3. **Generating an SBOM and filing it.** It helps only if someone matches it against new advisories and knows which systems run that build.
4. **Verifying that a signature exists, not who made it.** Pin the expected identity or key.
5. **Treating the build server as ordinary.** It can change what every user runs. Protect it like production: few people, short-lived credentials, no untrusted pull request code near secrets.

## What strong engineers know

- **The dependency you remove cannot be compromised.** Ten lines written by you are often better than a package with thirty transitive dependencies. Strong engineers count the whole tree before saying yes.
- **Triage by reachability and exposure, not by count.** A serious flaw in a function you never call, inside an internal batch job, may wait. A medium one on an internet-facing login cannot.
- **Plan the bad day before it comes.** The useful test is: "A popular package was malicious between Tuesday and Thursday. Which builds took it, and which secrets could it see?" Keep lockfiles, build logs and SBOMs so you can answer.
- **Fix classes of bugs, not single bugs.** A query helper that cannot concatenate strings, or a template engine that escapes by default, removes a whole family of mistakes. Make the safe path the easy path.
- **Signatures move trust, they do not remove it.** A perfectly signed build of malicious source is still malicious.

## Practice

1. **Harden a parser (45 min).** Add a `note` field (optional, at most 200 characters, no control characters) to `parse_transfer`. *Done when* you have one accepting and three rejecting test cases, and unknown fields are still refused.
2. **Audit your own dependency tree (1 hour).** For a project you own, count direct and transitive dependencies from its lockfile, and pick one you could remove. *Done when* you can name who maintains your three most important packages and when each last released.
3. **Extend the verifier (1 to 2 hours).** Add a list of made-up advisories (name, bad versions) and report affected packages even when their hash matches. *Done when* a correct hash and a known-bad version gives a blocked install.
4. **Map your pipeline (half a day).** For your own repository, draw each step from commit to running program and write who or what can change it. *Done when* every step has one named control, and you have written which SLSA Build level you meet today.

## Check yourself

<details><summary>1. A package's hash matches the lockfile. Is it safe?</summary>

No. It is the same file that was recorded earlier. If that file was harmful when recorded, the check still passes.
</details>

<details><summary>2. A developer pushed an API key, then removed it in the next commit. What now?</summary>

Treat it as leaked. It is still in history and may already be copied. Rotate the key, check its usage logs, then clean the repository if needed and add secret scanning.
</details>

<details><summary>3. What does SLSA Build L3 add over L2?</summary>

The build platform is hardened. Runs cannot influence each other, and user-defined build steps cannot get at the key that signs the provenance.
</details>

<details><summary>4. Your deploy step checks that images are signed. An attacker's image passes. How?</summary>

The check accepts any valid signature. It must also require the expected identity, such as your own build workflow.
</details>

<details><summary>5. Why is an allow-list better than a block-list?</summary>

An allow-list states the small set you expect, so anything new is refused. A block-list must predict every bad input, and unknown ones get through.
</details>

## Watch and read

- [The Internet Was Weeks Away From Disaster And No One Knew](https://www.youtube.com/watch?v=aoag03mSuXQ), Veritasium. The xz story and the human side of open-source maintenance.
- [Curiously Recurring C++ Bugs at Facebook](https://www.youtube.com/watch?v=lkgszkPnV8g), Louis Brandy, CppCon 2017. The mistakes careful C++ teams keep making.
- [SLSA specification](https://slsa.dev/spec/v1.2/). The framework itself.
- [OWASP Cheat Sheet Series: Secure Code Review](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html). A practical checklist for reviewing changes.

## Sources

Checked December 2026.

- [OWASP Top 10:2025, A03 Software Supply Chain Failures](https://owasp.org/Top10/2025/A03_2025-Software_Supply_Chain_Failures/)
- [CISA and partners: The Case for Memory Safe Roadmaps](https://www.cisa.gov/case-memory-safe-roadmaps)
- [pip documentation: Secure installs](https://pip.pypa.io/en/latest/topics/secure-installs/) (hash-checking mode)
- [CISA: 2026 Minimum Elements for a Software Bill of Materials](https://www.cisa.gov/resources-tools/resources/2026-minimum-elements-software-bill-materials-sbom)
- [Sigstore documentation: overview](https://docs.sigstore.dev/about/overview/)
- [SLSA v1.2: Build track basics](https://slsa.dev/spec/v1.2/build-track-basics)
- [Reproducible Builds: definition](https://reproducible-builds.org/docs/definition/)
- [oss-security: backdoor in upstream xz/liblzma](https://www.openwall.com/lists/oss-security/2024/03/29/4), Andres Freund, 29 March 2024
- [CISA alert on XZ Utils, CVE-2024-3094](https://www.cisa.gov/news-events/alerts/2024/03/29/reported-supply-chain-compromise-affecting-xz-utils-data-compression-library-cve-2024-3094)
- [Veritasium: the XZ backdoor story](https://www.youtube.com/watch?v=aoag03mSuXQ) (how the maintainer role was gained)
- [CISA alert: supply chain compromise impacting the npm ecosystem](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem) (September 2025)
- [NIST CSRC: SSDF project](https://csrc.nist.gov/projects/ssdf) and [the SSDF 1.2 draft announcement](https://csrc.nist.gov/news/2025/draft-ssdf-version-1-2)

_Last reviewed: 2026-12_
