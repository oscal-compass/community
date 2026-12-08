# Incubation Application To-Do

Work remaining before the incubation application can be submitted to `cncf/toc`. This list is meant to shrink.

## How to maintain this list

- When an item is done, **delete the line**. Do not tick it, so the file only ever shows open work.
- If an item has an inline `TODO(maintainers)` comment in one of the review files, delete that comment in the same change.
- Add new items under the section that fits. Link the source file and line when there is one.
- To check that nothing was missed, run `grep -rn "TODO(maintainers)" docs/cncf --include='*.md'`. The result should match the items below. Ignore this file, which only mentions the marker in text.
- The application is ready to submit when this file has no items left, other than the final submission steps.

Last reviewed: 2026-12-08

## 1. Long lead time (start first)

These depend on other people or on calendar time.

- [ ] **Joint security assessment with TAG Security and Compliance (Suggested).** The template suggests it and the self-assessment is still required. It takes calendar time, so decide early. If pursued, open the `joint-security-review` issue in `cncf/toc`. The self-assessment is its input.
- [ ] **Adopter questionnaires (Required).** Submit 5–7 adopters through the [CNCF Adopter Submission Form](https://docs.google.com/forms/d/1n1oLC6IKj5-7S_xeEjIdEjbtS9SWniuAo7IIOyLFuK8/edit). This must be done before the TOC assigns the application, and triage checks for the entry. Tracked in [community#191](https://github.com/oscal-compass/community/issues/191).
- [ ] **At least three adopters (Required).** Confirm that `ADOPTERS.md` has at least three adopters using the project in development, test or production beyond the maintainers' own employers. The CNCF FAQ allows sponsoring organizations to be listed, and the TOC decides whose interview feedback is of enough quality, so favor adopters the TOC can verify. Review each entry against that standard.
- [ ] **OpenSSF Best Practices badge (Required).** Triage checks for a "passing" badge at 100% for the project. Trestle already holds the Silver badge. Decide whether the other core repositories (`compliance-to-policy`, `compliance-to-policy-go`, `compliance-trestle-agile-authoring`) also get one. The roadmap says Silver across repositories. Record each badge in the self-assessment appendix. (`security-self-assessment.md:153`, `incubation-application-issue.md:49`)

## 2. Decisions for the Oversight Committee

- [ ] **IBM representation.** `GOVERNANCE.md` allows at most 2 members per company, but `MAINTAINERS.md` lists 4 IBM members out of 6. Either document a transition plan or change the rule, then describe the outcome in the governance review. (`governance-review.md:65`, `incubation-application-issue.md:41`)
- [ ] **Go SDK status.** Decide whether `oscal-sdk-go` and `sdk-conformance` are core or non-core, name their maintainers, and update `GOVERNANCE.md` to match. Also confirm how the deprecated `compliance-to-policy/go` module is treated. (`governance-review.md:103`, `governance-review.md:107`)
- [ ] **Security response roles (Required).** Name who triages security reports (the `MEMBERSHIP.md` Security Team is only anticipated), and set response targets or state that they are best effort. The CNCF template asks for this separately from the reporting process. (`security-self-assessment.md:128`)
- [ ] **Maintainer affiliation policy (Required).** Adopt and document a rule that affiliations are updated within 30 days of an employment change. No such policy exists yet.
- [ ] **Code of Conduct reporting path.** `CONTRIBUTING.md` sends reports to "Code of Conduct Committee members" in `MAINTAINERS.md`, but no such committee is listed. The CNCF Code of Conduct uses `conduct@cncf.io`. Pick the path, fix `CONTRIBUTING.md`, and correct the sentence in `governance-review.md:119`.
- [ ] **Contributor activity and diversity.** Several repositories have only 2–6 contributors (`compliance-trestle-mcp`, `agentic-agile-authoring`, `compliance-trestle-agile-authoring`, `compliance-to-policy`). Decide how to present this honestly, or plan recruitment. Trestle (57 contributors) and C2P Go (14) are stronger.
- [ ] **Vendor-neutrality statement.** Add an explicit statement to `GOVERNANCE.md`, then link it from the application. (`governance-review.md:37`, `incubation-application-issue.md:35`)
- [ ] **Communication channels.** Confirm the Slack channel and mailing list names used everywhere. The README has `#oscal-compass-trestle-agileauthoring-c2p` and `oscal-compass@googlegroups.com`. Align all documents. (`governance-review.md:118`)
- [ ] **Maintainer coverage statement.** Decide whether the maintainer count is enough for `compliance-to-policy` and the non-core projects, and whether to add maintainers. (`governance-review.md:62`)

## 3. Repository changes

### In this repository (`community`)

- [ ] Expand `MAINTAINERS.md` with names, contact information, domain of responsibility and affiliation (Required, all four). Also document maintainer lifecycle usage: the issue template requires it, although the governance review template only suggests it. (`governance-review.md:59`)
- [ ] Link `GOVERNANCE.md`, `MEMBERSHIP.md` and `CODE_OF_CONDUCT.md` directly from `README.md`. (`governance-review.md:24`, `governance-review.md:89`)
- [ ] Add a `CODEOWNERS` file. (`governance-review.md:79`)
- [ ] Document a roadmap change process for the community roadmap (Suggested). Trestle has one. (`ROADMAP.md`)
- [ ] Decide which self-assessment is the source of truth: the root `SELF_ASSESSMENT.md` or `docs/cncf/security-self-assessment.md`. Remove or redirect the other so the TOC does not see two versions.

### In other repositories

- [ ] Review `oscal-compass/.project` (`project.yaml`, `maintainers.yaml`). Confirm the repository list, maintainers, adopters path and security policy path are current, and add the incubation entry to the maturity log when the application issue exists.
- [ ] Enable GitHub Discussions in `compliance-to-policy`, or stop claiming Discussions in every repository (`governance-review.md:116`, `security-self-assessment.md:121`, `incubation-application-issue.md:19`).
- [ ] Add `MAINTAINERS.md` to `agentic-agile-authoring` and `compliance-trestle-mcp`, and add affiliations to the existing per-project files. (`governance-review.md:59`, `governance-review.md:101`, `governance-review.md:102`)
- [ ] Add `CODEOWNERS` to `compliance-to-policy` and `compliance-trestle-agile-authoring`, and confirm the GitHub teams match the `MAINTAINERS.md` files. (`governance-review.md:79`)
- [ ] Link `GOVERNANCE.md` from the `oscal-compass/.github` profile README and from each core repository README. (`governance-review.md:28`)
- [ ] Add `SECURITY-INSIGHTS.yml` to the core repositories, or remove the row from the self-assessment. (`security-self-assessment.md:24`)
- [ ] Bring the other core repositories closer to Trestle's security pipeline (coverage and static analysis gates, CodeQL, Scorecard, Dependabot), or document the gap and a plan. (`security-self-assessment.md:117`)
- [ ] Apply `good first issue` labels in the core repositories, and document any mentorship program. (`governance-review.md:121`)

## 4. Facts to confirm

Only the maintainers can answer these. Each is a one-line check.

- [ ] Organization-wide 2FA (Required) and branch protections are enabled. Add evidence, and describe commit signing and tag protection. (`security-self-assessment.md:118`)
- [ ] Domain, social accounts and the YouTube channel are owned by project admins or the Linux Foundation. Note any CNCF-managed assets. (`governance-review.md:80`)
- [ ] Community calls appear on the CNCF public calendar. (`governance-review.md:120`, `incubation-application-issue.md:43`)
- [ ] OPA/Gatekeeper is roadmap only, not a current integration. (`incubation-application-issue.md:53`)
- [ ] No other repository has security advisories. Add the fixed version for each Trestle advisory. (`security-self-assessment.md:138`)
- [ ] A private maintainer channel exists or does not. (`security-self-assessment.md:120`)
- [ ] C2P Go plugin certificates are ephemeral per plugin process. (`tech-review.md:67`)
- [ ] CI includes, or does not include, a live-cluster apply and delete test. (`tech-review.md:80`)
- [ ] Upgrade, downgrade and upgrade testing is performed, or state that it is not. (`tech-review.md:89`)
- [ ] No maintainer operates a technically related project in another foundation. (`incubation-application-issue.md:18`)
- [ ] The statement that no telemetry is collected is accurate for every sub-project. It was provided by a maintainer and not checked in code. (`tech-review.md`, Sovereignty)

## 5. Content to write

- [ ] **Case studies.** Two or three real adoption scenarios, with the adopters' agreement. (`security-self-assessment.md:154`)
- [ ] **Related projects comparison.** For example OpenControl, ComplianceAsCode/content, other OSCAL SDKs and commercial GRC offerings. (`security-self-assessment.md:155`)
- [ ] **Advisory lessons learned.** A short summary of the 2026 advisories, and any fuzzing or review work added in response. (`security-self-assessment.md:152`)
- [ ] **Election evidence.** Link to the results or announcement of the most recent election or appointment. (`governance-review.md:38`)
- [ ] **Per-project maintainer organizations.** List them once affiliations are documented. (`governance-review.md:64`)
- [ ] **Performance figures.** Measured resource use for large catalogs such as NIST SP 800-53, or state that none are published. (`tech-review.md:43`)
- [ ] **Individual points of contact.** Names and emails for the application. (`incubation-application-issue.md:20`)
- [ ] **Growth highlights.** KubeCon talks, DevStats, and any TAG engagement with date and link. (`incubation-application-issue.md:65`)

## 6. Submission steps

Do these last, in order.

- [ ] Resolve every item above, including the placeholders for the GTR and governance review links at `incubation-application-issue.md:33` and `incubation-application-issue.md:34`, and confirm `grep -rn "TODO(maintainers)" docs/cncf` finds nothing outside this file.
- [ ] Submit the Adopter Submission Form entries (see section 1) before the application is assigned.
- [ ] Open PRs to `cncf/toc` for the GTR (`projects/<project>/tech-review/YYYY-MM-DD.md`) and the self-assessment (`projects/<project>/security-assessment/self-assessment.md`). Check where the TOC wants the governance review.
- [ ] Set the snapshot dates and the project folder name in the links in `incubation-application-issue.md` to match what was merged. The current links use `oscal-compass` and `2026-12-08` as placeholders.
- [ ] Expand `incubation-application-issue.md` to answer every checkbox in the current [incubation template](https://github.com/cncf/toc/blob/main/.github/ISSUE_TEMPLATE/template-incubation-application.md), with a link or assertion for each.
- [ ] Create the issue from the "Project Incubation Application" template so it gets the labels, paste the content over the body, and delete the header comment and all `TODO(maintainers)` comments.
- [ ] Tick the readiness checkbox only after reviewing the TOC's [triage guide](https://github.com/cncf/toc/blob/main/operations/dd-toc-guide.md#initial-triageevaluation-prior-to-assignment).
