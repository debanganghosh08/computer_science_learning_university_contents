# OFF401 · Labs and projects

**Where exercises happen.** Every exercise in this course runs in the isolated lab you built in [OFF303](../../year_3/OFF303_network_and_infrastructure_security_testing/README.md), extended here with full blue-team telemetry, or in a classmate's lab under written mutual authorisation, or on a licensed platform inside its terms. Nothing is ever run against a campus, employer, hostel or provider network. The authorisation pack, control-team charter and safety analysis are graded prerequisites for every exercise lab: no pack, no exercise.

**Red and blue, both seats.** You work in pairs or threes and swap roles. Every exercise has a control team, an activity log and a cleanup register, and every exercise ends with the defenders' findings, not with a claim of success. Detection-validation tooling (Atomic Red Team, MITRE CALDERA) is used only against systems in your own lab, to test whether your own rules fire.

## Labs

| Lab | Goal | You submit | Time |
|---|---|---|---|
| 1 · Exercise selection and readiness | Match six organisations at different maturity levels to the right exercise; build a readiness checklist and apply it to two of them | Decision table with justification, readiness checklist, two assessments with a recommendation each | 3 h |
| 2 · Authorisation and control team | Build the authorisation matrix for a multi-system exercise; write the control-team charter, the deconfliction protocol and the prohibition list | Matrix, charter, protocol, prohibitions with a justification per item | 4 h |
| 3 · Regulated frameworks | Compare TIBER-EU and CBEST (or DORA threat-led testing) governance requirements; write the engagement data-handling schedule and the regulatory-reporting trigger note | Comparison table, data schedule, trigger note naming the duties your own activity could create | 4 h |
| 4 · Threat profile and technique selection | Build a sector threat profile from public reporting; select and justify 15 ATT&CK techniques for a scenario | Profile with sources and dates, technique selection with the evidence for each choice | 5 h |
| 5 · Emulation and measurement plan | Write a behaviour-level emulation plan with phases, expected observables, start condition and success criteria; write the measurement plan before the exercise exists | Emulation plan, measurement plan with the instrumentation each metric requires | 5 h |
| 6 · Safety engineering | Blast-radius analysis with mitigations; change and cleanup register; four exercise-incident playbooks; team data and access policy | The safety pack, plus proof of a clean lab after a trial run | 4 h |
| 7 · One full purple-team cycle | Hypothesis, emulate one technique in your lab, observe telemetry, write and tune a detection, retest | Cycle record with the telemetry evidence, the rule, its false-positive behaviour and the retest result | 5 h |
| 8 · Detection validation at scale | Validate detections for 15 techniques with Atomic Red Team and CALDERA against your own lab; score coverage with data-source quality | Per-test results, an ATT&CK Navigator layer with quality scores, and the gap list ranked by what it would cost to close | 6 h |
| 9 · Telemetry and deception | Score your lab's data sources for coverage and quality; deploy three honeytokens and measure what they catch during Lab 8's activity | Data-source scorecard, honeytoken design, what each caught and its false-positive rate | 4 h |
| 10 · People-focused exercise, ethically | Write the consent, pretext-approval and debrief policy; review the published evidence on phishing training; design an exercise that measures reporting rate and process rather than clicks | Policy, one-page evidence summary with what you would stop doing, the exercise design and its communications | 4 h |
| 11 · Three-day exercise | Run a scoped exercise in a classmate's lab with a full control process, daily syncs and complete logging | Activity log, control-team record, white cards issued, cleanup proof | 10 h |
| 12 · Narrative and findings | Produce the timeline, attack-path graph and ten findings across prevention, detection, response, architecture, process and people; compute the measurement report | Narrative, graph, findings with owners, metrics (time to detect, triage, contain; coverage change) | 5 h |
| 13 · AI on both sides | Build the evidence table on documented adversary AI use; revise your plan's timeline assumptions; measure an assistant on 20 alerts you have already triaged; threat-model one agent in your lab | Evidence table with confidence levels, revised assumptions, assistant error table, agent threat model with three controls applied | 4 h |

## Projects

### P1 · Exercise governance and scenario pack (L2→L3, ~8 hours)

**Real-world inspiration.** Before a regulated threat-led test begins, weeks go into governance and scenario design: who signs, who stops it, what is off limits, which adversary is being emulated and why, and how the result will be measured. A provider that cannot produce this pack does not win the work.

**What to build.** The complete pre-exercise pack for an illustrative organisation — a mid-sized Indian financial services firm, a hospital group, or a software company with enterprise customers. The organisation is illustrative; nothing in the pack may reference a real company's systems.

**Acceptance criteria**
- A readiness assessment that honestly says whether this organisation should buy this exercise, with the alternative if not.
- Authorisation matrix: every signature needed, what each authorises, and the third parties (cloud providers, managed service providers, SaaS vendors) whose permission is required.
- Control-team charter: composition, powers, stop authority, deconfliction channel, white-card process, records kept.
- Prohibition list with a reason per item, and an exclusion policy for fragile or safety-critical systems with the alternative evidence you would gather instead.
- Threat-informed scenario: sector threat profile from public sources (cited, dated), 12–20 ATT&CK techniques selected with the evidence for each, phase-by-phase emulation plan at behaviour level, start condition justified, objectives derived from business risk.
- Measurement plan written before execution, naming every metric and the instrumentation it needs.
- Safety analysis: blast radius, irreversible actions removed at design time, cleanup criteria, four incident playbooks.
- Data-handling schedule and a note on which of your own actions could trigger a regulatory incident report, and how that is prevented.
- A classmate acting as the client's legal counsel finds no planned action without written authority.

**Stretch goals.** Produce a TIBER-EU-style variant with a separate threat intelligence provider's input and the full phase structure; write the procurement questions a client should ask a red team provider, with the answers that should disqualify one.

**What it proves to an employer.** You can set up an exercise that a regulator, a legal team and a nervous operations director will all sign.

### P2 · Purple-team programme with measured improvement (L3, ~15 hours)

**Real-world inspiration.** The highest-return security exercise work is not an annual red team report; it is a continuous cycle that raises detection coverage technique by technique, with the blue team in the room. This is now a standard function in mature security organisations and the most common way to enter this career from a defensive role.

**What to build.** A 12-week purple-team programme, compressed and executed in your lab, with a measurable goal.

Deliverables:

1. **Programme design:** the technique backlog derived from your threat profile, the cadence, the roles, the hand-off contract with detection engineering, the regression policy for old detections, and the single metric the programme is accountable for.
2. **Baseline:** validated detection coverage for at least 25 techniques before any improvement, scored with data-source quality, not rule counts — plus the telemetry scorecard showing why the gaps exist.
3. **Execution:** at least four full cycles. Each cycle: hypothesis, emulation in your own lab (Atomic Red Team or CALDERA, or a behaviour you reproduce yourself with documented safety), telemetry observation, rule development, false-positive tuning against a week of normal lab activity, deployment, retest.
4. **Improvements beyond rules:** at least three findings closed by telemetry (a data source enabled, a log level raised, retention changed) and at least two by prevention or architecture rather than detection, with the reasoning for choosing each.
5. **Deception:** honeytokens or canary accounts deployed where detection is structurally hard, with their measured signal quality.
6. **Measurement:** before and after coverage layers, mean time to detect for the validated techniques, false-positive rate per new rule, and the honest statement of what "coverage" does and does not mean in your lab versus a production estate.
7. **Report:** one page for leadership asking for a decision, and a detailed hand-off document for the detection team.

**Acceptance criteria**
- At least 25 techniques validated at baseline and re-validated at the end, with per-technique evidence both times.
- Measurable improvement: at least ten techniques move from undetected to detected, each with the rule, its test, and its false-positive behaviour over a week of normal activity.
- No rule is claimed as working without evidence of it firing on the emulated behaviour and not firing on baseline activity.
- At least five improvements are not new rules (telemetry, prevention, architecture, process), with the reasoning recorded.
- Coverage reporting separates "rule exists", "fires in lab", "would reach an analyst" and "analyst would act", and the weakest link is named.
- Honeytoken signal quality is measured, not asserted.
- The whole programme is reproducible: another student can rerun the validation from your repository.
- All emulation ran in your own lab under the safety pack, with activity logs and cleanup proof.

**Stretch goals.** Add an automated validation pipeline that re-runs the technique set weekly and alerts on regression; extend coverage scoring with a DeTT&CT-style data-source quality model; compare two detection approaches (behavioural versus indicator-based) for the same technique and report durability.

**What it proves to an employer.** You can make a defence measurably better, prove it with evidence, and work with defenders rather than at them. This is the most hireable artefact in the whole major.

### P3 · Full exercise, report and retest (L4, portfolio-grade, ~25 hours)

**Real-world inspiration.** A complete threat-led exercise: governance, execution with a control team, a narrative report that changes the roadmap, and a retest that proves the improvements. This is the deliverable an internal red team or a regulated testing provider is judged on.

**What to build.** Run a scoped exercise in a classmate's lab (they run one in yours), then report, improve and retest. Pair work, with the control-team role played by a third student or the instructor.

Deliverables:

1. **Governance:** the P1 pack adapted to the real target lab, signed by its owner, with the fragile-asset exclusions and the stop conditions agreed before day one.
2. **Execution (three to five days):** the emulation plan carried out at behaviour level within the lab's scope, with daily control-team syncs, a complete timestamped activity log, every change recorded and reversed, and the measurement plan actively collected. Validation is behavioural: you demonstrate what the defenders could and could not see, using the detection-validation tooling and your documented actions — not by developing new offensive capability.
3. **Blue-team record:** the defenders' own log of what they saw, when, and what they did, written independently and compared with yours afterwards.
4. **Narrative report:** timeline, attack-path graph, decision points, the defenders' view at each step, and what each step depended on.
5. **Findings:** at least twelve across prevention, detection, response, architecture, process and people, grouped by root cause, prioritised by how much each reduces the adversary's options rather than by raw severity, each with an owner and an effort estimate.
6. **Measurement:** time to detect, time to triage, time to contain per phase; detection coverage before and after; what was never detected and why.
7. **Leadership outcome:** one page that asks for a specific decision, with the risk stated in operational and financial terms.
8. **Improvement and retest:** the lab owner implements a chosen subset; you retest comparably (same scenario, same measurement plan) and report the delta honestly, including anything that got worse.
9. **Portfolio version:** a sanitised public write-up with no operational attack detail and no third-party information, dual-use reviewed by a classmate and by the lab owner.

**Acceptance criteria**
- The exercise answers the question it was designed to answer, and the report says so in its first paragraph.
- Nothing irreversible happened; the cleanup register is complete and the lab owner confirms a clean environment.
- Red and blue timelines reconcile: every red action is accounted for in the blue record as detected, partially observed or invisible.
- At least four findings concern response and process rather than technology.
- Metrics are measured from instrumented data, not estimated, and the retest is comparable by design.
- The retest shows a measured change, with regressions reported as openly as improvements.
- The leadership page is understandable to a non-technical reader and asks for one decision.
- The public version contains no step-by-step technique, no tooling detail that functions as instructions, and no information about the owner's environment they have not approved.

**Stretch goals.** Run the exercise as an assumed-breach scenario and compare learning per hour against an external-start version; add a tabletop exercise for the response team and report the decision-making findings; model the exercise's cost and the value of each finding to argue the budget for next year.

**What it proves to an employer.** You can run a real exercise safely, tell the truth about the outcome, and leave the organisation measurably better at seeing and stopping an intrusion.

## Feeds into

- [OFF501 Frontier Seminar: AI-Driven Vulnerability Discovery and Defense](../../year_5/OFF501_frontier_seminar_ai_driven_vulnerability/README.md): measurement, evaluation design and the dual-use judgement developed here are the seminar's prerequisites.
- [OFF403 AI and LLM Red Teaming](../OFF403_ai_and_llm_red_teaming/README.md): the exercise governance and measurement model applied to AI systems and agents.
- [SEC401 Detection Engineering and Threat Hunting](../../../cybersecurity_defense/year_4/SEC401_detection_engineering_and_threat_hunting/README.md) and [SEC402 Digital Forensics and Incident Response](../../../cybersecurity_defense/year_4/SEC402_digital_forensics_and_incident_response/README.md): the receiving side of every finding you produce.
- [SEC501 Frontier Seminar: Threat Intelligence and Security Research](../../../cybersecurity_defense/year_5/SEC501_frontier_seminar_threat_intelligence/README.md): the intelligence that scenario design depends on.
- [IND401 Industry Co-op Studio](../../../../05_shared_years_3_to_5/IND401_industry_co_op_studio/README.md) and [CAR401 Career Lab II](../../../../05_shared_years_3_to_5/CAR401_career_lab_ii_interviews_system_design_and_ai/README.md): the exercise report and the purple-team programme are the two artefacts that get interviews for red team and detection roles.

_Last reviewed: 2026-10_
