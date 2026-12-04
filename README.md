# <img alt="Logo" width="50px" src="./assets/oscal-compass-color.png" style="vertical-align: middle;" /> OSCAL Compass Community

## Welcome to the OSCAL Compass Community repository

The OSCAL Compass project is a set of tools that enable the creation, validation, and governance of documentation artifacts for compliance needs. It leverages NIST's OSCAL ([Open Security Controls Assessment Language](https://pages.nist.gov/OSCAL/)) as a standard data format for interchange between tools and people, and provides an opinionated approach to OSCAL adoption.

OSCAL Compass is made up of several projects with different release cycles. Collectively, these enable end-to-end automation of various compliance processes. This repository shares OSCAL Compass's activity and collaboration details across the community and include the most current information about the project.

Contributing new features, resolving bugs and issues, and refining the documentation experience through pull requests are welcome. More information about contributing to the OSCAL Compass projects, contributor roles, governance and legal, and licenses can be found in proceeding sections of this document.

## End User
The OSCAL Compass project intends to support an end-to-end workflow for compliance management  
that can be integrated into an automated pipeline.

### Security

- Allow for secure configuration of project components
- Isolating plugin processes
- Protect sensitive data in transit using mTLS to secure plugin communication.
- Plugins only receive configuration that is pre-declared in the plugin manifest and user associated selections
  
## Community Goals

The goals of this open source community includes the following:

- Drive adoption of the OSCAL standard using Trestle, Agile Authoring, and C2P tools for end-to-end compliance automation.
- Come up with use-cases for automating compliance processes in an organization and the required tooling support.
- Influence the OSCAL standard based on the requirements and use-cases identified.


## Learn about the projects

[Trestle](https://github.com/oscal-compass/compliance-trestle)

Trestle is an ensemble of tools that enable the creation, validation, and governance of documentation artifacts for compliance needs. It leverages NIST's OSCAL as a standard data format for interchange between tools and people, and provides an opinionated approach to OSCAL adoption.

Trestle is designed to operate as a CI/CD pipeline running on top of compliance artifacts in git, to provide transparency for the state of compliance across multiple stakeholders in an environment friendly to developers. Trestle passes the generated artifacts onto tools that orchestrate the enforcement, measurement, and reporting of compliance.

[Agentic Agile Authoring](https://github.com/oscal-compass/agentic-agile-authoring)

Compliance authoring for OSCAL artifacts based on the OSCAL Compass MCP Server and a GenAI agentic solution with Human-in-the-Loop (HITL) by design, as authoring skills run inside your IDE (Claude Code, OpenCode).

[Agile Authoring](https://github.com/oscal-compass/compliance-trestle-agile-authoring)

Agile Authoring is a collaborative platform enabling various compliance personas to orchestrate their individual aspects of the compliance artifacts via an interface of their choice. It is a Trestle-based GitOps automated workflow and ensures artifacts consistency and traceability. It provides ready to use CI/CD pipeline configuration and setup using a GitOps approach with Trestle for OSCAL document management and collaboration.

[Compliance to Policy](https://github.com/oscal-compass/compliance-to-policy) (aka C2P)

Compliance-to-Policy (C2P) bridges Compliance as Code and Policy as Code. C2P takes Compliance requirements and generates technical policies for Policy Validation Points (PVPs), and takes PVP native results and generates Compliance Assessment Results. C2P reduces the cost to implement the interchange between Compliance artifacts and PVP proprietary artifacts. C2P is extensible to various PVPs through plugin.

### Video Introduction

<a href="http://www.youtube.com/watch?feature=player_embedded&v=wC9QEUoCcuo" target="_blank">
 <img src="http://img.youtube.com/vi/wC9QEUoCcuo/mqdefault.jpg" alt="Watch the video"/>
</a>

Presentation [slides](presentations/oscal-compass-End-to-End-final.pdf)

### Technical presentations

- **OSCAL Artifact Integrity (Google Summer of Code 2026)** — Signing and verifying JSON artifacts and connected OSCAL packages, including proposed GitHub Actions release workflows. [PDF](presentations/oscal-artifact-integrity-gsoc-2026.pdf) · [PowerPoint](presentations/oscal-artifact-integrity-gsoc-2026.pptx)

## Community meetings and communications

### Scheduled meetings

Please attend! All are invited.

| Meeting           | When                                                                                                                                                      | Where                                                                                                                   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| **Global**        | Every other Tuesday starting on April 23, 2024 · 11:00 – 12:00pm ET [convert to your local time.](https://mytime.io/11am/ET)                              | [Zoom](https://zoom-lfx.platform.linuxfoundation.org/meeting/91709345128?password=5510325d-895f-4932-a843-df728dc3028d) |
| **APAC friendly** | Every other following Thursday starting on November 30, 2024 - 05:00 GMT / 16:00 AEDT / 1030 IST [convert to your local time.](https://mytime.io/5am/GMT) | [Zoom](https://zoom-lfx.platform.linuxfoundation.org/meeting/97945872533?password=abad1bfe-cc9a-49d8-9aa6-99bb469a434d) |


Meeting agenda and notes [Google Docs](https://docs.google.com/document/d/1XTYM7xnWlIqd-8Nn5-qtgvgk8kH3NSmYle5yZvaS7qs/edit?usp=sharing)

We also have a [shared calendar](https://zoom-lfx.platform.linuxfoundation.org/meetings/trestlegrc?view=week).

**Recordings**

All of our meeting recordings are available for review on our YouTube [channel](https://www.youtube.com/@OSCAL-Compass).

### Email

Google Group: [oscal-compass](https://groups.google.com/g/oscal-compass)\
oscal-compass@googlegroups.com

### CNCF Community invite

Cloud Native Computing Foundation on Slack: [Join](https://communityinviter.com/apps/cloud-native/cncf)

### Chat anytime

Slack: [#oscal-compass-trestle-agileauthoring-c2p](https://cloud-native.slack.com/archives/C06F3PEPNBW)

- Use an LFID to login to slack, see [https://identity.linuxfoundation.org/](https://identity.linuxfoundation.org/)
- You can login to Slack using another account like Google, Apple

## Contribution

Our project welcomes external contributions. Please consult [contributing](CONTRIBUTING.md) to get started.

## License & Authors

If you would like to see the [detailed LICENSE](LICENSE).
Consult [maintainers](MAINTAINERS.md) for the current list of maintainers for various projects in the oscal-compass community.

```text
# Copyright (c) 2026 The OSCAL Compass Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

```

______________________________________________________________________

We are a Cloud Native Computing Foundation sandbox project.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://www.cncf.io/wp-content/uploads/2022/07/cncf-white-logo.svg">
  <img src="https://www.cncf.io/wp-content/uploads/2022/07/cncf-color-bg.svg" width=300 />
</picture>

The Linux Foundation® (TLF) has registered trademarks and uses trademarks. For a list of TLF trademarks, see [Trademark Usage](https://www.linuxfoundation.org/legal/trademark-usage).

*OSCAL Compass is an independent open source project. It is not affiliated with, endorsed by, or sponsored by the National Institute of Standards and Technology (NIST) or any other government agency.*

*OSCAL Compass was originally contributed by IBM.*
