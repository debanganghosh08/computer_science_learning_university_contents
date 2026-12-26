# Identity and access management

> Knowing who or what is asking, deciding what it may do, and taking that access away when it should end.

| Level | Reading time | Read first | Full courses |
|---|---|---|---|
| L2 → L3 | 30 minutes | [Authentication and authorisation](../04_software_engineering/authentication_and_authorization.md), [Security principles](security_principles.md) | [SEC303](../../03_majors/cybersecurity_defense/year_3/SEC303_identity_and_access_management/README.md), [SAR402](../../03_majors/security_architecture/year_4/SAR402_identity_architecture_at_scale/README.md) |

## What it is and why it exists

A company has 500 employees and 60 applications (example figures). Without a system, each application keeps its own list of users and passwords. A new hire waits days for accounts. Someone who changes teams keeps the old access and gains new access on top. Someone who leaves can still sign in to the three applications nobody remembered.

**Identity and access management (IAM)** is the set of systems and processes that fixes this. It answers four questions:

| Question | Name | Example |
|---|---|---|
| Who do you claim to be? | Identification | A username or employee number |
| Prove it | **Authentication** | Password, passkey, security key |
| What may you do? | **Authorisation** | Read marks, but not edit them |
| What did you do? | Accounting or audit | A log of sign-ins and changes |

"Who" is not only people. Servers, build pipelines, scripts and AI agents all sign in somewhere. These are **non-human** or **workload** identities.

The [authentication and authorisation](../04_software_engineering/authentication_and_authorization.md) page covers how one application does this in code. This page is about doing it across a whole organisation.

## How it works

### Single sign-on and federation

With **single sign-on (SSO)**, users prove who they are once, to an **identity provider (IdP)**. Applications trust the IdP instead of keeping passwords. **Federation** is that trust, often across organisations.

| Protocol | Job | Format | Typical use |
|---|---|---|---|
| **SAML 2.0** | Sign-in | XML assertions | Older and enterprise web applications |
| **OAuth 2.0** | Delegated access: let an app call an API for you | Access tokens | "Allow this app to read your calendar" |
| **OpenID Connect (OIDC)** | Sign-in, built on OAuth 2.0 | Signed ID token (JWT) | Modern web and mobile sign-in |
| **SCIM** | Create, update and remove accounts | REST with JSON | Provisioning from HR or the IdP |

OAuth alone does not tell an app who the user is. That is what OIDC adds.

```mermaid
sequenceDiagram
    participant U as Browser
    participant A as Application
    participant I as Identity provider
    U->>A: Open the app
    A->>U: Redirect to the identity provider with a request
    U->>I: Sign in, with a second factor or passkey
    I->>U: Redirect back with a one-time code
    U->>A: Deliver the code
    A->>I: Exchange the code, proving it started the request
    I->>A: ID token and access token
    A->>A: Verify signature, issuer, audience and expiry
    A->>U: Start a session
```

This is the authorisation code flow. The proof in the exchange step uses **PKCE**, which stops a stolen code from being useful. RFC 9700, the current OAuth security advice, requires it for public clients such as mobile and browser apps.

### Stronger sign-in

**Multi-factor authentication (MFA)** needs two different kinds of proof: something you know, have or are. Methods are not equal. A code from SMS or an app can be typed into a fake site. A **passkey** or hardware security key cannot be used that way, because it signs a challenge bound to the real site's name. This property is called **phishing resistance**.

A passkey is a key pair made for one site. The private key stays on your device or in an encrypted sync service, and the site stores only the public key. The web standard behind it is WebAuthn.

NIST's guideline SP 800-63B-4 also changed old password habits:

- At least 15 characters when the password is the only factor, and at least 8 inside MFA.
- No rules forcing symbols or mixed case.
- No forced periodic changes. Change on evidence of compromise.
- Reject passwords that appear on a blocklist of common or leaked ones.
- Codes sent by SMS or voice are a restricted method, so offer an alternative.

### Authorisation models

| Model | Rule looks like | Fits | Weak point |
|---|---|---|---|
| **RBAC** (role based) | Teachers may write marks | Clear job roles | Roles multiply |
| **ABAC** (attribute based) | Only for their department, with MFA | Fine conditions | Harder to review |
| **ReBAC** (relationship based) | Editors of a folder may edit its files | Sharing in documents and projects | Needs a relationship store |

Most real systems mix them: roles for the broad grant, attributes for the conditions.

### The life of an account

This is often called **joiner, mover, leaver**.

```mermaid
stateDiagram-v2
    [*] --> Joiner
    Joiner --> Active: HR record creates accounts and base roles
    Active --> Mover: team or job changes
    Mover --> Active: add new access and remove the old
    Active --> Leaver: employment ends
    Leaver --> Disabled: disable sign-in, end sessions and tokens
    Disabled --> Deleted: after the retention period
    Deleted --> [*]
```

The HR system should be the trigger, and provisioning should be automatic. **Access reviews** then ask owners, on a schedule, to confirm who still needs what.

### Privileged and workload access

**Privileged access** means administrator power. Keep separate admin accounts. Grant elevation **just in time**: for one task, for a limited period, with approval and a log. Keep a sealed emergency ("break glass") account, and alert whenever it is used.

**Workload identity** replaces long-lived secrets in code with short-lived credentials issued to a running program. A build job can present a signed token from the CI system, and the cloud returns temporary credentials. GitHub Actions supports this with OIDC. **SPIFFE** is an open standard for giving services such identities.

### Reading a cloud policy

This AWS policy allows reading report files over an encrypted connection and forbids deleting objects:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadReports",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::example-college-reports/*",
      "Condition": {"Bool": {"aws:SecureTransport": "true"}}
    },
    {
      "Sid": "NeverDelete",
      "Effect": "Deny",
      "Action": "s3:DeleteObject",
      "Resource": "*"
    }
  ]
}
```

Read it as **who** (the identity it is attached to), **what** (Action), **on what** (Resource) and **when** (Condition). Three rules matter: everything is denied unless something allows it; an explicit Deny beats any Allow; and limits such as organisation policies or permission boundaries cap what an identity policy can grant. So one policy rarely tells the whole story. Other clouds differ in detail.

## Worked example

This small engine combines roles and attributes. It denies by default, and any deny rule wins.

```python
# Role and attribute based access check. Deny by default; an explicit deny always wins.
ROLE_PERMISSIONS = {
    "student": {"marks:read"},
    "teacher": {"marks:read", "marks:write"},
    "registrar": {"marks:read", "marks:publish"},
}

DENY_RULES = [  # (name, test) evaluated on the attributes of each request
    ("not your own record", lambda u, a, r: "student" in u["roles"] and r["student"] != u["id"]),
    ("other department",    lambda u, a, r: "teacher" in u["roles"] and r["dept"] != u["dept"]),
    ("no second factor",    lambda u, a, r: a != "marks:read" and not u["mfa"]),
    ("results are locked",  lambda u, a, r: a == "marks:write" and r["published"]),
]


def decide(user, action, record):
    for name, denies in DENY_RULES:
        if denies(user, action, record):
            return f"DENY  ({name})"
    granting = sorted(role for role in user["roles"] if action in ROLE_PERMISSIONS.get(role, set()))
    return f"ALLOW (role {granting[0]})" if granting else "DENY  (nothing grants it)"


asha = {"id": "s1", "roles": {"student"}, "dept": "cs", "mfa": True}
meena = {"id": "t1", "roles": {"teacher"}, "dept": "cs", "mfa": True}
ravi = {"id": "t2", "roles": {"teacher"}, "dept": "cs", "mfa": False}
draft = {"student": "s1", "dept": "cs", "published": False}
final = {"student": "s2", "dept": "ee", "published": True}
locked = {"student": "s3", "dept": "cs", "published": True}

for label, user, action, record in [
    ("asha reads her marks", asha, "marks:read", draft),
    ("asha reads another's", asha, "marks:read", final),
    ("asha edits her marks", asha, "marks:write", draft),
    ("meena edits a draft", meena, "marks:write", draft),
    ("meena edits locked", meena, "marks:write", locked),
    ("meena reads other dept", meena, "marks:read", final),
    ("ravi edits without MFA", ravi, "marks:write", draft),
]:
    print(f"{label:<23} {decide(user, action, record)}")
```

Output:

```text
asha reads her marks    ALLOW (role student)
asha reads another's    DENY  (not your own record)
asha edits her marks    DENY  (nothing grants it)
meena edits a draft     ALLOW (role teacher)
meena edits locked      DENY  (results are locked)
meena reads other dept  DENY  (other department)
ravi edits without MFA  DENY  (no second factor)
```

Each refusal carries a reason. Log it, and support teams and auditors can see why a request failed. Production systems often keep such rules in a policy engine, so they are changed and tested in one place.

## Where it is used

- **Workplaces and colleges**, for email, internal tools and Wi-Fi sign-in.
- **Cloud platforms**, where IAM policy decides what each person and service can touch. See [cloud and container security](cloud_and_container_security.md).
- **Zero trust networks**, where identity and device state replace network location. See [network security](network_security.md).
- **Audits**, which ask who had access to what, who approved it and when it ended. See [privacy and compliance](privacy_and_compliance.md).
- **AI agents**, which need their own narrow, short-lived permissions. See [AI security](ai_security.md).

## Choices and trade-offs

| Choice | Gives you | Costs you |
|---|---|---|
| Central SSO | One place to enforce MFA and remove access | One place whose failure or takeover affects everything |
| Buying an identity service | Maintained protocols and features | Fees and dependence on a vendor |
| Running your own IdP | Full control | You patch, monitor and keep it available |
| Synced passkeys | Easy recovery across devices | Safety depends on the sync account |
| Device-bound keys | Stronger assurance | Lost keys need a recovery plan and spares |
| Short sessions | Stolen sessions expire sooner | Users sign in more often |
| Long-lived API keys | Simple to set up | Can leak unnoticed and are often not rotated |

## Common mistakes

1. **Adding access on a role change and removing nothing.** Permissions pile up over the years.
2. **Removing the person but not their tokens.** Disabling sign-in may leave sessions, API keys and personal tokens working.
3. **Weak recovery.** Strong MFA means little if a phone call to a help desk can reset it.
4. **Shared accounts.** Nobody can say who acted.
5. **Wildcards in policies.** `"Action": "*"` on `"Resource": "*"` grants everything.
6. **Using an access token as proof of identity.** Use the ID token for sign-in and validate every token's issuer, audience, signature and expiry.
7. **SSO everywhere except the important system.** The old admin console with its own password is the one that gets taken.

## What strong engineers know

- **The identity system is now the perimeter.** Whoever controls the IdP controls everything that trusts it. Protect its administrators with phishing-resistant keys and watch its configuration changes.
- **Recovery and enrolment are part of the attack surface.** Design how someone proves who they are after losing every device, before the first person does.
- **Sessions outlive sign-in.** MFA protects the moment of login. A stolen session cookie or token skips it, so limit lifetimes, allow revocation and re-check for sensitive actions.
- **Non-human identities are easy to forget.** Service accounts, keys and bots often have wide access and no owner. Give each an owner, a purpose and an expiry.
- **Least privilege is a loop, not a setup step.** Start narrow, use access logs to find unused permissions, remove them, and repeat.

## Practice

1. **Add SSO (2 hours).** Connect a practice app to a test identity provider using a maintained OIDC library. *Done when* tokens are verified and no password is stored by your app.
2. **Extend the engine (1 hour).** Add a time-limited admin role. *Done when* tests show it works before expiry and is refused after, with a fixed test clock.
3. **Turn on passkeys (20 min).** Add a passkey to one of your own accounts and note the recovery options. *Done when* you can say what happens if you lose your phone.
4. **Audit your own access (45 min).** List third-party apps connected to your Google or GitHub account. *Done when* each unused one is removed.

## Check yourself

<details><summary>1. What is the difference between OAuth 2.0 and OpenID Connect?</summary>

OAuth grants an application limited access to an API. OpenID Connect adds an ID token that tells the application who signed in.
</details>

<details><summary>2. Why can a passkey not be phished like a one-time code?</summary>

It is bound to the site's name, and the browser enforces this. A fake site with another name cannot obtain a usable signature, and there is no code for the user to type.
</details>

<details><summary>3. A policy allows s3:* and another statement denies s3:DeleteObject. Can the user delete an object?</summary>

No. An explicit deny wins over any allow.
</details>

<details><summary>4. An employee left yesterday and their account is disabled. What may still work?</summary>

Existing sessions, refresh tokens, API and SSH keys, local accounts outside SSO and shared passwords they knew. Each needs revoking or rotating.
</details>

<details><summary>5. Why prefer workload identity to an API key stored in CI settings?</summary>

The credential is issued for one job and expires soon. There is no long-lived secret to leak or rotate, provided the trust conditions are narrow.
</details>

## Watch and read

- [OAuth 2.0 and OpenID Connect (in plain English)](https://www.youtube.com/watch?v=996OiexHze0), Nate Barbettini. Start here for the flows. Check current advice in RFC 9700.
- [Passkeys in action](https://www.youtube.com/watch?v=SWocv4BhCNg), FIDO Alliance. A demonstration across devices and browsers.
- [NIST SP 800-63-4, Digital Identity Guidelines](https://pages.nist.gov/800-63-4/). Identity proofing, authentication and federation.
- [SPIFFE overview](https://spiffe.io/docs/latest/spiffe-about/overview/). Identity for services.

## Sources

Checked December 2026.

- [NIST SP 800-63B-4, authenticators](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) (passwords, SMS, phishing resistance)
- [W3C Web Authentication Level 3](https://www.w3.org/TR/webauthn-3/)
- [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html)
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700.html)
- [OASIS SAML 2.0 Technical Overview](https://docs.oasis-open.org/security/saml/Post2.0/sstc-saml-tech-overview-2.0.html)
- [RFC 7642: SCIM definitions and overview](https://rfc-editor.org/rfc/rfc7642)
- [AWS: policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html)
- [GitHub Actions: OpenID Connect](https://docs.github.com/en/actions/concepts/security/openid-connect)

_Last reviewed: 2026-12_
