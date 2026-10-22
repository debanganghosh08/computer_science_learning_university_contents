# Case studies: real solo and small-team software businesses

| Goal | Time | Level | Back to |
|---|---|---|---|
| Learn the repeatable patterns behind real small software businesses, from public records only, and learn how to research a case yourself | ~4 hours of reading plus one written case of your own | L3 → L4 | [Founder hub](README.md) |

Founder stories are the worst-sourced material in technology. Revenue screenshots are unaudited, "overnight success" stories omit the five earlier years, and survivorship bias means you mostly read about the ones that worked.

**The rules for this page.** Every company and project named here exists and has a public, checkable history: a repository with a licence and a commit log, a published blog post, a pricing page, a foundation's accounts, a stock-market filing or a press release. Where a figure is **publicly reported**, it is given with its source. Where a figure is not public, this page describes the **pattern** and says so, rather than inventing a number. Nothing here is a projection of what your business will earn.

Read this page with [open-source business models](open_source_business_models.md), which explains the licence mechanics behind several of these cases.

## 1. How to read a case study without being misled

| Question to ask | Why it matters |
|---|---|
| How long did it take before the first revenue? | Most "small" businesses are 3–10 years old. Timelines are the most commonly omitted fact |
| What did the founder already have? | An audience, a previous employer's network, savings, a spouse's income, a visa, a cheap city. These change the risk enormously |
| Who actually pays, and why? | The user and the payer are often different people. Find the budget |
| What is the distribution channel? | Nearly every durable case has one channel that works, not ten |
| What would have killed it? | Concentration in one customer, one platform, one licence decision, one person's health |
| Is the number audited, self-reported, or guessed by a third party? | Self-reported numbers are evidence of a claim, not of a fact |

**Analysis:** read at least one failure for every success. Public post-mortems (founders' own write-ups of shutdowns) are more instructive than growth stories, because they name the constraint that actually bound.

## 2. Open source as the distribution channel

These are projects where free, publicly licensed code brought the users, and something adjacent to the code was sold.

### curl — one maintainer, commercial support alongside

`curl` and `libcurl` have been developed since 1996 by Daniel Stenberg and ship in an enormous number of devices and operating systems. The code is free under a permissive MIT-style licence, and the project publishes its own history, security process and funding arrangements openly on [curl.se](https://curl.se/docs/history.html). The commercial side is **paid support**: Stenberg has worked on curl full time with commercial support offered through a company (wolfSSL), and he writes publicly on [daniel.haxx.se](https://daniel.haxx.se/) about the economics of being the maintainer of critical infrastructure.

**Pattern:** ubiquity does not pay by itself. The code was free and universal for two decades before the funding question was solved, and it was solved by selling *support and guarantees to companies that need them*, not by charging users.

### Sidekiq — a free library with commercial tiers

Sidekiq is a background-job system for Ruby, maintained for over a decade by Mike Perham. The open-source version is published under a copyleft licence, and Perham sells **Sidekiq Pro** and **Sidekiq Enterprise** as commercially licensed versions with additional features and support. He has written publicly about running it as essentially a one-person business.

**Pattern:** the classic small-scale [open core and dual licence](open_source_business_models.md#33-dual-licensing-and-commercial-exceptions) combination. It works because the free version is genuinely useful and widely deployed, and the paid features are the ones businesses — not hobbyists — need. The specific revenue figures are not audited; treat any number you read as self-reported.

### Plausible Analytics — self-host free, managed cloud paid

Plausible is a privacy-focused web analytics tool founded by Uku Täht and Marko Saric. The code is published under a strong copyleft licence that extends to network use, so anyone may self-host it for free, while the founders sell the **managed hosted service**. They have written openly on [plausible.io/blog](https://plausible.io/blog) about their business decisions, including why they chose that licence and how they market without advertising.

**Pattern:** "free to self-host, pay us to run it" converts the cost of operations into the product. The licence choice is strategic: a network-copyleft licence lets anyone host it for themselves, but makes it unattractive for a large competitor to run a closed, modified fork as a service ([licence implications](open_source_business_models.md#2-choose-the-licence-before-you-choose-the-model)).

### Tailwind Labs — free framework, paid component library, one-time price

Tailwind CSS is a widely used CSS framework released under the MIT licence; Tailwind Labs funds it by selling a commercial component and template library (now **Tailwind Plus**, previously Tailwind UI) as a **one-time purchase with lifetime access and free updates**. Adam Wathan and the team have written publicly about the model on [tailwindcss.com/blog](https://tailwindcss.com/blog) and in interviews.

**Pattern, and the risk the [pricing page](pricing_and_distribution.md#2-pricing-models) refers to.** A one-time, lifetime-access licence makes buying easy and avoids all subscription mechanics, but it has a structural consequence: **almost all revenue comes from new customers, while the obligation to keep shipping updates and support runs forever**. Every past buyer is a permanent cost and never a repeat payment. If new sales slow — a quiet quarter, a market shift, a competing free alternative — income falls immediately even though the work does not. This is a property of the pricing model, not a claim about any company's current trading; if you want to know how a specific business is doing, read what it publishes itself. The usual mitigations are a paid major-version boundary, a separate recurring product, or a team licence renewed per seat.

## 3. Open source that became a company

### Red Hat — support and certification on free software

Red Hat built a large business selling **subscriptions** (support, certified builds, security updates, lifecycle guarantees and indemnities) around software that anyone may download and compile. IBM acquired Red Hat in a deal **publicly announced at approximately US$34 billion** in October 2018 and completed in July 2019 ([IBM newsroom](https://newsroom.ibm.com/2019-07-09-IBM-Closes-Landmark-Acquisition-of-Red-Hat-for-34-Billion-Defines-Open-Hybrid-Cloud-Future)).

**Pattern:** the buyer is an enterprise that needs someone accountable, not a cheaper binary. Note the scale required: a services-and-support business grows roughly with headcount, which is why it suits either a very large company or a single consultant — and is hardest in the middle.

### GitLab — open core in a single repository

GitLab publishes a Community Edition under a permissive licence and sells higher tiers whose features live in the same repository under a commercial licence, with its product, pricing and even internal process documented in a public [handbook](https://handbook.gitlab.com/). It is a listed company, so its financial statements are public filings rather than self-reported figures.

**Pattern:** open core with a clear, published line between free and paid features. The published handbook itself became a distribution asset.

### Sentry — relicensing, then funding the commons

Sentry, an error-monitoring product, started under a permissive licence, moved to the source-available **Business Source License** in 2019, and then co-authored the **Functional Source License (FSL)** in 2023, a source-available licence that converts to MIT or Apache-2.0 after two years. Sentry also launched the **Open Source Pledge**, under which companies commit to paying maintainers in proportion to their engineering headcount; the pledge's terms are published at [opensourcepledge.com](https://opensourcepledge.com/).

**Pattern:** a company can be commercially protective of its own code and a payer into the ecosystem it depends on. It also shows the live industry argument about what "open source" means ([licence changes](open_source_business_models.md#5-licence-changes-and-forks)).

### Licence changes that produced forks

Three well-documented cases, all public:

| Company | Change | Consequence |
|---|---|---|
| Elastic | Elasticsearch and Kibana moved from Apache-2.0 to SSPL/Elastic License in 2021; Elastic added **AGPL-3.0** as an option in 2024 | AWS forked the last Apache-2.0 release as **OpenSearch**, now under the [OpenSearch Software Foundation](https://opensearch.org/) at the Linux Foundation |
| HashiCorp | Terraform and other products moved to the Business Source License in August 2023 | The **OpenTofu** fork was created and placed in the Linux Foundation ([opentofu.org](https://opentofu.org/)). IBM's acquisition of HashiCorp was announced in April 2024 and completed in 2025 |
| Redis | Moved from BSD to a dual source-available licence in March 2024; **AGPLv3** was added as an option with Redis 8 in 2025 | The **Valkey** fork was created under the Linux Foundation ([valkey.io](https://valkey.io/)) and was adopted by several cloud providers |

**Pattern:** if your code is permissively licensed and your users are large enough, a cloud provider can run it as a service and keep the revenue. Relicensing is the common defence, and a fork by the people who dislike the change is the common response. Both are legal; both cost goodwill; and in each case the **fork had to take a new name**, because trademarks, unlike code, are not forkable.

### ownCloud → Nextcloud

In 2016 ownCloud's founder, Frank Karlitschek, left and started **Nextcloud** as a fork with much of the engineering team. Both projects continued. It is the clearest small-scale example of the same lesson: with a copyleft licence and no exclusive copyright assignment, anyone — including the original author — can continue the code elsewhere, and the community may follow the people rather than the name.

## 4. Bootstrapped product businesses

### 37signals — recurring, then deliberately one-time

37signals (Basecamp, HEY) is one of the longest-running bootstrapped software companies, and its founders have published their operating philosophy in widely read books and on [37signals.com](https://37signals.com/). In 2024 it launched the **ONCE** line, selling software as a **one-time purchase that the customer installs and owns**, as a deliberate counter-position to subscriptions.

**Pattern:** pricing is positioning. The same company can sell subscriptions and one-time licences to different buyers, and publicising the *reason* for the model is itself marketing.

### Photopea — one developer, advertising-funded

Photopea is a browser-based image editor built and maintained by a single developer, Ivan Kutskir, funded by advertising and an ad-free subscription. He has discussed the project's economics publicly in interviews and on the project's own site.

**Pattern:** a free tool with very large usage and almost no marginal cost per user can be funded by advertising, which almost nothing else can. The constraint is that it requires enormous traffic; this is not a strategy for a tool with 500 users.

### Pinboard — a paid service with no growth ambition

Pinboard, a bookmarking service by Maciej Cegłowski, ran for many years as a deliberately small paid service with one operator, and he wrote publicly and bluntly about the realities of running it.

**Pattern:** charging from day one, keeping costs near zero and refusing to grow is a legitimate, durable strategy. It fails when the single operator cannot take a holiday, which is the known cost of this model.

### Ghost — a non-profit foundation shipping open-source software

Ghost is a publishing platform released under a permissive licence and operated by a non-profit foundation, which sells a managed hosting service (Ghost Pro) to fund development and publishes information about itself on [ghost.org/about](https://ghost.org/about/).

**Pattern:** the hosted-service model again, with a legal structure that makes the "we will not be acquired and relicensed" promise credible to users.

### India: bootstrapped and profitable without venture capital

| Company | Public record | Why it is worth studying |
|---|---|---|
| **Zerodha** | A registered Indian stockbroker; it publishes company results and writes openly about its decisions on [zerodha.com/z-connect](https://zerodha.com/z-connect/) and operates in a regulated sector with SEBI filings | Bootstrapped to large scale with no outside funding, in a market usually assumed to require it. It also funds open source and other startups through its Rainmatter initiative |
| **Frappe / ERPNext** | An open-source ERP under a copyleft licence, with a managed cloud offering; code and history are public at [github.com/frappe](https://github.com/frappe) | An Indian open-source product company using the self-host-free, pay-for-cloud model, serving customers worldwide |

**Pattern:** both sell to customers who pay for *reliability and compliance*, in rupees and at scale, with distribution built on being genuinely cheaper or more open than incumbents. Figures for these companies should be taken from their own published results and regulatory filings, not from news aggregators.

## 5. When the money does not arrive

These cases are as important as the successes, and all are documented in public.

- **core-js.** A JavaScript library depended on by an enormous share of the web, maintained largely by one person, Denis Pushkarev, who published a detailed public account of the funding problem and his circumstances in the project's repository in 2023. The dependency was nearly universal; the funding was not.
- **OpenSSL and Heartbleed (2014).** A severe vulnerability in cryptographic software used across the internet exposed that it was maintained by a very small, underfunded team. The response was institutional: the Linux Foundation's Core Infrastructure Initiative, and later a foundation and corporate support.
- **Log4Shell (2021).** A critical vulnerability in Apache Log4j, maintained by volunteers, triggered emergency work worldwide, government attention and new funding programmes for critical open-source projects (for example the OpenSSF's Alpha-Omega project).

**Pattern:** adoption is not revenue, and criticality is not leverage. If you intend to be paid for maintaining something, the payment mechanism has to be designed in from the start — a support contract, a commercial licence tier, a hosted service, or institutional funding ([the models](open_source_business_models.md)). Download counts never convert themselves into money.

**The maintainer's lesson for a solo founder.** Before you publish something you hope to live on, write down the sentence: "The person who will pay me is ___, and they will pay because ___." If you cannot finish it, you have a project, not a business. That is a fine thing to have — just do not plan your rent around it.

## 6. What the cases have in common

1. **Distribution came before monetisation.** In almost every case, free code, free writing or free tooling built the audience, and the paid thing was introduced to an audience that already existed.
2. **The buyer is rarely the enthusiast.** Companies pay for support, guarantees, compliance, convenience and someone to blame. Individuals pay for time saved and for identity.
3. **The licence decides who can compete with you.** This is the single most consequential early decision for anything open ([section 2 of the models page](open_source_business_models.md#2-choose-the-licence-before-you-choose-the-model)).
4. **Trademarks and names are the real moat on open code.** Every fork above had to rename.
5. **One-time pricing shifts the risk onto future sales**; recurring pricing shifts it onto retention. Neither is free.
6. **Concentration is the usual cause of death:** one customer, one platform's rules, one channel, one person's health.
7. **Timelines are long.** The durable cases are measured in years of compounding, usually alongside other income at the start.

## 7. How to research a case yourself

Do this before you quote any founder number, including in your own portfolio write-ups.

1. **Start with the company's own publications:** blog, pricing page, changelog, handbook, about page.
2. **Read the repository, not the marketing.** `LICENSE` and its history, `CONTRIBUTING.md`, the commit log, the number of distinct contributors, the issue response times. A licence change is a dated commit, which makes it a hard fact.
3. **Use the filings when the company is listed or regulated** (stock-exchange filings, company registry filings, regulator disclosures). These are audited; blog posts are not.
4. **Check archived pricing pages** with the Internet Archive's Wayback Machine to see how a price actually moved over time.
5. **Treat podcasts, interviews and revenue screenshots as self-reported claims.** Cite them as "the founder has said", never as a measured fact.
6. **Record the date you checked.** Prices, licences and ownership all change.

## 8. Practice

1. **Write one case study** of a real small software business that is not on this page, in 600 words, using only public sources. Include: timeline, who pays, licence (if any), channel, and the one thing that could have killed it. Cite every number with a link and a date; where you could not find a number, write that you could not.
2. **Write the failure version.** Find a public shutdown post-mortem and write 300 words on the binding constraint. State what the founder says it was and whether the evidence supports it.
3. **Apply it to yourself.** Finish the sentence from section 5 for your own idea, then list the three cases on this page whose model is closest to yours and what each would predict about your main risk.
4. **Licence decision.** For your own project, write one paragraph choosing a licence and a model, and name the competitor your choice is meant to deter ([models page](open_source_business_models.md#8-a-decision-checklist)).

## Feeds into

[LCH502](../../05_shared_years_3_to_5/LCH502_career_launch_and_founder_studio/) (the founder track's week-14 written review), [pricing and distribution](pricing_and_distribution.md), and the case-study writing method in [portfolio and writing](../06_portfolio_resume_github/case_studies_and_writing.md).

## Sources

All checked October 2026. Company and project pages are primary sources for their own models; licences and licence-change dates are checkable in each project's repository history.

1. curl. *History of curl* and project funding pages. https://curl.se/docs/history.html ; Daniel Stenberg's blog. https://daniel.haxx.se/
2. Sidekiq. Project and commercial editions. https://sidekiq.org/
3. Plausible Analytics. Blog and self-hosting documentation. https://plausible.io/blog
4. Tailwind CSS. Blog and Tailwind Plus licence terms. https://tailwindcss.com/blog
5. IBM. *IBM Closes Landmark Acquisition of Red Hat for $34 Billion* (9 Jul 2019). https://newsroom.ibm.com/2019-07-09-IBM-Closes-Landmark-Acquisition-of-Red-Hat-for-34-Billion-Defines-Open-Hybrid-Cloud-Future
6. GitLab. *The GitLab Handbook*. https://handbook.gitlab.com/
7. Open Source Pledge. https://opensourcepledge.com/
8. OpenSearch. https://opensearch.org/ ; OpenTofu. https://opentofu.org/ ; Valkey. https://valkey.io/
9. Nextcloud. https://nextcloud.com/
10. 37signals. https://37signals.com/
11. Ghost. *About Ghost*. https://ghost.org/about/
12. Zerodha. *Z-Connect* blog. https://zerodha.com/z-connect/
13. Frappe. Source repositories. https://github.com/frappe
14. OpenSSF. *Alpha-Omega project*. https://alpha-omega.dev/
15. Internet Archive. *Wayback Machine* (method for checking historical pricing pages). https://web.archive.org/

Cited by title and author without a URL, because the stable location of the specific post should be found from the project's own site rather than guessed: Denis Pushkarev's 2023 statement on funding `core-js` (published in the core-js repository); Ivan Kutskir's published interviews about Photopea; Maciej Cegłowski's writing on operating Pinboard; Mike Perham's writing on running Sidekiq commercially.

_Last reviewed: 2026-10_
