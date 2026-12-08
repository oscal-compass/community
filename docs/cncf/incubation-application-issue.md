# OSCAL Compass Incubation Application (v1.6)

<!--
File: docs/cncf/incubation-application-issue.md
Source Template: https://github.com/cncf/toc/blob/main/.github/ISSUE_TEMPLATE/template-incubation-application.md (v1.6)
Note: Complete all TODO items and verify criteria before submitting the application.
-->

## Review Project Moving Level Evaluation

- [ ] I have reviewed the TOC's [moving level readiness triage guide](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment), ensured the criteria for my project are met before opening this issue, and understand that unmet criteria will result in the project's application being closed.

- **Project Repositories:** <https://github.com/oscal-compass>
- **Project Website:** <https://oscal-compass.dev>
- **Core Sub-Projects:** `compliance-trestle`, `compliance-to-policy`, `compliance-trestle-agile-authoring`
- **Non-Core Sub-Projects:** `agentic-agile-authoring`, `compliance-trestle-mcp`
- **Community/Governance:** `community`
- **Related Projects:** None operated by the core maintainers in other foundations. <!-- TODO(maintainers): confirm, per the CNCF template, whether any maintainer operates a technically related project in another foundation (Linux Foundation, Apache, Eclipse, etc.) -->
- **Communication:** CNCF Slack ([#oscal-compass-trestle-agileauthoring-c2p](https://cloud-native.slack.com/archives/C06F3PEPNBW)), GitHub Discussions, Mailing List ([oscal-compass@googlegroups.com](https://groups.google.com/g/oscal-compass))
- **Points of Contact:** Oversight Committee Chairs `butler54` (Red Hat) and `degenaro` (IBM), reachable at `oscal-compass-oversight@googlegroups.com`. <!-- TODO(maintainers): the CNCF template asks for names and emails of individual contacts; add them -->

## Application Level Assertion

- [x] Project is currently Sandbox (accepted 20240621) and applying for Incubation.

## Adoption & Adopter Interviews

- [x] Documented adopters available at: <https://github.com/oscal-compass/community/blob/main/ADOPTERS.md> (AWS, Government Technology Agency of Singapore, IBM, OWASP GovOps Working Group, Red Hat, sbomify, Sunstone Secure).
- [ ] Adopter Interviews: In-progress submission of 5–7 adopter questionnaires ([`oscal-compass/community#191`](https://github.com/oscal-compass/community/issues/191)).

## Application Process Principles

- **General Technical Review (GTR):** Completed for Day 0 and Day 1 (Day 2 applies to graduation): [GTR snapshot 2026-12-08](https://github.com/cncf/toc/blob/main/projects/oscal-compass/tech-review/2026-12-08.md). <!-- TODO(maintainers): the cncf/toc links in this file are placeholders. Resolve the TODOs in tech-review.md, open the PR to cncf/toc, then set the snapshot date in the file name and links to match -->
- **Governance Review:** Completed: [governance review 2026-12-08](https://github.com/cncf/toc/blob/main/projects/oscal-compass/governance-review/2026-12-08.md). <!-- TODO(maintainers): resolve the TODO comments in governance-review.md, then record the revision date and link here -->
- **Vendor-Neutrality:** [x] See [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md) and the [governance review](https://github.com/cncf/toc/blob/main/projects/oscal-compass/governance-review/2026-12-08.md#accuracy-and-clarity). <!-- TODO(maintainers): add an explicit vendor-neutrality statement to GOVERNANCE.md and link it here -->
- **Documentation & Demos:** [x] Available at <https://oscal-compass.dev>, the [Trestle documentation](https://oscal-compass.github.io/compliance-trestle/latest/), and the [C2P end-to-end walkthrough](https://github.com/oscal-compass/compliance-to-policy/blob/main/docs/end-to-end/README.md).

## Governance, Maintainers, & Contributors

- **Governance Documentation:** [x] Up-to-date documentation and election processes at [`GOVERNANCE.md`](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md) and [`election-process.md`](https://github.com/oscal-compass/community/blob/main/election-process.md).
- **Maintainer Lifecycle:** [x] Documented stepping-down policies, emeritus status, and active multi-org maintainers ([`MAINTAINERS.md`](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md), [`EMERITUS.md`](https://github.com/oscal-compass/community/blob/main/EMERITUS.md)). <!-- TODO(maintainers): see the multi-organization note in governance-review.md; four of six Oversight Committee members are from one company, while GOVERNANCE.md limits this to two -->
- **Code of Conduct:** [x] Adheres to the [CNCF Code of Conduct](https://github.com/oscal-compass/community/blob/main/CODE_OF_CONDUCT.md) across repositories.
- **Contributor Ladder & Meetings:** [x] Documented in [`MEMBERSHIP.md`](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md) and [`CONTRIBUTING.md`](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md), with community calls on the [LFX shared calendar](https://zoom-lfx.platform.linuxfoundation.org/meetings/trestlegrc?view=week). <!-- TODO(maintainers): the draft stated the calls are synced with the public CNCF calendar; confirm -->

## Engineering Principles & Security

- **Releases & Roadmap:** [x] Regular releases for `compliance-trestle` (v5.2.2, 2026-12-08) and `compliance-to-policy` (v1.0.0, 2026-11-10); public roadmap at [`ROADMAP.md`](https://github.com/oscal-compass/community/blob/main/ROADMAP.md) and the [Trestle roadmap board](https://github.com/orgs/oscal-compass/projects/2).
- **Security Reporting & Access Control:** [x] Defined reporting process in [`SECURITY.md`](https://github.com/oscal-compass/community/blob/main/SECURITY.md), organization-wide 2FA, and branch protections.
- **Security Assessments:** Completed: [security self-assessment](https://github.com/cncf/toc/blob/main/projects/oscal-compass/security-assessment/self-assessment.md). `compliance-trestle` holds the OpenSSF Best Practices [Silver badge](https://www.bestpractices.dev/projects/9408). <!-- TODO(maintainers): resolve the TODO comments in security-self-assessment.md, and obtain OpenSSF Best Practices badges for the other core repositories (compliance-to-policy, compliance-trestle-agile-authoring) -->

## Ecosystem & Specification Status

- **Ecosystem Integrations:** [x] Integrates with Kubernetes, Kyverno, Open Cluster Management, Auditree, and NIST OSCAL (OPA/Gatekeeper is on the C2P roadmap). <!-- TODO(maintainers): the previous draft listed OPA/Gatekeeper as an integration, but the C2P README lists it only under roadmap; confirm -->
- **Specification Project Info:** N/A (OSCAL Compass implements the NIST OSCAL specification rather than defining a new normative spec).

## Additional Information

- **Sandbox growth (as of 2026-12-08):**
  - Adopters grew to seven organizations, with five added between October and November 2026 (AWS, Government Technology Agency of Singapore, Sunstone Secure, OWASP GovOps Working Group, sbomify).
  - `compliance-trestle` has 57 contributors, releases roughly monthly (v5.2.0 on 2026-10-05, v5.2.1 on 2026-11-10, v5.2.2 on 2026-12-08), and a Scorecard score of 9 out of 10.
  - `compliance-to-policy` reached v1.0.0 (2026-11-10), `compliance-trestle-mcp` reached v1.0.0, and `agentic-agile-authoring` v1.2.0 (both 2026-11-11).
  - A Google Summer of Code 2026 project on OSCAL Artifact Integrity was presented ([slides](https://github.com/oscal-compass/community/blob/main/presentations/oscal-artifact-integrity-gsoc-2026.pdf)).
  - A public [call for adopters](https://github.com/oscal-compass/community/issues/191) is open.
- **Security:** Nine advisories were published for `compliance-trestle` in 2026, including two follow-ups to earlier fixes. See the [self-assessment appendix](https://github.com/cncf/toc/blob/main/projects/oscal-compass/security-assessment/self-assessment.md#appendix).
- <!-- TODO(maintainers): add KubeCon talks, DevStats highlights, and recent TAG engagement (and its date and link) if applicable -->
