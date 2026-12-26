# Field guide: what top developers know

**One page per topic, from the first computers to AI agents.** Each page tells you what a thing is, why it exists, how it works, where it is used, and what strong engineers know about it that beginners do not. Every page has a diagram, code you can run, practice tasks and questions with answers.

## How this differs from the courses

The [courses](../CATALOG.md) teach a subject over weeks, with labs and projects. The field guide gives you a working understanding of one topic in about half an hour. Use it to explore, to revise, to prepare for an interview, or to fill a gap at work. Each page links to the full courses behind it.

## What "top 1%" means here

It does not mean knowing every tool. It means five habits that are rare together:

1. **You know what happens underneath.** When something is slow or broken, you can reason one or two layers down: from the framework to the runtime, the operating system, the network, the hardware.
2. **You measure before you believe.** You profile before optimising, test before claiming, and check numbers, including the ones an AI gives you.
3. **You choose on purpose.** You can name what a choice costs, not only what it gives, and you pick the boring option when it is enough.
4. **You finish.** Tests, errors, monitoring, documentation and the last 10% are part of the work.
5. **You explain clearly.** People who are not experts understand your designs, and can disagree with them.

## A path through the guide

```mermaid
flowchart LR
    A["1 History and hardware"] --> B["2 Programming"]
    B --> C["3 CS core"]
    C --> D["4 Software engineering"]
    D --> E["5 Cloud and operations"]
    C --> F["6 Data"]
    F --> G["7 AI and machine learning"]
    E --> H["8 Security"]
    G --> I["9 Specialist fields"]
    H --> I
```

Sections 1 to 4 are for everyone. After that, follow your field and read [Security principles](08_security/README.md) whatever you do.

**A steady pace:** three pages a week. Read once, close the page, and write what you remember. Run the code and change one thing. Do one practice task. A week later, answer the "Check yourself" questions again without looking.

## Sections

<!-- index:start -->
| Section | Pages written | What is in it |
|---|---|---|
| [History and hardware](01_history_and_hardware/README.md) | 9 of 9 | Where computers came from and what the machine is really doing. |
| [Programming](02_programming/README.md) | 14 of 14 | How code runs, the main languages, and the daily tools of the craft. |
| [Computer science core](03_cs_core/README.md) | 16 of 16 | The ideas that outlive every framework. |
| [Software engineering](04_software_engineering/README.md) | 15 of 16 | Designing, building, testing and shipping with other people. |
| [Cloud and operations](05_cloud_and_operations/README.md) | 17 of 17 | Containers, Kubernetes, infrastructure, monitoring and reliability. |
| [Data](06_data/README.md) | 13 of 13 | Analysis, statistics, experiments and data engineering. |
| [AI and machine learning](07_ai_and_machine_learning/README.md) | 20 of 22 | From linear regression to agents, and running them in production. |
| [Security](08_security/README.md) | 12 of 12 | Defence, professional testing with permission, and the law around both. |
| [Specialist fields](09_specialist_fields/README.md) | 0 of 7 | Embedded, robotics, graphics, quantum, ledgers, games and payments. |

116 of 126 pages written.
<!-- index:end -->

## How pages are checked

Code samples followed by an "Output:" block are run by `python tools/check_field_guide.py`, which compares what they print with what the page shows. Samples that need a tool most readers will not have installed, such as a Kubernetes cluster, show no output and say what they need. Facts that can change carry a source and a date. The page format is Template D in the [content standard](../docs/CONTENT_STANDARD.md).

For videos on any topic, see the [video library](../07_library/video_library/README.md).
