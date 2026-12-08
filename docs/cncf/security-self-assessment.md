# Security Self-Assessment – OSCAL Compass

## Metadata

| Field | Value |
| :--- | :--- |
| **Assessment Stage** | Draft, pending maintainer review |
| **Date Updated** | 2026-12-08 |
| **Software** | <https://github.com/oscal-compass> |
| **Security Provider** | No. OSCAL Compass enables compliance document authoring, validation, and transformation. It integrates with security providers (policy engines) but is not itself a security provider. |
| **Languages** | Python, Go |
| **SBOM** | OSCAL Compass sub-projects do not currently publish SBOMs with releases. Releases of `compliance-trestle` carry SLSA build provenance attestations. |

## Security Links

| Document | URL |
| :--- | :--- |
| Security Policy | <https://github.com/oscal-compass/community/blob/main/SECURITY.md> |
| Trestle Security Documentation | <https://github.com/oscal-compass/compliance-trestle/blob/main/SECURITY.md> |
| Governance | <https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md> |
| Dependency Policy (Trestle) | <https://github.com/oscal-compass/compliance-trestle/blob/main/DEPENDENCY_POLICY.md> |
| Code Review Policy (Trestle) | <https://github.com/oscal-compass/compliance-trestle/blob/main/docs/code-review-policy.md> |
| Security Advisories (Trestle) | <https://github.com/oscal-compass/compliance-trestle/security/advisories> |
| Security Insights | Not yet provided <!-- TODO(maintainers): add SECURITY-INSIGHTS.yml to the core repositories or remove this row --> |

## Overview

OSCAL Compass is a set of open source tools for authoring, validating, governing, and enforcing compliance artifacts as code, built on NIST's Open Security Controls Assessment Language (OSCAL).

### Background

Organizations in regulated industries must show that cloud-native workloads meet requirements for privacy, data protection, and resilience. Traditionally this is done with manual, document-based processes. NIST OSCAL defines machine-readable formats (catalogs, profiles, component definitions, system security plans, assessment plans and results, and plans of action and milestones) that allow compliance documents to be treated as code.

OSCAL Compass provides an opinionated approach to the OSCAL standard:

* **Compliance Trestle** manages OSCAL documents in a Git workspace with a command line and a Python SDK.
* **Agile Authoring** and **Agentic Agile Authoring** add GitOps-based collaboration, and AI-assisted authoring with a human in the loop, on top of Trestle (the latter through the Trestle MCP server).
* **Compliance-to-Policy (C2P)** bridges compliance-as-code and policy-as-code: it turns OSCAL component definitions into native policies for policy engines (for example Kyverno, Kubernetes ValidatingAdmissionPolicy, Open Cluster Management, and Auditree), and turns the engines' results into OSCAL assessment results.

### Actors

OSCAL Compass runs as user-operated tools rather than a multi-tenant service. The actors and their isolation are:

| Actor | Description | Isolation and trust boundary |
| :--- | :--- | :--- |
| **Compliance Trestle** | Python CLI and library that creates, splits, merges, validates, and assembles OSCAL documents, and generates and re-assembles Markdown and DrawIO representations. Fetches remote OSCAL content over HTTPS and SFTP when asked. | Runs with the privileges of the user or CI job. Remote content is untrusted input and is subject to schema validation and fetch restrictions (see Security functions). |
| **Compliance-to-Policy (C2P)** | Python library and CLI, and a Go implementation, that generates policies from OSCAL component definitions and aggregates policy engine results into OSCAL assessment results. | Policy engine specifics are isolated in plugins. In the Go implementation each plugin runs as a separate process and talks to the host over mTLS-secured gRPC defined in protobuf (`hashicorp/go-plugin`). |
| **Agile Authoring** | Repository setup scripts and CI/CD pipeline templates that run Trestle in a GitOps workflow. | Runs inside the adopter's CI/CD system and inherits its permissions and secrets handling. |
| **Agentic Agile Authoring and Trestle MCP** | Agent skills and an MCP server that expose Trestle operations to a coding agent running in the user's IDE. | The agent runs in the user's environment; the human reviews and approves changes. The MCP server is started locally by the client. |
| **Git infrastructure** | The Git hosting service, repositories, branch protections, and access controls holding OSCAL inputs and outputs. | Owned and secured by the adopter. Provides auditability and review for compliance artifacts. |
| **CI/CD infrastructure** | The pipelines that install and run the tools, and that deliver generated policies. | Owned by the adopter; secrets and least-privilege execution are the adopter's responsibility. |
| **Policy engines and clusters** | External systems (for example Kubernetes clusters running Kyverno) that enforce policies and produce results. | Outside the project. C2P exchanges policies and results with them through their native APIs. |

### Actions

1. **Author:** A compliance author edits OSCAL content, or Markdown and DrawIO representations, in a Git branch, optionally with agent assistance. Trestle assembles the content back into OSCAL.
2. **Validate:** Trestle validates documents against the OSCAL schema and project semantic checks locally and in CI. Imports of remote content are checked by the fetch protections.
3. **Review and merge:** Changes are submitted as pull requests, reviewed under branch protection rules, and merged, which produces an auditable history.
4. **Transform:** C2P reads the approved component definition and, through a plugin, generates native policies for the selected engine. Generated policies are committed or delivered by the adopter's GitOps or pipeline tooling.
5. **Enforce and collect:** The policy engine enforces or audits policies in the cluster. C2P collects the engine's native results through the plugin.
6. **Report:** C2P produces OSCAL assessment results and a control-level posture, which are stored in Git and consumed by Trestle and by auditors.

### Goals

* Exchanged OSCAL content is validated against the OSCAL schema and semantic checks, so that malformed or inconsistent documents are not silently propagated between components.
* Compliance artifacts are managed with Git so that every change is attributable, reviewable, and reversible.
* Remote content fetching does not allow an attacker to reach internal network resources, cloud metadata endpoints, or write outside the intended workspace.
* Policy engine integrations are isolated behind plugin boundaries, which limits the effect of a faulty or compromised plugin.
* Released artifacts have verifiable provenance and a supply chain that follows OpenSSF practices.

### Non-goals

* **Not a certification authority:** OSCAL Compass does not issue compliance attestations or certify any organization.
* **Not a vulnerability scanner:** The project does not perform active security assessment of documented systems.
* **No enterprise support service:** There are no guaranteed response times or commercial support offerings.
* **No legacy format support:** Proprietary or legacy compliance document formats are out of scope.
* **Not a defense against a compromised user environment:** The tools do not protect against compromised Git credentials, a compromised CI/CD system, or a compromised policy engine or cluster, which belong to the adopter's own security posture.
* **Not runtime hardening:** The project does not harden the clusters or hosts on which its tools run.

## Self-assessment use

This self-assessment was created by the OSCAL Compass team to perform an internal analysis of the project's security. It is not intended to provide a security audit of OSCAL Compass, or function as an independent assessment or attestation of OSCAL Compass's security health.

This document provides OSCAL Compass users with an initial understanding of the project's security, where to find existing security documentation, the project's plans for security, and a general overview of its security practices, both for development of OSCAL Compass and for the security of OSCAL Compass.

This document provides the CNCF TAG Security with an initial understanding of OSCAL Compass to assist in a joint assessment, which is necessary for projects under incubation. Together, this document and the joint assessment serve as a cornerstone for if and when OSCAL Compass seeks graduation and prepares for a security audit.

## Security functions and features

* **Critical:**
  * **Data contract validation:** OSCAL Compass components communicate through the exchange of OSCAL content. Trestle and the OSCAL SDKs enforce schema integrity and semantic validation on exchanged documents. Without it, malformed or inconsistent documents could propagate and produce unreliable outputs.
  * **Remote fetch protections (Trestle):** A two-tier SSRF defense blocks loopback, link-local, and cloud metadata addresses (for example `169.254.169.254`, `metadata.google.internal`) unconditionally. Remote objects fetched over `https://` or `sftp://` are streamed to disk and rejected above a size limit, and a document cannot cause Trestle to read local files outside the workspace unless the user names the file directly. See the [Trestle security documentation](https://github.com/oscal-compass/compliance-trestle/blob/main/SECURITY.md).
  * **Plugin isolation (C2P Go):** Each plugin runs as an independent process, communicating with the host through mTLS-secured gRPC and an enforced protobuf API contract. This limits the effect of a crashing or compromised plugin.
  * **Git-based auditability:** The projects are designed around GitOps, so provenance and review of inputs and outputs rely on Git.
* **Security Relevant:**
  * **Plugin selection and configuration:** Users enable only the policy engine plugins they need, which reduces attack surface.
  * **Git repository configuration:** Branch protection, required reviews, code owners, and commit signing configured by the adopter protect the integrity of sourced artifacts.
  * **CI/CD configuration:** Secret handling and least-privilege execution for pipeline steps are critical to secure deployments. Adopters set these in their own pipelines.
  * **Remote fetch configuration (Trestle):** Private (RFC 1918) address ranges are allowed by default, with a warning logged, to support private Git hosts. Setting `TRESTLE_BLOCK_PRIVATE_IPS=true` blocks them, a domain allowlist can restrict fetching to named domains, and `TRESTLE_MAX_REMOTE_FETCH_BYTES` lowers the maximum remote object size (default 1 GiB).
  * **Version pinning:** Adopters can pin tool versions and the OSCAL schema version, so that upgrades are deliberate.

## Project compliance

* The project implements and aligns with the NIST OSCAL standard. Each Trestle release supports a single OSCAL schema version (currently 1.2.1).
* The project does not claim conformance with security standards such as `PCI-DSS`, ISO 27001, or SOC 2, and does not certify others.
* Trestle documents its practices against the OpenSSF Best Practices criteria and the OpenSSF Open Source Project Security Baseline (for example the Dependency Management Policy references `OSPS-DO-06.01` and the Code Review Policy references `OSPS-GV-03.02`).
* The project follows the CNCF allowed third-party license policy for dependencies.

## Secure development practices

* **Development Pipeline:**
  * **Source control and review:** All contributions are pull requests; direct commits to the default branch are disallowed. Every pull request requires approval by at least one maintainer, and Trestle requires two approvals including a designated code owner ([code review policy](https://github.com/oscal-compass/compliance-trestle/blob/main/docs/code-review-policy.md)).
  * **Sign-off and licensing:** The Developer Certificate of Origin is required on all repositories and enforced by a bot; every source file carries an Apache 2.0 license header ([CONTRIBUTING.md](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md)).
  * **Merge rules:** Squash merges into `develop`, merge commits from `develop` into `main`, and squash merges for hotfixes.
  * **Automated testing and analysis (Trestle):** Unit and integration tests with a 96% coverage gate, SonarCloud quality gate, CodeQL analysis, fuzz testing, workflow linting (`actionlint`), pre-commit hooks, and conventional-commit and sign-off verification.
  * **Supply chain (Trestle):** Pinned GitHub Actions, Dependabot for GitHub Actions, a written [dependency policy](https://github.com/oscal-compass/compliance-trestle/blob/main/DEPENDENCY_POLICY.md) covering selection, license, vulnerability monitoring, and removal, OpenSSF Scorecard analysis on a schedule, and releases published to PyPI from GitHub Actions with SLSA build provenance attestations.
  * **Other repositories:** `compliance-to-policy`, `compliance-trestle-mcp`, and `agentic-agile-authoring` use pre-commit hooks and secret scanning baselines (`detect-secrets`) and run validation in GitHub Actions. <!-- TODO(maintainers): bring the other core repositories to the same level as Trestle (coverage and static analysis gates, CodeQL, Scorecard, Dependabot) or document the gap and plan -->
  * **Organization controls:** Organization-wide two-factor authentication and branch protections ([incubation application](./incubation-application-wip.md)). <!-- TODO(maintainers): confirm these settings and describe commit signing and tag protection requirements -->
* **Communication Channels:**
  * **Internal:** Oversight Committee mailing list `oscal-compass-oversight@googlegroups.com` and private maintainer discussions as needed. <!-- TODO(maintainers): confirm whether a private maintainer Slack or channel exists -->
  * **Inbound:** GitHub Issues and Discussions in each repository, the [CNCF Slack channel #oscal-compass-trestle-agileauthoring-c2p](https://cloud-native.slack.com/archives/C06F3PEPNBW), the [oscal-compass@googlegroups.com](https://groups.google.com/g/oscal-compass) mailing list, and the public community calls. Security reports go through the private channels described below.
  * **Outbound:** GitHub Releases and changelogs, GitHub Security Advisories, the project website <https://oscal-compass.dev>, the YouTube channel, and Slack and mailing list announcements.
* **Ecosystem:** OSCAL Compass applies compliance-as-code to the cloud native ecosystem. It integrates with Kubernetes through policy engines such as Kyverno, Kubernetes ValidatingAdmissionPolicy, and Open Cluster Management (OPA/Gatekeeper is on the roadmap), collects evidence with Auditree, and runs in CI/CD and GitOps workflows. It implements the NIST OSCAL standard, so artifacts are portable across OSCAL tooling. See the [root self-assessment](../../SELF_ASSESSMENT.md#ecosystem) and the [adopters list](https://github.com/oscal-compass/community/blob/main/ADOPTERS.md).

## Security issue resolution

* **Responsible Disclosures Process:** Vulnerabilities are reported privately, either through GitHub private vulnerability reporting on the affected repository (Security tab, Advisories, Report a vulnerability) or by email to `oscal-compass-oversight@googlegroups.com` naming the impacted projects ([SECURITY.md](https://github.com/oscal-compass/community/blob/main/SECURITY.md)). Reporters are asked to include affected versions, reproduction steps, consequences, a suggested severity, and logs or screenshots. The organization-level `SECURITY.md` and each repository's `SECURITY.md` point to the same policy.
* **Vulnerability Response Process:** The Oversight Committee oversees resolution and disclosure of security issues ([GOVERNANCE.md](https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md#oscal-compass-oversight-committee)), and the maintainers of the affected project triage and fix reports using GitHub repository security advisories. Fixes are applied to the main line and may be backported to one prior minor release depending on severity and feasibility. <!-- TODO(maintainers): the policy does not define acknowledgement or fix time targets or a named security response team (a Security Team is anticipated in MEMBERSHIP.md). Define target response times and the triage roster, or state that they are best effort -->
* **Incident Response:**
  1. **Triage:** A maintainer acknowledges the report, reproduces it, and assesses severity (CVSS) and affected versions in a private GitHub advisory.
  2. **Confirmation:** The advisory is confirmed or closed with an explanation to the reporter.
  3. **Fix:** A patch is developed in a private fork or branch, reviewed, and tested.
  4. **Release and notification:** A patched version is released, and a public GitHub security advisory (with a CVE where applicable) is published and referenced from the release notes.
  5. **Follow-up:** Related code is reviewed for the same weakness. The advisories below show that incomplete fixes have been found and re-fixed through this process.

## Appendix

* **Known Issues Over Time:** The project has published the following advisories, all for `compliance-trestle`. They were found through external reports and review of the remote fetch and templating features; no advisories were found for the other repositories at the time of writing. <!-- TODO(maintainers): confirm there are no advisories for the other repositories, and add the fixed version for each entry -->

  | Advisory | CVE | Severity | Published | Summary |
  | :--- | :--- | :--- | :--- | :--- |
  | [`GHSA-gg2g-p7xc-qqmm`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-gg2g-p7xc-qqmm) | CVE-2026-46439 | High | 2026-05-27 | Remote code execution through recursive server-side template injection |
  | [`GHSA-4q5v-7g7x-j79w`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-4q5v-7g7x-j79w) | CVE-2026-46345 | High | 2026-05-27 | Arbitrary file write through path traversal in Jinja template handling |
  | [`GHSA-g3vg-vx23-3858`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-g3vg-vx23-3858) | CVE-2026-45725 | High | 2026-05-27 | Arbitrary file write through cache path traversal in remote fetching |
  | [`GHSA-mj4x-vf5c-5xg8`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-mj4x-vf5c-5xg8) | CVE-2026-45774 | Medium | 2026-05-27 | Arbitrary file read through `trestle://` URI and relative path traversal in profile import |
  | [`GHSA-w76h-q7c6-jpjp`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-w76h-q7c6-jpjp) | CVE-2026-46380 | Medium | 2026-05-27 | Server-side request forgery (CWE-918) |
  | [`GHSA-jw39-3688-r4rx`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-jw39-3688-r4rx) | CVE-2026-54757 | High | 2026-08-04 | Server-side template injection through recursive re-evaluation of untrusted data |
  | [`GHSA-mr95-65j8-9mxp`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-mr95-65j8-9mxp) | CVE-2026-57170 | High | 2026-08-04 | Incomplete fix of CVE-2026-46439 (template injection through include re-parse) |
  | [`GHSA-r4vp-3vw6-r2x5`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-r4vp-3vw6-r2x5) | CVE-2026-57171 | High | 2026-08-04 | Incomplete fix of CVE-2026-46345 (path traversal arbitrary file write) |
  | [`GHSA-h47f-gmjp-m7rr`](https://github.com/oscal-compass/compliance-trestle/security/advisories/GHSA-h47f-gmjp-m7rr) | CVE-2026-52776 | High | 2026-08-04 | SSRF allowlist bypass through IPv4-mapped IPv6 and `0.0.0.0` |

  The remote-fetch SSRF protections, path handling, and template handling were strengthened as a result, and the two follow-up advisories show that earlier fixes were re-examined. <!-- TODO(maintainers): add a short lessons-learned summary, and any fuzzing or review work added in response -->
* **OpenSSF Best Practices:** `compliance-trestle` holds the OpenSSF Best Practices [Silver badge](https://www.bestpractices.dev/projects/9408) (passing and silver criteria met, gold in progress), and its OpenSSF Scorecard score was 9 out of 10 on 2026-12-08 ([Scorecard report](https://scorecard.dev/viewer/?uri=github.com/oscal-compass/compliance-trestle)). The [roadmap](https://github.com/oscal-compass/community/blob/main/ROADMAP.md) commits the project to Silver compliance across repositories. <!-- TODO(maintainers): register the other core repositories (compliance-to-policy, compliance-to-policy-go, compliance-trestle-agile-authoring) with OpenSSF Best Practices and record their badge status here -->
* **Case Studies:** <!-- TODO(maintainers): add 2 to 3 real-world adoption scenarios with the adopters' agreement, drawing on the adopter interviews tracked in community#191 and on the public adopters list: AWS, Government Technology Agency of Singapore, IBM, OWASP GovOps Working Group, Red Hat, sbomify, Sunstone Secure -->
* **Related Projects / Vendors:** OSCAL Compass is complementary to, rather than a replacement for, the policy engines it integrates with (Kyverno, Open Cluster Management, Kubernetes ValidatingAdmissionPolicy, Auditree): it generates their policies from OSCAL and reports their results as OSCAL. It differs from general GRC platforms and from other OSCAL tools by being Git-native, CLI and CI/CD driven, vendor-neutral, and built around the OSCAL standard. <!-- TODO(maintainers): add specific comparisons users have asked about, for example OpenControl, Compliance-as-Code (ComplianceAsCode/content), oscal-js and other OSCAL SDKs, and commercial GRC offerings -->
