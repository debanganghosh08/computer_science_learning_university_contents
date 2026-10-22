# DAN · Data Analysis and Analytics: interview question bank

| Role and market | Levels | Practise with | Score with |
|---|---|---|---|
| [DAN role page](../../01_market_map/roles/DAN_data_analysis.md) · [Data Analysis major](../../../03_majors/data_analysis/README.md) | NG → Mid → Sr | [Mock kit 4.7 SQL](../how_to_run_a_mock_with_any_llm.md#47-sql-45-minutes) · [Kit 4.6 data case](../how_to_run_a_mock_with_any_llm.md#46-data-case-analytics-or-product-45-minutes) · [Day 4 simulation](../simulation_days.md#4-day-4-data-analyst-new-grad-or-mid-level) | [Rubrics](../rubrics.md), especially sections 9, 5 and 8 |

Analyst loops are the most AI-exposed in this curriculum, and the questions have adjusted. Every analytics tool now writes SQL and charts on request, and the vendors publish the limits themselves: Microsoft states that without a prepared semantic model Copilot "can misinterpret the data and return generic or inaccurate results" ([Microsoft Learn](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction)). The benchmarks agree that the hard part is unsolved: the best text-to-SQL systems reach about 83% execution accuracy on BIRD against roughly 93% for human experts ([BIRD](https://bird-bench.github.io/)), and on DABstep's multi-step analysis tasks the best agent solved 14.55% of the hard set ([arXiv 2506.23719](https://arxiv.org/abs/2506.23719)). So interviews test the part that is scarce: a precisely defined metric, a query whose grain you can defend, evidence that supports the claim you are making, and a recommendation someone can act on.

## 1. The typical loop

| Round | Duration | What it tests | AI policy you may meet | Mock brief |
|---|---|---|---|---|
| Online assessment | 45–90 min | Timed SQL, sometimes spreadsheet tasks, aptitude or statistics | AI-off and proctored ([README §4](../README.md#4-online-assessments-and-ai-proctoring)) | Kit 4.7 |
| Live SQL | 45–60 min | Joins, windows, deduplication, cohorts, top-N with ties; explaining a query's grain aloud | Almost always AI-off | Kit 4.7 |
| Statistics and experiments | 45 min | p-values, intervals, power, SRM, peeking, Simpson's paradox | AI-off | Kit 4.6 warm-up |
| Case study or product sense | 45–60 min | "Orders fell 8%", "pick a north-star metric", "should we launch?" | AI-off | Kit 4.6 |
| Guesstimate or market sizing | 15–30 min | Decomposition, stated assumptions, sanity checks | AI-off | Kit 4.6, appended |
| Take-home, dashboard critique or presentation | 2 h – 2 days | Build, critique or present an analysis to a mixed panel | Often AI-allowed, then a defence of every number | Day 4, take-home brief |
| Behavioural and hiring manager | 45 min | A time your analysis changed a decision, or was wrong | AI-off | Kit 4.11, 4.12 |

**Level differences.** NG: the SQL rounds and one case; a clean portfolio project and a correct live query carry the loop. Mid: the case and the experiment round decide the level, plus how well you defend a take-home. Sr and analytics lead: owning metric definitions across teams, choosing which questions deserve analysis, and shaping a decision in writing for executives.

**India notes.** Guesstimates ("how many UPI QR codes are at kirana stores in Pune?") are common in analyst loops at startups and consulting-style analytics firms, based on candidate reports rather than a measured share. MIS and reporting roles still test Excel and Power Query directly. Lending, insurance and health employers ask about personal-data handling, because the Digital Personal Data Protection Rules were notified in November 2025 with a phased compliance window ([PIB](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014)).

## 2. How to use this bank

Answer aloud with a timer — and for the SQL questions, write the query by hand before running anything, because the live round has no editor hints. Run any question as a mock by adding `QUESTION: <text>` to the matching brief in the [mock kit](../how_to_run_a_mock_with_any_llm.md). Tags show the lowest level at which a question is common. Where the curriculum prepares each cluster:

| Cluster | Courses |
|---|---|
| SQL depth, spreadsheets, Power Query | [DAN301](../../../03_majors/data_analysis/year_3/DAN301_spreadsheets_to_sql_analytical_querying_in_depth/README.md) |
| Statistics and experimentation | [DAN302](../../../03_majors/data_analysis/year_3/DAN302_business_statistics_and_experimentation/README.md) |
| Visualisation and written argument | [DAN303](../../../03_majors/data_analysis/year_3/DAN303_data_visualization_and_storytelling/README.md) |
| dbt modelling and semantic layers | [DAN304](../../../03_majors/data_analysis/year_3/DAN304_analytics_engineering_dbt_modeling_and_semantic/README.md) |
| Metrics, funnels, cohorts, unit economics | [DAN305](../../../03_majors/data_analysis/year_3/DAN305_product_and_business_analytics_metrics_funnels/README.md) |
| Evaluating text-to-SQL and copilots | [DAN401](../../../03_majors/data_analysis/year_4/DAN401_ai_augmented_analytics_text_to_sql_copilots/README.md) |
| Forecasting for decisions | [DAN402](../../../03_majors/data_analysis/year_4/DAN402_forecasting_for_business_decisions/README.md) |
| Domain analytics: finance, marketing, operations | [DAN403](../../../03_majors/data_analysis/year_4/DAN403_domain_analytics_finance_marketing_operations/README.md) |
| Governance, quality and privacy for analysts | [DAN404](../../../03_majors/data_analysis/year_4/DAN404_data_governance_quality_and_privacy_for_analysts/README.md) |

## 3. Questions

### SQL

**Q1 · NG · Monthly retention cohorts.** From `users(user_id, signup_date)` and `orders(order_id, user_id, order_ts)`, produce a cohort table: signup month × months since signup × share of the cohort that ordered.

<details><summary>Answer guide</summary>

- **Testing:** the most-asked analyst SQL question.
- **Strong answer:** build the cohort size per signup month first, then per user the distinct months in which they ordered, compute the month offset with a date-difference function, aggregate distinct users per (cohort, offset), and divide by the cohort size. Say the definition aloud: "ordered at least once in that calendar month", and note the alternatives (rolling 30-day windows, or activity in *every* month). Handle users with no orders (they must stay in the denominator, so left-join), partial months at the edge of the data, and the timezone used to bucket.
- **Common mistakes:** inner join, which silently drops the users who never returned and inflates retention; counting orders instead of distinct users; mixing calendar months and 30-day windows in one table.
- **Follow-ups:** define retention as "ordered in month N and N+1"; how does the query change? How would you make this a reusable model?
</details>

**Q2 · NG · Top-N with ties.** For each city, return the three products with the highest revenue, keeping all ties at third place.

<details><summary>Answer guide</summary>

- **Testing:** knowing the three ranking functions apart.
- **Strong answer:** aggregate revenue per (city, product) first, then `DENSE_RANK() OVER (PARTITION BY city ORDER BY revenue DESC) <= 3` to keep ties; `ROW_NUMBER` would cut arbitrarily and non-deterministically, and `RANK` would keep ties but skip subsequent ranks, which changes how many rows you get. Aggregate before ranking, not after. Mention that without a deterministic tiebreaker `ROW_NUMBER` gives a different answer on re-run, which matters for a report someone compares week to week.
- **Common mistakes:** ranking raw rows; `LIMIT 3` inside a correlated subquery per city; using `ROW_NUMBER` and claiming ties are kept.
- **Follow-ups:** cities with fewer than three products; products with zero revenue.
</details>

**Q3 · Mid · Funnel with ordering.** Measure a four-step checkout funnel where users may repeat and abandon steps, and report step-to-step conversion.

<details><summary>Answer guide</summary>

- **Testing:** definition precision under messy reality.
- **Strong answer:** decide the unit (user, session or checkout attempt) and the window (within one session, or within 24 hours of step 1) and say so, because the numbers differ substantially. Then take each user's first occurrence of each step, require the steps to be ordered in time (step 3's timestamp after step 2's), and compute conversion as a share of those who reached the previous step, not of all users. Use `MIN(ts) FILTER (WHERE step = ...)` per unit, or window functions over the event stream. Flag the out-of-order and repeated events as a data-quality finding rather than silently discarding them.
- **Common mistakes:** counting events rather than units; allowing step 4 to count for a user whose step 4 preceded step 2; no window, so a user who converted a month later is counted.
- **Follow-ups:** a redesign splits step 2 into two screens; how do you keep the funnel comparable?
</details>

**Q4 · Mid · Spreadsheet to warehouse.** The finance team's monthly report lives in Excel with 40 tabs. How do you move it, and what do you keep in Excel?

<details><summary>Answer guide</summary>

- **Testing:** practical analytics engineering judgement.
- **Strong answer:** separate the layers: source data and transformation belong in the warehouse as tested, documented models (one definition per metric); presentation and scenario entry can stay in the spreadsheet, connected to the warehouse rather than pasted. Migrate incrementally — reproduce the report's numbers from the warehouse in parallel for two or three closes and reconcile to the cent before switching, because finance will not accept a difference nobody can explain. Keep the manual inputs that genuinely are judgement (allocations, forecasts, adjustments) in a versioned, reviewed input table, not in cells. Document owner, cadence and definitions.
- **Common mistakes:** rebuilding it in BI and declaring victory without reconciliation; moving the judgement inputs into code where finance cannot change them.
- **Follow-ups:** the old report had a hard-coded fix for a 2023 data error; what do you do with it?
</details>

### Statistics and experiments

**Q5 · NG · Confidence interval.** Conversion is 4.2% on 12,000 users. Give the interval and explain it to a manager.

<details><summary>Answer guide</summary>

- **Testing:** basic inference, asked constantly.
- **Strong answer:** the standard error is `√(p(1−p)/n)` ≈ 0.18 percentage points, so a 95% interval is roughly 3.8%–4.6%. Explain it as "if we repeated this measurement many times, intervals built this way would contain the true rate 95% of the time", and resist the phrasing "95% chance the truth is in here". Say what it means for the decision: a difference of 0.1 points is inside the noise. Note the assumptions — independent users, a stable rate over the period — and that clustered data (multiple sessions per user) needs a wider interval.
- **Common mistakes:** quoting the point estimate alone; applying the normal approximation to tiny counts.
- **Follow-ups:** the rate is 0.2% on 500 users; what changes?
</details>

**Q6 · Mid · Peeking.** Your experiment dashboard updates hourly and the team stops tests when they turn green. What is wrong and what do you propose?

<details><summary>Answer guide</summary>

- **Testing:** a very common real failure.
- **Strong answer:** fixed-horizon tests assume one look; checking repeatedly and stopping on significance inflates the false-positive rate well above 5%, and early "wins" are usually noise that regresses. Options: fix the horizon and hide the p-value until then; use a method designed for continuous monitoring, such as always-valid sequential inference ([Johari et al., KDD 2017](https://doi.org/10.1145/3097983.3097992)); or Bayesian decision rules with a pre-agreed loss threshold. Keep a pre-declared primary metric and guardrails, and define the stopping rule in writing before launch. Practical compromise: show the sample-size progress bar and guardrails live, and the primary result only at the planned checkpoints.
- **Common mistakes:** "we only peeked a few times"; switching to a Bayesian label with the same ad-hoc stopping.
- **Follow-ups:** a guardrail genuinely needs live monitoring; how do you allow that without peeking on the primary metric?
</details>

**Q7 · Mid · Sample ratio mismatch.** A 50/50 test reports 51.3% / 48.7% of 400,000 users. What do you do?

<details><summary>Answer guide</summary>

- **Testing:** experiment trustworthiness (rubric 9).
- **Strong answer:** stop and investigate before analysing; at this sample size the imbalance is far outside chance, and its usual causes bias the result — assignment or redirect logic dropping users, differing error or load rates per arm, asymmetric bot filtering, logging loss, or a filter applied after assignment. Run a chi-squared test on the counts, trace assignment versus exposure, compare arms on pre-experiment metrics, and split by platform and geography to localise it ([Fabijan et al., KDD 2019](https://doi.org/10.1145/3292500.3330722)). Only analyse once the cause is explained and fixed.
- **Common mistakes:** reweighting to "correct" the imbalance; dismissing it as small.
- **Follow-ups:** the mismatch is only on Android; what does that suggest?
</details>

**Q8 · Mid · Simpson's paradox.** Overall checkout conversion fell last month, but it rose on every device type. Explain and report.

<details><summary>Answer guide</summary>

- **Testing:** aggregation reasoning.
- **Strong answer:** the traffic mix shifted towards a lower-converting device or channel, so the weighted average fell while every component rose. Decompose the change into a within-segment effect and a mix effect and present both; this is the same arithmetic as a rate–mix variance decomposition. Then say which number answers which question: within-segment effects judge the product, the aggregate including mix forecasts revenue. Always show the segment table next to the headline, and name the cause of the mix shift if you can (a campaign, a new market, seasonality).
- **Common mistakes:** choosing the direction that suits the narrative; "the data is contradictory".
- **Follow-ups:** marketing caused the mix shift and is claiming credit for the segment improvements; how do you referee that?
</details>

### Metrics and product sense

**Q9 · Mid · North-star metric.** Pick one for a food-delivery app and defend it.

<details><summary>Answer guide</summary>

- **Testing:** metric design (rubric 9, senior descriptors).
- **Strong answer:** name the value exchange first (a customer gets a reliable meal; the platform earns a margin), then propose something like weekly orders per active customer, with a precise definition (numerator, denominator, window, who counts as active) and a metric tree beneath it: frequency, basket size, retention, restaurant availability, delivery reliability. Add guardrails that stop the metric being gamed — late-delivery rate, cancellation rate, support contacts, restaurant churn, rider earnings. Explain why alternatives are worse: total orders rewards buying growth, GMV hides discounting, app opens are activity not value. State how you would review the choice in six months.
- **Common mistakes:** a vanity metric; no definition, so nobody can compute it; no guardrails.
- **Follow-ups:** a discount campaign moves the north star up and margin down; what does the metric system do about it?
</details>

**Q10 · Mid · The 8% drop.** Orders fell 8% yesterday. Walk me through the first 30 minutes.

<details><summary>Answer guide</summary>

- **Testing:** structured diagnosis, the archetypal analyst case.
- **Strong answer:** validate the number before explaining it — pipeline freshness, a partial day, a timezone or currency change, a deduplication or filter change, a late source. Then decompose along the metric's definition (users × conversion × orders per converting user) and slice systematically: platform, app version, city, new versus returning, channel, payment method. Distinguish a step change (a release, an outage, a provider failure) from a slope (demand, seasonality, competition), and check the calendar: a festival, a holiday, rain, a cricket match, an exam week. State one hypothesis plus the check that would falsify it, and report early with what you know, what you do not, and when the next update comes.
- **Common mistakes:** 20 minutes of random slicing; announcing a cause before validating the number.
- **Follow-ups:** it is one payment provider; what do you ask them, and what do you tell the business meanwhile?
</details>

**Q11 · Mid · Unit economics.** Should we keep a channel with CAC of ₹900 and first-year revenue per customer of ₹1,200?

<details><summary>Answer guide</summary>

- **Testing:** business reasoning with explicit assumptions.
- **Strong answer:** revenue is not margin: subtract variable cost (delivery, payment fees, support, discounts) to get contribution per customer, then compare with CAC to get a payback period and a contribution-to-CAC ratio over a stated horizon. Model retention properly — a cohort curve, not a single average lifetime — and discount future contribution. Then ask the marginal question: CAC rises as you scale a channel, so the decision is about the next rupee, not the average. Check attribution: a channel credited by last click may be harvesting demand created elsewhere, which an incrementality test would reveal. State every assumption with a range and give a low, base and high case.
- **Common mistakes:** LTV computed as ARPU × an invented lifetime; revenue treated as margin; average instead of marginal CAC.
- **Follow-ups:** how would you run the incrementality test, and what would it cost?
</details>

**Q12 · NG · Guesstimate.** How many UPI QR codes are in use at kirana stores in Pune?

<details><summary>Answer guide</summary>

- **Testing:** decomposition and numeracy under pressure.
- **Strong answer:** restate the question and the unit (distinct active QR codes at small grocery retailers in the city, now). Decompose: Pune's population (give your figure and say it is an estimate) → households → kirana stores per thousand people or per household → share accepting UPI → QR codes per store, since many display two or three from different providers. Carry a low, base and high case through, state each assumption as a range, and sanity-check the result against anything you know (national UPI merchant counts, or the ratio of stores to population in a city you do know). Finish with what data would narrow the range most — which assumption your answer is most sensitive to.
- **Common mistakes:** a single point estimate with no ranges; arithmetic errors from not rounding; no sanity check.
- **Follow-ups:** which assumption would you pay to measure first? How would you validate the estimate for ₹50,000?
</details>

### Visualisation and communication

**Q13 · NG · Chart choice.** You must show how four product lines' share of revenue changed over eight quarters. What do you draw, and what do you avoid?

<details><summary>Answer guide</summary>

- **Testing:** visual judgement (rubric 5).
- **Strong answer:** a small-multiple line chart of share per product, or a slope chart of first versus last quarter if the message is the change; both let the reader compare positions along a common scale, which perception studies show is the most accurate visual encoding ([Cleveland and McGill, JASA 1984](https://doi.org/10.1080/01621459.1984.10478080)). Avoid stacked areas for share comparison (only the bottom band has a common baseline), pie charts per quarter, and dual axes. State the message in the title ("Product B's share doubled, mostly at A's expense"), label directly instead of using a legend, start the axis at zero when encoding with length, and show absolute revenue somewhere, because share can rise while revenue falls.
- **Common mistakes:** a 100% stacked area; a chart with no stated message; colour as the only distinction.
- **Follow-ups:** the executive wants one slide; what do you cut?
</details>

**Q14 · Mid · Dashboard critique.** You are shown a dashboard with 24 tiles and asked what is wrong with it.

<details><summary>Answer guide</summary>

- **Testing:** a round that appears often and rewards structure.
- **Strong answer:** critique in a fixed order. Purpose: who uses it, for what decision, how often — if nobody can say, nothing else matters. Definitions: is each metric defined, with a time window and owner, and does it agree with the canonical model? Layout: is the most important number first, is there a hierarchy, are there 24 tiles because nobody would choose? Encoding: appropriate chart types, consistent colours and scales, no truncated axes, no decoration. Context: comparisons (prior period, target, segment) rather than bare numbers, and uncertainty where relevant. Operations: freshness indicator, load time, access control, and a deprecation plan for tiles nobody views. Finish with the three changes you would make first.
- **Common mistakes:** a list of cosmetic complaints; no question about who uses it.
- **Follow-ups:** usage logs show two of 24 tiles are ever viewed; what do you do?
</details>

**Q15 · Mid · The memo.** Write the structure of a one-page recommendation for a pricing change.

<details><summary>Answer guide</summary>

- **Testing:** written argument, the main deliverable of the job.
- **Strong answer:** recommendation and confidence in the first two lines; the decision it supports and the deadline; the evidence in three points with numbers in business units and intervals; the main alternative and why it loses; the biggest risk and the monitoring or rollback that covers it; what you would need to be wrong; next steps with owners. Method and queries go in an appendix. Keep the uncertainty visible without hedging the recommendation away, and write for the person who will read only the first paragraph.
- **Common mistakes:** methodology first; a conclusion with no recommendation; precision implying certainty ("+2.34%").
- **Follow-ups:** the recommendation is "do nothing"; how do you make that a useful memo?
</details>

### Analytics engineering and governance

**Q16 · Mid · One definition.** Marketing and finance report different revenue. How do you fix it permanently?

<details><summary>Answer guide</summary>

- **Testing:** the organisational core of the role.
- **Strong answer:** reconcile mechanically first: same window, timezone, currency conversion date, inclusion of taxes, shipping, refunds, cancellations, internal orders and gift cards — the difference is almost always one or two rules. Then make one definition canonical in a modelled table or a semantic layer with tests, documentation and an owner; keep finance's audited variant as a separate, named metric rather than pretending one definition serves both. Deprecate the duplicates with a migration date, and point BI tools and any AI query interface at the same definition, so a copilot cannot invent a third number. Add a reconciliation test that fails when the canonical metric drifts from the source-of-truth total.
- **Common mistakes:** declaring one team right; building a third table.
- **Follow-ups:** a dashboard in use by 200 people depends on the wrong definition; what is your rollout plan?
</details>

**Q17 · Mid · Semantic layer.** Why does one help when a natural-language query tool is involved?

<details><summary>Answer guide</summary>

- **Testing:** the mechanism behind "AI-ready data" (rubric 8.1).
- **Strong answer:** a semantic layer fixes the join paths, grain, filters and metric formulas, so the generation problem shrinks from "write arbitrary SQL over 300 tables" to "pick metrics, dimensions and filters", which is far more reliable and auditable. Evidence that context dominates accuracy: GPT-4 answered 16% of enterprise questions correctly over raw SQL schemas and 54% over a knowledge-graph representation of the same data ([Sequeda et al., 2023](https://arxiv.org/abs/2311.07509)), and Uber moved QueryGPT to curated domain workspaces because plain retrieval lost accuracy as tables were added, while reporting query-writing time falling from about 10 minutes to about 3 and hallucinated tables not fully solved ([Uber, 2024](https://www.uber.com/blog/query-gpt/)). Add verified-query libraries, column descriptions and access control, and the tool stops guessing.
- **Common mistakes:** "we will fine-tune a model on our schema"; exposing raw tables and blaming the model.
- **Follow-ups:** two metrics share a name in two domains; how does the layer handle that?
</details>

**Q18 · Mid · Evaluate the copilot.** Leadership wants to buy a text-to-SQL tool. How do you evaluate it in two weeks?

<details><summary>Answer guide</summary>

- **Testing:** evaluation design, the distinctive modern analyst skill.
- **Strong answer:** build a gold set of 50–100 real questions sampled from actual requests (by domain, difficulty and language), each with a verified answer produced by an analyst. Score execution accuracy against the gold answer, not query-text similarity, and report by slice; separately count the dangerous failure mode — a confident wrong answer with no warning — and the refusal rate, since an honest "I can't" is far better than a plausible wrong number. Test ambiguous questions to see whether it asks for clarification; systems are weak at this (on BIRD-Interact, GPT-5 solved 8.67%–17.00% of tasks). Measure latency, cost per question and whether it respects row-level permissions. Re-run the suite on every version change, and keep the gold set as a regression test. Report the decision as "safe for these question types, with a human check for these".
- **Common mistakes:** a demo with ten questions chosen by the vendor; accuracy with no slice or refusal analysis.
- **Follow-ups:** it scores 85% overall and 40% on finance questions; what do you recommend?
</details>

**Q19 · Mid · Data quality.** Your weekly report was wrong for three weeks and nobody noticed. What do you add?

<details><summary>Answer guide</summary>

- **Testing:** quality ownership from the analyst side.
- **Strong answer:** tests that run before publishing, not a dashboard someone might read: freshness against expected arrival, row volume within a weekday-aware band, uniqueness and not-null on keys, referential integrity to dimensions, accepted values for enumerations, and a reconciliation against an independent total. Make failures block publication and notify an owner. Add a visible freshness and last-checked stamp on the report, a changelog for metric definitions, and a monthly review of unused reports. Then the cultural half: the report should state who to contact and what the known limitations are, so consumers can challenge it.
- **Common mistakes:** more charts instead of assertions; checks with no owner or threshold.
- **Follow-ups:** which single check would have caught this one, and why did it not exist?
</details>

**Q20 · Mid · Privacy in analysis.** You are asked to join support tickets with customer records to study complaint drivers.

<details><summary>Answer guide</summary>

- **Testing:** governance judgement (rubric 10 at analyst level).
- **Strong answer:** ask what decision needs the join and what the minimum data is: often an aggregate by segment answers it with no personal identifiers. Work on a pseudonymised, column-limited extract with a documented purpose and retention period, in an approved environment, and never copy personal data into a personal spreadsheet or an unapproved AI tool. Apply minimum-cell-size suppression before sharing segment results so individuals cannot be re-identified; note that ticket free text often contains identifiers and needs redaction. India's DPDP framework and the EU's GDPR both make purpose limitation and minimisation design constraints, not paperwork. If the analysis genuinely needs identifiers, get it approved and recorded.
- **Common mistakes:** pulling the full table "to explore"; pasting ticket text into a public chatbot.
- **Follow-ups:** a stakeholder asks for the individual-level list; how do you respond?
</details>

### Forecasting and domain analysis

**Q21 · Mid · Forecast for a decision.** Operations needs next month's daily order volume to staff riders. How do you build and present it?

<details><summary>Answer guide</summary>

- **Testing:** forecasting with the decision in view.
- **Strong answer:** start with seasonal-naive and exponential-smoothing baselines and backtest with rolling origins at the real horizon; a scale-free error such as MASE makes comparison honest, and MAPE misbehaves near zero. Model the drivers the business controls or knows (promotions, holidays, festivals, weather, new-city launches) as regressors. Crucially, staffing needs a quantile, not a mean: understaffing costs more than overstaffing, so forecast the level that meets the service target and present the interval. Show the backtest, not just the forecast, and say when the forecast stops being reliable. Free standard text: [*Forecasting: Principles and Practice*](https://otexts.com/fpp3/).
- **Common mistakes:** a point forecast with no uncertainty; evaluating on the training period; a complex model that loses to seasonal-naive.
- **Follow-ups:** a festival falls on a different week this year; how does your model handle it?
</details>

**Q22 · Mid · Variance analysis.** Revenue missed the budget by ₹1.4 crore. Explain the miss.

<details><summary>Answer guide</summary>

- **Testing:** a finance-analytics staple (and a strong differentiator in India's FP&A roles).
- **Strong answer:** decompose the variance into price, volume and mix, then by segment and by product, until each component has a cause and an owner; show the waterfall from budget to actual so the pieces sum to the gap. Separate one-off from recurring effects, and timing from true loss (an order shifted to next month is not lost revenue). State which assumptions in the budget were wrong — that is the actionable part — and what you would change in the next forecast. Keep the arithmetic reconcilable to the reported total.
- **Common mistakes:** a list of possible reasons that does not add up to the gap; mixing timing and loss.
- **Follow-ups:** one segment explains 90% of the miss; what do you recommend?
</details>

**Q23 · Mid · Attribution.** Marketing reports that paid search delivers 40% of signups. Should you believe it?

<details><summary>Answer guide</summary>

- **Testing:** correlation versus incrementality.
- **Strong answer:** last-click attribution credits the final touch, which for branded search often captures demand created elsewhere or users who would have arrived anyway; multi-touch models redistribute credit using assumptions that are not testable from the same data. The only reliable answer is an experiment: geo holdouts, a paused-campaign test, or a ghost-bidding design, measuring incremental signups per rupee. Present attribution as a reporting convention and incrementality as the truth for budget decisions, and state the cost of running the test against the budget at risk.
- **Common mistakes:** switching attribution models and calling it a fix; treating modelled attribution as causal.
- **Follow-ups:** the team cannot pause campaigns; what is the next-best design?
</details>

### Reviewing AI-generated analysis

**Q24 · NG · Review this AI-generated SQL.** The assistant answered "average order value by city last month" with:

```sql
SELECT c.city, AVG(oi.price * oi.qty) AS aov
FROM orders o
JOIN customers c ON c.id = o.customer_id
JOIN order_items oi ON oi.order_id = o.id
WHERE o.created_at >= DATE_TRUNC('month', CURRENT_DATE) - INTERVAL '1 month'
GROUP BY 1;
```

<details><summary>Answer guide</summary>

- **Testing:** catching a plausible wrong answer (rubric 8.3, 8.4).
- **Strong answer:** the grain is wrong: joining `order_items` makes each row a line item, so `AVG` returns the average *line* value, not the average order value — you must sum per order first and then average. The date filter has no upper bound, so it includes the current month as well as last month. Other defects: `c.city` is the customer's current city, not the city at order time; cancelled and refunded orders are not excluded; currency and timezone are unstated; nothing deduplicates orders; and `AVG` ignores NULL prices silently, changing the denominator. Rewrite with an order-level subtotal CTE, a closed date range, a status filter, and a stated timezone — then reconcile the total against a known revenue figure.
- **Common mistakes:** approving because the query runs and the numbers look plausible.
- **Follow-ups:** how would you catch this class of error automatically rather than by reading?
</details>

**Q25 · Mid · Review this AI-generated chart and claim.** A copilot produced a line chart with a y-axis starting at 94% and the caption "conversion surged this week".

<details><summary>Answer guide</summary>

- **Testing:** critical reading of generated output.
- **Strong answer:** the truncated axis exaggerates a change that may be a fraction of a percentage point, and "surged" asserts a trend from one week; ask for the absolute change, the interval, and the prior weeks' variation to see whether it exceeds normal fluctuation. Check the denominator and definition behind "conversion", whether the last point is a partial period (almost always the cause of a dramatic final segment), whether the series was filtered, and whether a mix shift explains it. Rewrite the caption to state the size of the change and the uncertainty, or to say nothing changed. Note that generated narratives tend to assert causes the data cannot support.
- **Common mistakes:** fixing the axis and keeping the claim.
- **Follow-ups:** the last point is a partial week; what is the right way to show it?
</details>

**Q26 · Mid · Verification checklist.** The take-home allowed AI tools. What did you check, line by line?

<details><summary>Answer guide</summary>

- **Testing:** the AI-collaboration dimension (rubric 8) made concrete.
- **Strong answer:** a repeatable list: the grain of every table and the cardinality of every join (row counts before and after); the metric definition against the canonical one; NULL handling and filter boundaries, including whether the date range is closed; duplicates checked with `COUNT(*)` versus `COUNT(DISTINCT key)`; one key figure derived a second way independently; reconciliation against a known total; the claim checked against what the method can support; and the chart checked for axis, denominator and partial periods. Then: nothing confidential pasted into an unapproved tool, the tool and version noted, and the suggestions you rejected recorded. Interviewers ask for a specific rejected suggestion, so have one ready.
- **Common mistakes:** "I reviewed it carefully" with no method; no reconciliation.
- **Follow-ups:** show me one line it wrote that you kept, and explain exactly why it is correct.
</details>

### Behavioural

**Q27 · NG · A time your analysis changed a decision.**

<details><summary>Answer guide</summary>

- **Testing:** impact and ownership (rubric 11).
- **Strong answer:** the decision at stake and who owned it; the question you actually answered; the evidence with numbers and its limits; how you communicated it (and to whom first); the decision that followed and the measured outcome afterwards. The strongest versions include the check you ran against your own conclusion and the follow-up measurement, because an analyst who never checks whether the decision worked cannot learn.
- **Common mistakes:** a story about building a dashboard with no decision attached; no outcome.
- **Follow-ups:** what would you do differently? How did you know the decision worked?
</details>

**Q28 · Mid · A time you were wrong.**

<details><summary>Answer guide</summary>

- **Testing:** honesty and correction habits.
- **Strong answer:** the error (a definition, a join, a misread test, an over-claimed cause); how it was found and by whom; what it cost; how you corrected it, including telling everyone who had used the number and whether any decision had to be revisited; and the specific control you added so it cannot recur — a test, a reconciliation, a review step, a canonical definition. Say it plainly without minimising; interviewers read deflection as a risk.
- **Common mistakes:** an error that was really someone else's; a vague "I double-check now".
- **Follow-ups:** who else had to know, and how quickly did you tell them?
</details>

## Sources

Checked October 2026.

- Cleveland and McGill, *Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods*, JASA 79(387), 1984: https://doi.org/10.1080/01621459.1984.10478080
- Tufte, *The Visual Display of Quantitative Information*, 2nd ed. (Graphics Press, 2001); Few, *Show Me the Numbers*, 2nd ed. (Analytics Press, 2012)
- Kohavi, Tang and Xu, *Trustworthy Online Controlled Experiments* (Cambridge University Press, 2020)
- Johari et al., *Peeking at A/B Tests* (KDD 2017): https://doi.org/10.1145/3097983.3097992 ; Fabijan et al., *Diagnosing Sample Ratio Mismatch in Online Controlled Experiments* (KDD 2019): https://doi.org/10.1145/3292500.3330722
- Deng et al., *Improving the sensitivity of online controlled experiments by utilizing pre-experiment data* (WSDM 2013): https://doi.org/10.1145/2433396.2433413
- Wickham, *Tidy Data*, Journal of Statistical Software 59(10), 2014: https://doi.org/10.18637/jss.v059.i10
- Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed. (free online): https://otexts.com/fpp3/
- Kimball and Ross, *The Data Warehouse Toolkit*, 3rd ed. (Wiley, 2013)
- BIRD and BIRD-Interact text-to-SQL leaderboards: https://bird-bench.github.io/ ; Spider 2.0: https://spider2-sql.github.io/ ; *DABstep* (arXiv 2506.23719): https://arxiv.org/abs/2506.23719 ; *CharXiv* (arXiv 2406.18521): https://arxiv.org/abs/2406.18521
- Sequeda, Allemang and Jacob, *A Benchmark to Understand the Role of Knowledge Graphs on LLM's Accuracy for Question Answering on Enterprise SQL Databases* (arXiv 2311.07509): https://arxiv.org/abs/2311.07509
- Uber Engineering, *QueryGPT – Natural Language to SQL Using Generative AI* (19 Sep 2024): https://www.uber.com/blog/query-gpt/
- Microsoft Learn, *Copilot for Power BI overview*: https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-introduction
- dbt data tests: https://docs.getdbt.com/docs/build/data-tests
- Press Information Bureau, *Government notifies DPDP Rules* (Nov 2025): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014
- Loop structure and AI policies: [DAN role page](../../01_market_map/roles/DAN_data_analysis.md), [Data Analysis major, section 8](../../../03_majors/data_analysis/README.md), and [section README §6](../README.md#6-company-policies-allowed-required-or-banned)

_Last reviewed: 2026-10_
