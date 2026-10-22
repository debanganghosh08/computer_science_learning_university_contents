# Open-source business models

| Goal | Time | Level | Back to |
|---|---|---|---|
| Choose a licence and a revenue model that fit each other, know what a competitor may legally do with your code, and know how licence changes and forks actually work | ~1 week of the LCH502 founder track | L3 → L4 | [Founder hub](README.md) |

Publishing code openly is a **distribution strategy**, not a business model. It can get you users, contributors, credibility and job offers faster than almost anything else; it does not, by itself, produce revenue. The money comes from something next to the code: running it, supporting it, guaranteeing it, extending it, or being paid to maintain it.

This page covers the real models, the licence that each one needs, and the mechanics of licence changes and forks. The companies and projects named here are used as examples with public histories; several are discussed in more detail in [case studies](case_studies.md).

> **Not legal advice.** Licensing, trademarks and contributor agreements are law. This page explains the concepts and the standard documents so you can have a useful conversation with a lawyer, and names free authoritative references. For contracts and IP in client work, see [freelancing and consulting §4](freelancing_and_consulting.md#4-contracts) and [PRO301](../../05_shared_years_3_to_5/PRO301_professional_practice_ethics_law_and_responsible/).

## 1. What people actually pay for

Users of free software pay for the things the download does not include.

| What is sold | Who buys it | Example of the form it takes |
|---|---|---|
| **Operation** | Teams who could self-host but would rather not | A managed cloud service with backups, scaling and an uptime commitment |
| **Accountability** | Regulated and enterprise buyers | Support contracts, response-time commitments, security patch guarantees, indemnities |
| **Features only organisations need** | Companies, not individuals | Single sign-on, audit logs, fine-grained permissions, multi-region, long-term support |
| **Permission** | Companies that cannot accept your copyleft terms | A commercial licence for the same code |
| **Time** | Everyone | Ready-made components, templates, integrations and training |
| **The work itself** | Companies and institutions that depend on you | Sponsorship, grants, foundation funding, retainers |

**The founder's sentence.** Before you publish, finish this: "The person who will pay me is ___, and they will pay because ___." If the second blank is "because they like the project", you have a project and not yet a business. That is a legitimate thing to have, but plan your income elsewhere ([case studies §5](case_studies.md#5-when-the-money-does-not-arrive)).

## 2. Choose the licence before you choose the model

The licence decides what a competitor — including a cloud provider a thousand times your size — may legally do with your code. Choosing it late, or changing it later, is expensive.

| Licence family | Examples | What someone else may do | Which models it supports |
|---|---|---|---|
| **Permissive** | MIT, Apache-2.0, BSD-2/3-Clause, ISC | Anything, including shipping it inside closed products and running it as a paid service, with attribution (Apache-2.0 also grants patent rights and requires notice of changes) | Maximum adoption; support and services; paid add-ons; hosted service (but anyone else may host it too) |
| **Weak copyleft** | LGPL-2.1/3.0, MPL-2.0 | Link to it from closed software; must publish changes to the library (MPL: per file) | Libraries that want wide use plus contributions back; dual licensing |
| **Strong copyleft** | GPL-2.0, GPL-3.0 | Distribute it, but derived works distributed to others must be under the same licence | Dual licensing; deterring closed forks |
| **Network copyleft** | AGPL-3.0 | As GPL, and users interacting with it **over a network** must be able to get the source of the running version | Self-host-free / paid-cloud; deters closed SaaS competitors |
| **Source-available (not open source)** | Business Source License (BUSL) 1.1, Functional Source License (FSL), Elastic License 2.0, Server Side Public License (SSPL) | Read, modify and usually self-use, but a **use limitation** applies — typically no competing hosted service. BUSL and FSL convert to an open licence after a delay (FSL after two years, to MIT or Apache-2.0; BUSL at a stated change date, commonly to Apache-2.0) | Protecting a hosted business while keeping the code readable. Note: these do not meet the [Open Source Definition](https://opensource.org/osd), so do not call them open source |
| **Public domain dedication** | CC0, Unlicense | Everything, with no attribution | Rarely useful commercially; some patent and jurisdiction questions |

**Practical rules.**

1. **Permissive maximises adoption; copyleft maximises leverage.** If your goal is for your code to be everywhere (a library, a client, a standard), choose MIT or Apache-2.0. If your goal is to sell the only legal closed version, you need copyleft plus ownership (section 3.3).
2. **AGPL-3.0 is the standard answer to "a cloud provider will host my product".** It is accepted as open source, keeps self-hosting free for users, and makes a closed, modified competing service impractical. Several companies have moved *to* AGPL for exactly this reason.
3. **Use the licence's own canonical text, and an SPDX identifier** (for example `SPDX-License-Identifier: Apache-2.0`) in a `LICENSE` file and file headers. Do not hand-edit licence text. [choosealicense.com](https://choosealicense.com/) is a practical starting guide; the [SPDX licence list](https://spdx.org/licenses/) is the canonical identifier list.
4. **Check your dependencies' licences before you pick yours.** A GPL dependency constrains what you may distribute; a permissive dependency does not. Keep a generated dependency-licence report in CI.
5. **If you want the option to relicense or dual-licence later, you must own or be licensed all the rights from day one** (section 6). Most projects that could not relicense had no contributor agreement.
6. **"Open source" has a definition.** The Open Source Initiative maintains it, and reserves approval for licences that meet it. Calling a source-available product "open source" in your marketing is the fastest way to lose the goodwill you published the code to earn.

## 3. The models

### 3.1 Open core

A freely licensed core product plus commercially licensed features aimed at organisations.

- **Who pays:** companies needing single sign-on, audit logs, RBAC, compliance reporting, high availability or long-term support.
- **Licence implications:** the core can be permissive or copyleft; the paid features are proprietary and must be kept clearly separated — a separate repository, a separate directory with its own licence file, or a plugin boundary. GitLab publishes both in one repository with per-directory licensing and a public [handbook](https://handbook.gitlab.com/) describing where the line sits.
- **Examples with public histories:** GitLab; Sidekiq (free library plus commercially licensed Pro and Enterprise editions); many database and observability products.
- **Failure modes:** putting too much in the paid tier kills adoption; putting too little kills revenue. Moving a previously free feature into the paid tier is the most reliable way to anger your community. Decide the line by **buyer type** ("do individuals need this?") and publish it.

### 3.2 Hosted service (the most common model today)

You run the software for customers. Self-hosting stays free.

- **Who pays:** everyone who values not operating a database, not patching servers and not being on call.
- **Licence implications:** this model is only safe if a larger provider cannot trivially copy it. With a permissive licence they can; with AGPL-3.0 they can host it but must publish their modified source; with a source-available licence they may be forbidden to host it at all. Plausible uses network copyleft with a paid cloud; Ghost pairs a permissive licence with a non-profit foundation running the hosted service.
- **Failure modes:** your margins are now an operations problem (see [unit economics](pricing_and_distribution.md#3-unit-economics-including-ai-costs)); support load grows with customers; and you are competing on reliability, which is expensive for one person.

### 3.3 Dual licensing and commercial exceptions

The same code is offered under a copyleft licence **and** under a paid commercial licence for those who cannot accept copyleft terms.

- **Who pays:** companies shipping closed products that embed your library, or running modified versions as a service without publishing their changes.
- **Licence implications:** this model **requires that you hold the rights to the whole codebase**. In practice that means a Contributor Licence Agreement (CLA) granting you a broad licence, or copyright assignment. A Developer Certificate of Origin (DCO) sign-off is *not* enough: it certifies the contributor's right to submit, it does not give you permission to relicense their work.
- **Examples:** the long-standing GPL-plus-commercial model of MySQL and of Qt; Sidekiq at small scale.
- **Failure modes:** a CLA deters some contributors; enforcement requires you to notice violations; and the model only works if the copyleft terms are genuinely inconvenient for your buyers.

### 3.4 Support, services, training and productised consulting

Sell your time and your guarantees around freely available software.

- **Who pays:** enterprises that need someone contractually responsible; teams adopting the technology; organisations needing migrations and audits.
- **Licence implications:** none, which is the attraction. It works with any licence, including other people's code — this is how a single consultant can build an income around a project they do not own ([freelancing and consulting](freelancing_and_consulting.md)).
- **Examples:** Red Hat's subscription business at the largest scale; commercial support for `curl` at the smallest.
- **Failure modes:** revenue scales with hours, so it does not compound; and expertise can be commoditised by good documentation — including yours. Productise it ("a fixed-scope performance audit") to escape hourly billing.

### 3.5 Sponsorship, grants and foundations

Be paid to maintain the thing, by the people who depend on it.

- **Who pays:** companies with the project in production, foundations, and public funders.
- **How:** [GitHub Sponsors](https://github.com/sponsors) and [Open Collective](https://opencollective.com/) for individuals and small projects; corporate programmes such as the [Open Source Pledge](https://opensourcepledge.com/); institutional funders such as the [Sovereign Tech Agency](https://www.sovereign.tech/), [NLnet](https://nlnet.nl/) (including EU NGI funds) and the [OpenSSF's Alpha-Omega](https://alpha-omega.dev/); foundations that hold a project's assets and employ or fund maintainers (the [Linux Foundation](https://www.linuxfoundation.org/), the [Apache Software Foundation](https://apache.org/), [CNCF](https://www.cncf.io/), the [Python Software Foundation](https://www.python.org/psf/)); and the Blender Foundation's [Development Fund](https://fund.blender.org/), which publishes its income.
- **Licence implications:** foundations usually require a permissive or well-known licence, a neutral trademark holding and open governance. You give up unilateral control, including the ability to relicense, in exchange for durability and institutional money.
- **Failure modes:** sponsorship rarely replaces a salary for a small project, and it is usually the *last* funding to arrive rather than the first. The honest record of what happens when adoption is huge and funding is not is in [case studies §5](case_studies.md#5-when-the-money-does-not-arrive). Grants are project-shaped and time-limited, so they fund work, not a business.

### 3.6 Paid add-ons, components and marketplaces

Free framework or platform, paid things to use with it.

- **Who pays:** developers and teams buying time: component libraries, templates, themes, plugins, integrations, paid extensions in a platform marketplace.
- **Licence implications:** the free part can be permissive (maximum adoption is the point); the paid artefacts are sold under your own commercial licence terms, which must state clearly how many developers, projects or end products are covered, and whether end users of the buyer's product receive any rights.
- **Examples:** Tailwind CSS (MIT) funded by the commercial Tailwind Plus component library; plugin ecosystems around content and e-commerce platforms.
- **Failure modes:** a one-time price makes all revenue depend on **new** sales while support obligations last forever ([case studies §2](case_studies.md#2-open-source-as-the-distribution-channel)); marketplaces take a commission and can change their rules; and your free framework's success can be copied by a competitor selling the same kind of add-on.

### 3.7 Foundation or non-profit stewardship

Put the project in a structure that cannot be sold or relicensed, and fund it with a service or with donations.

- **Why:** it makes the promise "this will stay open" credible to users who have been burned by relicensing, which is itself a competitive advantage after the events in section 5.
- **Licence implications:** typically permissive or copyleft, held by the foundation; trademarks held by the foundation too. You cannot later dual-licence.
- **Examples:** Ghost (non-profit foundation plus paid hosting); the Linux Foundation hosting forked projects such as OpenSearch, OpenTofu and Valkey.

## 4. The models compared

| Model | Who pays | Licence that fits | Scales without you? | Main risk |
|---|---|---|---|---|
| Open core | Companies needing enterprise features | Permissive or copyleft core, proprietary tier | Yes | The free/paid line |
| Hosted service | Anyone avoiding operations | AGPL-3.0, or source-available | Yes | Operations, support load, margins |
| Dual licence | Companies that cannot accept copyleft | Copyleft **plus full ownership** | Yes | Needs a CLA; enforcement |
| Support and services | Enterprises needing accountability | Any | No (hours-bound) | Does not compound; commoditisation |
| Sponsorship and foundations | Dependants, funders, institutions | Permissive, open governance | Partly | Rarely a salary; gives up control |
| Paid add-ons and components | Developers buying time | Permissive core, commercial artefacts | Yes | One-time revenue; marketplace rules |

**Combinations are normal.** The common small-business stack is: permissive or AGPL core → paid hosted tier → support contracts for the two largest customers → sponsorship as a small supplement.

## 5. Licence changes and forks

Three public, well-documented cases define current practice:

| Change | Year | Fork that followed |
|---|---|---|
| Elasticsearch and Kibana: Apache-2.0 → SSPL / Elastic License (AGPL-3.0 added as an option in 2024) | 2021 | **OpenSearch**, forked by AWS from the last Apache-2.0 release; now at the Linux Foundation |
| HashiCorp products including Terraform: MPL-2.0 → Business Source License | 2023 | **OpenTofu**, at the Linux Foundation |
| Redis: BSD → dual source-available licence (AGPLv3 added as an option in 2025) | 2024 | **Valkey**, at the Linux Foundation, adopted by several cloud providers |

Also instructive: MongoDB's move to SSPL in 2018, a licence the OSI did not approve; Grafana's move from Apache-2.0 to AGPLv3 in 2021; Sentry's move to BUSL and then to the FSL it co-authored; and the 2016 **ownCloud → Nextcloud** fork, in which the founder and much of the team continued the project under a new name.

**What this teaches.**

1. **You can only relicense what you own.** With no CLA or assignment, you must get permission from every contributor whose code remains, or remove it. Check this *before* you need it.
2. **A licence change applies to new releases, not old ones.** Code already released under a permissive licence stays available under it forever, which is exactly what each fork above started from.
3. **Trademarks, not code, are the moat.** Every fork had to take a new name. Register your project's name and publish a trademark policy if the name matters to you.
4. **Users judge the governance, not the wording.** A unilateral change by a single company is read as a change of promise; the response is a fork hosted by a neutral foundation, which usually attracts the cloud providers who were the original target.
5. **If you may need protection later, start with AGPL-3.0 rather than permissive.** It is accepted as open source, so it costs you no legitimacy, and it closes the hosted-competitor gap without a future relicensing fight.
6. **Announce changes with the reasoning, a transition period and the old releases left intact.** Most of the damage in the cases above came from the suddenness, not the terms.

## 6. Trademarks, CLAs and governance

| Instrument | What it does | When a solo founder needs it |
|---|---|---|
| **Trademark** on the project name and logo | Stops others from shipping something else under your name, including a fork | As soon as the name has value; check availability before naming |
| **CLA** (contributor licence agreement) | Gives you a broad licence to contributions, enough to relicense or dual-licence | Only if you need dual licensing or may relicense. It costs you some contributors |
| **DCO** (developer certificate of origin) sign-off | Contributor certifies they have the right to submit | The lighter default for most projects; sufficient if you will never relicense |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `GOVERNANCE.md` | Say how contributions, conduct, vulnerability reports and decisions work | From the first public release. `SECURITY.md` especially: someone will find a vulnerability |
| **Commercial licence terms** for paid artefacts | Define developers, projects and redistribution rights covered | Before the first sale |

**Security obligations come with adoption.** Publish a vulnerability-reporting address and a response commitment you can keep, keep a dependency and licence inventory (an SBOM is the standard artefact), and sign your releases. If you take money for the software, these become contractual expectations rather than courtesies.

## 7. Running this from India

- **Classification matters for tax.** Selling a commercial software licence, a hosted subscription, support hours and training can be treated differently for GST, and sales to customers abroad are usually an export of services. Get the classification right on your first invoice rather than the hundredth ([India company basics](india_company_basics.md#5-gst), [receiving foreign payments](india_company_basics.md#7-receiving-foreign-payments)).
- **Sponsorship and donations are not the same as sales** for tax or for banking; ask your CA how to receive and record them before you add a donate button.
- **Indian open-source product companies exist and are studyable**, including Frappe/ERPNext's self-host-free, paid-cloud model, and community institutions such as FOSS United ([case studies §4](case_studies.md#4-bootstrapped-product-businesses)).
- **Pricing for two markets at once** (rupee plans and dollar plans) is covered in [pricing and distribution §4](pricing_and_distribution.md#4-india-and-global-pricing).

## 8. A decision checklist

Answer these in writing before your first public release.

1. **Who pays, and for what?** One sentence (section 1).
2. **Can a cloud provider or a large vendor run my code as a competing service?** If yes and that would end my business → AGPL-3.0, or a source-available licence with the honest label.
3. **Do I need to be able to sell a non-copyleft version later?** If yes → copyleft plus a CLA from day one.
4. **Where is the free/paid line, by buyer type?** Write it down and publish it.
5. **Who owns the trademark, and have I checked the name?**
6. **What are my dependencies' licences, and do they allow what I plan?**
7. **What do I owe users?** Security contact, release cadence, support channel, and what the free tier may expect.
8. **What is my runway if revenue starts in month 18?** ([Which path, when](README.md#which-path-when))

## 9. Practice

1. **Licence and model memo (1 page).** For your own project: the licence with the SPDX identifier, the model from section 3, the buyer sentence, and the competitor your licence choice is meant to deter. Add the dependency-licence report from your build.
2. **Read three licences in full**: MIT, AGPL-3.0 and one source-available licence (BUSL 1.1 or FSL). Write 150 words on what each forbids a competitor from doing.
3. **Audit a real project.** Pick an open-source product company, find its `LICENSE` history in git, and write a timeline of its licensing with dates and commits. State what the change was protecting.
4. **Publish the governance files.** Add `LICENSE`, `CONTRIBUTING.md`, `SECURITY.md` and a DCO or CLA decision to a repository of yours, and explain the choice in the README.
5. **Price one paid artefact** from section 3.6 and write its commercial licence terms in plain English: who may use it, on how many projects, and what their end users get.

## Feeds into

[Pricing and distribution](pricing_and_distribution.md), [case studies](case_studies.md), [LCH502](../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/) founder track, and the open-source contribution path in [06 Portfolio](../06_portfolio_resume_github/open_source.md).

## Sources

All checked October 2026. Licences are cited to their canonical text; licence-change dates are checkable in each project's repository history and announcement posts.

1. Open Source Initiative. *The Open Source Definition* and approved licences. https://opensource.org/osd ; https://opensource.org/licenses
2. SPDX. *SPDX License List*. https://spdx.org/licenses/
3. GitHub. *Choose an open source license*. https://choosealicense.com/
4. GNU Project. *GPL-3.0*, *LGPL-3.0* and *AGPL-3.0* licence texts and FAQ. https://www.gnu.org/licenses/
5. Apache Software Foundation. *Apache License 2.0*; contributor licence agreements. https://www.apache.org/licenses/LICENSE-2.0 ; https://www.apache.org/licenses/contributor-agreements.html
6. MariaDB. *Business Source License 1.1*. https://mariadb.com/bsl11/
7. Functional Source License. https://fsl.software/
8. Elastic. *Elastic License 2.0*. https://www.elastic.co/licensing/elastic-license
9. MongoDB. *Server Side Public License*. https://www.mongodb.com/licensing/server-side-public-license
10. Developer Certificate of Origin 1.1. https://developercertificate.org/
11. OpenSearch. https://opensearch.org/ ; OpenTofu. https://opentofu.org/ ; Valkey. https://valkey.io/
12. GitLab. *The GitLab Handbook*. https://handbook.gitlab.com/
13. Open Source Pledge. https://opensourcepledge.com/
14. Funders: Sovereign Tech Agency https://www.sovereign.tech/ ; NLnet https://nlnet.nl/ ; OpenSSF Alpha-Omega https://alpha-omega.dev/ ; GitHub Sponsors https://github.com/sponsors ; Open Collective https://opencollective.com/ ; Blender Development Fund https://fund.blender.org/
15. Foundations: Linux Foundation https://www.linuxfoundation.org/ ; Apache Software Foundation https://apache.org/ ; CNCF https://www.cncf.io/ ; Python Software Foundation https://www.python.org/psf/
16. Project examples and their own documentation: https://curl.se/ ; https://sidekiq.org/ ; https://plausible.io/ ; https://tailwindcss.com/ ; https://ghost.org/about/ ; https://nextcloud.com/

_Last reviewed: 2026-10_
