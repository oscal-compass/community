# Governance Review – OSCAL Compass

What follows is a governance review and self-assessment for the **OSCAL Compass** project in preparation for **CNCF Incubation**.

- **Date Updated:** 2026-12-08
- **Governance repository:** <https://github.com/oscal-compass/community>

## Governance Evolution

* **Self-Assessment:** Governance has matured steadily since Sandbox acceptance (2024-06-21). Changes are made through public pull requests to the community repository and, where required, approved by the Oversight Committee through GitVote.
  * 2024-07: Org Admin role documented ([#38](https://github.com/oscal-compass/community/pull/38)).
  * 2024-08: Initial [SECURITY.md](https://github.com/oscal-compass/community/blob/main/SECURITY.md) ([#60](https://github.com/oscal-compass/community/pull/60)).
  * 2024-09: Project principles added to GOVERNANCE.md ([#77](https://github.com/oscal-compass/community/pull/77)).
  * 2024-10: Markdown linting added for consistent governance document style ([#84](https://github.com/oscal-compass/community/pull/84)).
  * 2025-04: Contributor ladder updated, replacing the triager role with a reviewer role ([#70](https://github.com/oscal-compass/community/pull/70)).
  * 2025-11: Governance process overhaul covering Oversight Committee elections, terms, chairs, representation limits, and voting ([#135](https://github.com/oscal-compass/community/pull/135)).
  * 2026: Oversight Committee chairs updated ([#160](https://github.com/oscal-compass/community/pull/160)); a new Oversight Committee member added by vote ([#165](https://github.com/oscal-compass/community/pull/165)); emeritus list updated ([#172](https://github.com/oscal-compass/community/pull/172)); an access continuity (bus factor) statement added ([#179](https://github.com/oscal-compass/community/pull/179)); and a spellcheck CI job added for governance documents ([#166](https://github.com/oscal-compass/community/pull/166)).
* **Planned improvements:** The governance document records intended changes as notes: restricting voter eligibility to active members ([Voter Eligibility](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#voter-eligibility)), requiring an endorsement from a core project maintainer ([Candidate Eligibility](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#candidate-eligibility)), and restricting one of the two yearly election cycles to core project maintainers ([Terms and Election Cycles](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#terms-and-election-cycles)).

## Discoverability

* **Requirement:** Clear and discoverable project governance documentation (Incubating: Suggested | Graduated: Required).
* **Evidence:**
  * [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md) is in the root of the community repository, alongside [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md), which it links to. <!-- TODO(maintainers): the community README does not currently link GOVERNANCE.md or MEMBERSHIP.md directly (it only refers to "governance and legal"). Add explicit links -->
  * Supporting documents in the same repository: [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md), [EMERITUS.md](https://github.com/oscal-compass/community/blob/main/EMERITUS.md), [election-process.md](https://github.com/oscal-compass/community/blob/main/election-process.md), [ADVOCATES.md](https://github.com/oscal-compass/community/blob/main/ADVOCATES.md), and [ADOPTERS.md](https://github.com/oscal-compass/community/blob/main/ADOPTERS.md).
  * Organization-wide defaults in [oscal-compass/.github](https://github.com/oscal-compass/.github) (`SECURITY.md` and `CODE_OF_CONDUCT.md`) point to the community repository, and the organization profile README links to the Code of Conduct.
  * Sub-project repositories link back to the community repository (for example the Trestle [code review policy](https://github.com/oscal-compass/compliance-trestle/blob/main/docs/code-review-policy.md) and [SECURITY.md](https://github.com/oscal-compass/compliance-trestle/blob/main/SECURITY.md)).
  * <!-- TODO(maintainers): add a direct link to GOVERNANCE.md from the org-level .github profile README and from each core repository README -->

## Accuracy and Clarity

* **Requirement:** Governance is up to date with actual project activities, meetings, elections, leadership, or approval processes, and clearly documents vendor-neutrality (Incubating: Suggested | Graduated: Required).
* **Evidence:**
  * **Up to date:** The governance, membership, and maintainer documents have been changed through pull requests during 2026 (see Governance Evolution above). Leadership changes are applied to [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md) and [EMERITUS.md](https://github.com/oscal-compass/community/blob/main/EMERITUS.md) as they happen.
  * **Meetings:** Two community calls run on the shared calendar (global, every other Tuesday; APAC-friendly, every other Thursday), with agenda and notes and YouTube recordings. See the [README](https://github.com/oscal-compass/community/blob/main/README.md#community-meetings-and-communications).
  * **Decision processes:** Lazy consensus, GitVote with simple-majority and supermajority profiles, and the proposal process. See [Decision Making Process](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#decision-making-process) and the [proposals README](https://github.com/oscal-compass/community/blob/main/proposals/README.md).
  * **Vendor neutrality:** The Oversight Committee and the core projects' maintainers come from more than one organization (see Multi-Organization Diversity below). The Linux Foundation is an Org Admin as a backstop. [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md) requires neutrality and a project-first mindset of Oversight Committee candidates, limits representation per company, and requires chairs to come from different companies where possible. <!-- TODO(maintainers): consider adding an explicit vendor-neutrality statement to GOVERNANCE.md, as the CNCF application asks for documented vendor-neutrality -->
  * **Elections:** An election process is defined in [election-process.md](https://github.com/oscal-compass/community/blob/main/election-process.md). <!-- TODO(maintainers): link to the results or announcement of the most recent election or appointment as evidence the process has been used -->

## Decisions and Role Assignments

* **Requirement:** Document how the project makes decisions on leadership roles, contribution acceptance, CNCF requests, and changes to governance/goals, plus onboarding/removal for specialized teams (e.g., Security Response) (Incubating: Suggested | Graduated: Required).
* **Evidence:**
  * **Leadership roles:** Oversight Committee elections, candidate eligibility, terms, vacancies, and representation limits are in [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#oversight-committee-succession-procedures). Reviewer and maintainer promotion (sponsorship by two maintainers and a public nomination issue, using the [issue templates](https://github.com/oscal-compass/community/tree/main/.github/ISSUE_TEMPLATE)) is in [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md).
  * **Contribution acceptance:** Merit-based review by maintainers and reviewers using pull requests, with merge rules in [CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md#merge-details-for-committers). Design changes of wider impact go through the [proposal process](https://github.com/oscal-compass/community/blob/main/proposals/README.md).
  * **Project and sub-project changes:** Adding, archiving, or deleting core projects needs a supermajority and non-core or lab projects a simple majority of the Oversight Committee ([GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#oscal-compass-core-and-non-core-projects)).
  * **Changes to governance:** A supermajority vote of the Oversight Committee; trivial changes need two Oversight Committee members ([GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#modifications-to-this-governance)).
  * **CNCF requests:** Handled by the Oversight Committee, whose duties include managing the project brand, cross-project decisions, and financial decisions.
  * **Specialized teams (security):** The Oversight Committee oversees resolution and disclosure of security issues. Reports go to GitHub private vulnerability reporting or the `oscal-compass-oversight` mailing list ([SECURITY.md](https://github.com/oscal-compass/community/blob/main/SECURITY.md)). A separate Security Team is anticipated but not yet formed; its intended composition and appointment are described in [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md#security-team).

## Maintainers and Maintainer Lifecycle

* **Complete List of Current Maintainers (Incubating: Required):**
  * Project-wide Oversight Committee, Org Admins, and community repository maintainers: [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md). Current Oversight Committee members are `rficcaglia` (Sunstone Secure), `butler54` (Red Hat), `ancatri` (IBM), `degenaro` (IBM), `vikas-agarwal76` (IBM), and `yuji-watanabe-jp` (IBM). The chairs for 2026 are `butler54` and `degenaro`.
  * Per-project maintainers:
    * [compliance-trestle](https://github.com/oscal-compass/compliance-trestle/blob/main/MAINTAINERS.md): `butler54`, `degenaro`, `vikas-agarwal76`.
    * [compliance-to-policy](https://github.com/oscal-compass/compliance-to-policy/blob/main/MAINTAINERS.md): `yana1205`, `yuji-watanabe-jp`.
    * [compliance-trestle-agile-authoring](https://github.com/oscal-compass/compliance-trestle-agile-authoring/blob/main/MAINTAINERS.md): `butler54`, `degenaro`, `vikas-agarwal76`.
  * <!-- TODO(maintainers): the CNCF requirement asks for names, GitHub handles, contact information, domain of responsibility, and company affiliation. MAINTAINERS.md in the community repo lists handle and affiliation only, and the per-project files list handles without affiliations. Add the missing columns, and add MAINTAINERS.md to agentic-agile-authoring and compliance-trestle-mcp, which have none -->
* **Active Maintainer Coverage (Incubating: Required):**
  * Three core sub-projects are maintained by two to three maintainers each, and the same people overlap across projects. The Oversight Committee has six members and covers the cross-project scope. Trestle, the largest project, has 57 contributors, requires two reviewers per pull request, and ships monthly releases (v5.2.2 on 2026-12-08).
  * <!-- TODO(maintainers): add a short assessment of whether the maintainer count is sufficient for review and release load on compliance-to-policy and the non-core projects, and any plan to add maintainers -->
* **Multi-Organization Diversity:**
  * Oversight Committee: Red Hat, Sunstone Secure, and IBM. The Linux Foundation is an Org Admin backstop. Adopters from several organizations are listed in [ADOPTERS.md](https://github.com/oscal-compass/community/blob/main/ADOPTERS.md). <!-- TODO(maintainers): list the organizations of the per-project maintainers (yana1205, and others) once affiliations are documented -->
  * **Needs attention before submission:** [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#maximal-and-minimal-representation) limits the Oversight Committee to no more than two members from the same company, but [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md) currently lists four IBM members out of six. The governance document applies the limit to election results, so this may be a legacy of the 2024 bootstrap committee, but reviewers are likely to notice. Document the transition plan (for example, seats that come up for election and which are expected to change) or change the limit. <!-- TODO(maintainers): resolve and describe here -->
* **Maintainer Lifecycle Process (Incubating: Suggested):**
  * **Onboarding:** Reviewer and maintainer requirements, sponsorship, nomination issue, and public vote are in [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md). Nomination [issue templates](https://github.com/oscal-compass/community/tree/main/.github/ISSUE_TEMPLATE) exist for member, reviewer, maintainer, and Oversight Committee nominations.
  * **Offboarding and emeritus:** Voluntary stepping down, inactivity handling (a 3-month grace period, a further month, then a two-thirds vote for the Oversight Committee; 12 months of inactivity for maintainers), and reinstatement are in [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#stepping-down-policy) and [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md#stepping-down-and-the-emeritus-process). Removal of a maintainer or committee member requires a supermajority vote.
  * **Examples of use:** Former committee members `mrgadgil`, `jpower432`, and `jflowers` are recorded in [EMERITUS.md](https://github.com/oscal-compass/community/blob/main/EMERITUS.md) ([#172](https://github.com/oscal-compass/community/pull/172)). A new committee member was added by vote in 2026-04 ([#165](https://github.com/oscal-compass/community/pull/165)).

## Ownership

* **Requirement:** Code and Doc ownership in GitHub and elsewhere matches documented governance roles (Incubating: Required).
* **Evidence:**
  * [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md#team-to-github-permissions) maps roles to GitHub team permissions (Member: read; Reviewer: write with merge restricted by code owner approval; Maintainer: maintain) and requires branch protection with code owner review.
  * [CODEOWNERS](https://github.com/oscal-compass/compliance-trestle/blob/main/.github/CODEOWNERS) in compliance-trestle assigns ownership to the `@oscal-compass/compliance-trestle-maintainers` team.
  * Org Admins (`vikas-agarwal76`, `degenaro`, and the Linux Foundation) are listed in [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md#org-admins). Org admin access is documented as administrative only, without independent decision-making power.
  * [Access Continuity](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#access-continuity) states that repository access, credentials, and legal rights are held by more than one person across multiple organizations.
  * <!-- TODO(maintainers): add CODEOWNERS (or equivalent) to the community repository and the other core repositories (compliance-to-policy, compliance-trestle-agile-authoring) and confirm the GitHub team membership matches the MAINTAINERS files -->
  * Trademarks and assets: The Oversight Committee manages the OSCAL Compass brand. <!-- TODO(maintainers): confirm domain (oscal-compass.dev), social accounts, and YouTube channel are owned by project admins or the Linux Foundation, and note any CNCF-managed assets -->

## Code of Conduct

* **Requirement:** Document adoption of CNCF Code of Conduct and cross-link from other governance documents (Incubating: Required).
* **Evidence:**
  * [CODE_OF_CONDUCT.md](https://github.com/oscal-compass/community/blob/main/CODE_OF_CONDUCT.md) adopts the CNCF Code of Conduct.
  * Cross-linked from [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#principles) and [CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md#code-of-conduct). It is also provided as an organization default in [oscal-compass/.github](https://github.com/oscal-compass/.github).
  * The Trestle README links to the community Code of Conduct, and the organization profile README links to it as well.
  * <!-- TODO(maintainers): add a direct link to CODE_OF_CONDUCT.md from the community README, which currently has none, and confirm every sub-project README links to it -->

## Subprojects

* **Requirement:** All subprojects are listed with leadership, contribution, and maturity status documented (Incubating: Required).
* **Evidence:** [GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#oscal-compass-core-and-non-core-projects) defines core, non-core, and lab projects and the process for changing status.

| Sub-project | Type | Language | Maintainers | Latest release |
| :--- | :--- | :--- | :--- | :--- |
| [compliance-trestle](https://github.com/oscal-compass/compliance-trestle) | Core | Python | `butler54`, `degenaro`, `vikas-agarwal76` | v5.2.2 (2026-12-08) |
| [compliance-to-policy](https://github.com/oscal-compass/compliance-to-policy) (C2P, Python) and [compliance-to-policy-go](https://github.com/oscal-compass/compliance-to-policy-go) | Core | Python, Go | `yana1205`, `yuji-watanabe-jp` | v1.0.0 (2026-11-10); Go v2.0.0-rc.1 |
| [compliance-trestle-agile-authoring](https://github.com/oscal-compass/compliance-trestle-agile-authoring) and its template repositories | Core | Python | `butler54`, `degenaro`, `vikas-agarwal76` | Not versioned (setup tooling and templates) |
| [agentic-agile-authoring](https://github.com/oscal-compass/agentic-agile-authoring) | Non-core | Python | <!-- TODO(maintainers) --> | v1.2.0 (2026-11-11) |
| [compliance-trestle-mcp](https://github.com/oscal-compass/compliance-trestle-mcp) | Non-core | Python | <!-- TODO(maintainers) --> | v1.0.0 (2026-11-11) |
| [oscal-sdk-go](https://github.com/oscal-compass/oscal-sdk-go) and [sdk-conformance](https://github.com/oscal-compass/sdk-conformance) | <!-- TODO(maintainers): core or non-core --> | Go | <!-- TODO(maintainers) --> | v0.0.9 (2025-10-30) |
| Demos and supporting repositories (`compliance-trestle-demos`, `compliance-trestle-fedramp`, `compliance-trestle-ssp-demo`, `e2e-demo*`, `oscal-insights`, `oscal-content`, `c2p-plugins-contrib`) | Non-core | Various | Core maintainers | N/A |

* **Lab organization:** [oscal-compass-lab](https://github.com/oscal-compass-lab) incubates new and closely related projects.
* <!-- TODO(maintainers): GOVERNANCE.md lists three sets of core projects (compliance-trestle, agile-authoring, and compliance-to-policy) and says all others are non-core unless explicitly included. Confirm where the Go SDK and its conformance suite belong, and update GOVERNANCE.md so this table and the governance document agree. Also confirm that the compliance-to-policy legacy Go module, marked deprecated, is accounted for -->

## Contributors and Community

* **Contributor Ladder (Incubating: Suggested):** [MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md) (Member, Reviewer, Maintainer, Oversight Committee) with requirements, sponsorship, and nomination steps.
* **Issue & Change Submission Process (Incubating: Required):** [CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md): pull requests to the relevant repository, merge rules, Apache 2.0 license headers, and the Developer Certificate of Origin (DCO) enforced by a bot on all repositories. Trestle adds a [code review policy](https://github.com/oscal-compass/compliance-trestle/blob/main/docs/code-review-policy.md) and conventional-commit checks. Issue templates are provided in the community repository.
* **Public Communication Channels (Incubating: Required):**
  * CNCF Slack: [#oscal-compass-trestle-agileauthoring-c2p](https://cloud-native.slack.com/archives/C06F3PEPNBW).
  * Mailing list: [oscal-compass@googlegroups.com](https://groups.google.com/g/oscal-compass).
  * GitHub Issues, Discussions, and Pull Requests in each repository.
  * Public community calls and recordings (see Meeting Schedule).
  * <!-- TODO(maintainers): the incubation application draft lists Slack channel #oscal-compass and a mailing list named cncf-oscal-compass, which do not match the README. Confirm which are correct, or create the channels, and align all documents -->
* **Non-Public Communication Channels (Incubating: Required):** The Oversight Committee mailing list `oscal-compass-oversight@googlegroups.com` receives security reports, and GitHub private vulnerability reporting is the alternative security channel ([SECURITY.md](https://github.com/oscal-compass/community/blob/main/SECURITY.md)). Code of Conduct reports go to the committee members listed in [MAINTAINERS.md](https://github.com/oscal-compass/community/blob/main/MAINTAINERS.md) ([CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md#code-of-conduct)). Maintainer discussions about nominees are private only where feedback to an individual is needed ([MEMBERSHIP.md](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md#maintainer-requirements)). Oversight Committee meetings may be public or private at the committee's discretion.
* **Public Meeting Schedule (Incubating: Required):** Two community calls on the [LFX shared calendar](https://zoom-lfx.platform.linuxfoundation.org/meetings/trestlegrc?view=week): global, every other Tuesday at 11:00 ET, and APAC-friendly, every other Thursday at 05:00 GMT. Agenda and notes are in a [public document](https://docs.google.com/document/d/1XTYM7xnWlIqd-8Nn5-qtgvgk8kH3NSmYle5yZvaS7qs/edit?usp=sharing), and recordings are on the [YouTube channel](https://www.youtube.com/@OSCAL-Compass). <!-- TODO(maintainers): confirm the calls are also on the CNCF public calendar, as the application claims -->
* **Contribution Documentation & Recruitment (Incubating: Required):** [CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md) encourages newcomers to start with low-hanging-fruit issues and to contact maintainers before larger contributions. A Google Summer of Code 2026 project on OSCAL Artifact Integrity is documented in the [technical presentations](https://github.com/oscal-compass/community/blob/main/README.md#technical-presentations), and a call for adopters is open in [community#191](https://github.com/oscal-compass/community/issues/191). <!-- TODO(maintainers): confirm `good first issue` labels are applied in the core repositories and describe any mentorship program -->
