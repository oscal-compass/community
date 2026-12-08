# General Technical Review - OSCAL Compass / Incubation

- **Project:** OSCAL Compass
- **Project Version:** compliance-trestle v5.2.2, compliance-to-policy v1.0.0, compliance-to-policy-go v2.0.0-rc.1
- **Website:** <https://oscal-compass.dev>
- **Date Updated:** 2026-12-08
- **Template Version:** v1.0.1
- **Description:** OSCAL Compass is a set of tools for the creation, validation, and governance of compliance artifacts as code. It uses NIST's OSCAL (Open Security Controls Assessment Language) as the interchange format between people and tools, and bridges compliance-as-code to policy-as-code engines.

This review covers Day 0 (Sandbox) and Day 1 (Incubation) questions. Day 2 questions apply to graduation and are not part of this application.
Links to project documentation point to released versions where practical.

## Day 0 - Planning Phase

### Scope

* **Vision and goals:** Drive adoption of the OSCAL standard using Trestle, Agile Authoring, and C2P for end-to-end compliance automation; develop use cases for automating compliance processes and the tooling they need; and influence the OSCAL standard from those use cases. See the [community README](https://github.com/oscal-compass/community/blob/main/README.md#community-goals).
* **Primary use cases:**
  * Author, validate, split, merge, and assemble OSCAL documents (catalogs, profiles, component definitions, SSPs, assessment results) in a Git workspace with `compliance-trestle`.
  * Collaborate on compliance content through a GitOps and CI/CD workflow with Agile Authoring, and with AI-assisted authoring (human-in-the-loop) with Agentic Agile Authoring and the Trestle MCP server.
  * Translate OSCAL component definitions into native policies for policy engines (Kyverno, Kubernetes ValidatingAdmissionPolicy, Open Cluster Management, Auditree), and translate the engines' results back into OSCAL assessment results, with `compliance-to-policy` (C2P).
* **Out of scope:** Enterprise support services, acting as a certification authority, built-in vulnerability scanning, and legacy or proprietary compliance formats. See the [roadmap non-goals](https://github.com/oscal-compass/community/blob/main/ROADMAP.md#non-goals).
* **Roadmap process:** The community [ROADMAP.md](https://github.com/oscal-compass/community/blob/main/ROADMAP.md) sets annual goals. Trestle publishes a [public roadmap board](https://github.com/orgs/oscal-compass/projects/2). Large initiatives are tracked as epics that are designed in public, broken into issues, and delivered in 12-week iterations with monthly releases. Cross-project design changes go through the [proposal process](https://github.com/oscal-compass/community/blob/main/proposals/README.md). Roadmap items are owned by maintainers according to the [contributor ladder](https://github.com/oscal-compass/community/blob/main/MEMBERSHIP.md).
* **Target personas:** Compliance engineers and GRC practitioners (authoring), platform and DevSecOps engineers (pipelines and policy deployment), auditors (reviewing machine-readable evidence), and tool developers building on the OSCAL SDKs.
* **Target organizations:** Organizations in regulated industries (finance, life sciences, government) running cloud-native workloads. Public [adopters](https://github.com/oscal-compass/community/blob/main/ADOPTERS.md) include AWS, the Government Technology Agency of Singapore, IBM, the OWASP GovOps Working Group, Red Hat, sbomify, and Sunstone Secure.
* **End-user research:** No formal end-user research report has been published. Adopter interviews are in progress in [community#191](https://github.com/oscal-compass/community/issues/191).

### Usability

* **Interaction:** Users interact with the project through the `trestle` command line, a Python API, Git and CI/CD pipelines (Agile Authoring), and coding agents through MCP (Trestle MCP, Agentic Agile Authoring). C2P runs as a command-line tool, a Python library, or a Go program in a pipeline or controller.
* **UX and UI:** There is no graphical UI. Human-editable representations are Markdown and DrawIO documents generated from OSCAL and assembled back into OSCAL. Documentation, a quick start, and tutorials are at the [Trestle documentation site](https://oscal-compass.github.io/compliance-trestle/latest/).
* **Integration in production:** Trestle runs in CI/CD against compliance artifacts in Git. C2P generates policies for engines in the CNCF ecosystem, which are delivered to clusters by GitOps sync or a pipeline step, and collects the engines' native reports (for example Kyverno `PolicyReport` resources) to produce OSCAL assessment results.

### Design

* **Design principles:** Compliance content is code: stored in Git, reviewed through pull requests, validated by schema and semantic checks, and exchanged as OSCAL. Each project takes an opinionated approach to the OSCAL standard and exposes a plugin mechanism where integration with external tools is needed. Trestle and C2P are decoupled and communicate only through OSCAL documents.
* **Architecture:** See the [Trestle architecture document](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/architecture.md) and the C2P [architecture overview](https://github.com/oscal-compass/compliance-to-policy/blob/v1.0.0/README.md). There is no environment-specific architecture: the same tools run on a developer workstation, in CI, and in production pipelines.
* **Service dependencies in the cluster:** Trestle has none; it is not deployed to a cluster. C2P depends on the policy engine the user selects (for example Kyverno or Open Cluster Management) being installed in the target cluster.
* **Identity and access management:** The tools do not implement their own identity system. Access control is inherited from Git hosting (branch protection, CODEOWNERS, required reviews) and from the user's cluster RBAC when C2P reads engine results. The C2P Go plugin framework runs each plugin in a separate process and authenticates the connection with mTLS.
* **Sovereignty:** The tools run entirely in the user's own environment, and content stays in the user's Git repositories. No telemetry is collected.
* **Compliance requirements addressed:** The project helps users meet requirements of frameworks that are published in OSCAL (for example NIST SP 800-53 and FedRAMP). The project itself does not certify compliance.
* **High availability:** Not applicable to Trestle, which is a command-line tool and library. For C2P, availability is determined by the user's pipeline or controller deployment. State is held in Git.
* **Resource requirements:** The tools are lightweight command-line and library workloads. No formal CPU, memory, or network benchmarks have been published. <!-- TODO(maintainers): add measured figures for large catalogs (for example NIST SP 800-53) if available -->
* **Storage:** No persistent storage beyond the Git working tree. Trestle keeps a local workspace of OSCAL files and an optional local cache of remotely fetched content.
* **API design:**
  * **Topology and conventions:** Trestle's public interfaces are the `trestle` CLI and the Python API (`trestle.core.repository` and the generated OSCAL object model). C2P exposes a Python library and CLI, and a plugin interface for policy engines (Python plugins, and Go plugins using gRPC defined in protobuf).
  * **Defaults and configuration:** Defaults work for a minimal workspace after `trestle init`. Policy engines are selected and configured through C2P plugin configuration.
  * **New or changed API types:** The project does not add Kubernetes API types to a cluster. C2P emits the policy resources of the selected engine (for example Kyverno `ClusterPolicy`) and reads that engine's report resources.
  * **Kubernetes API compatibility:** C2P uses the engines' own resource APIs. Compatibility with new engine versions is handled through plugins (for example separate plugins for Kyverno `kyverno.io/v1 ClusterPolicy` and its CEL-based `policies.kyverno.io/v1` replacement).
  * **Versioning:** All projects use [Semantic Versioning](https://semver.org/). Each Trestle release supports one version of the OSCAL schema (currently OSCAL 1.2.1). See [known limitations](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/known_limitations.md). Breaking changes are made in major releases and documented in [upgrading](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/upgrading.md).
* **Release process:** Trestle publishes monthly feature releases and on-demand bug and security fixes, from a `develop` branch squash-merged and then merged to `main`, with changelog and conventional-commit enforcement. Releases are published to PyPI from GitHub Actions with SLSA build provenance. See the [Trestle roadmap](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/ROADMAP.md) and [merge rules](https://github.com/oscal-compass/community/blob/main/CONTRIBUTING.md#merge-details-for-committers). Recent releases: Trestle v5.2.2 (2026-12-08), C2P v1.0.0 (2026-11-10), Trestle MCP v1.0.0 (2026-11-11), Agentic Agile Authoring v1.2.0 (2026-11-11).

### Installation

* **Install and initialize:** Trestle is installed with `pip install compliance-trestle` (Python 3.11 or later) and a workspace is created with `trestle init`. See the [installation guide](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/installation.md) and [quick start](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/quick-start.md). C2P is installed with pip from PyPI (`compliance-to-policy`), and the Trestle MCP server runs with `uvx`.
* **Validate the installation:** Run `trestle version`, then follow the quick start to import an OSCAL catalog and run `trestle validate`. C2P ships [end-to-end walkthrough and samples](https://github.com/oscal-compass/compliance-to-policy/blob/v1.0.0/docs/end-to-end/README.md) that run against a live Kubernetes cluster.

### Security

* **Security self-assessment:** [Security self-assessment](https://github.com/cncf/toc/blob/main/projects/oscal-compass/security-assessment/self-assessment.md).
* **Cloud Native Security Tenets:** In summary: schema and semantic validation are always enforced on exchanged OSCAL content (secure by default); C2P Go plugins are process-isolated; Trestle blocks remote content fetches to loopback, link-local, and cloud metadata addresses; and the supply chain is covered by pinned GitHub Actions, CodeQL, OpenSSF Scorecard, and SLSA provenance. The SSRF protections and their configuration are documented in the Trestle [security documentation](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/SECURITY.md).
* **Security hygiene:**
  * **Practices:** DCO sign-off, pull-request-only changes, mandatory review (two approvals including a code owner for Trestle, per its [code review policy](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/code-review-policy.md)), a 96% coverage gate, SonarCloud and CodeQL scanning, fuzzing, and a [dependency policy](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/DEPENDENCY_POLICY.md). Trestle holds an OpenSSF Best Practices badge ([project 9408](https://www.bestpractices.dev/projects/9408)).
  * **Feature risk evaluation:** Features that fetch or render untrusted content (remote import, templates, Markdown includes) are the highest-risk areas. They have been reviewed through coordinated disclosure; the resulting advisories are listed in the self-assessment appendix.
* **Cloud native threat modeling:**
  * **Least privilege:** Trestle needs only read and write access to its workspace and outbound network access when the user imports remote content. C2P needs read access to the policy engine's results and, to deploy policies, whatever the user's GitOps tooling grants. The project does not require elevated cluster privileges.
  * **Certificate rotation:** The project does not issue or manage certificates for users. C2P Go plugins communicate with the host over mTLS-secured gRPC through `hashicorp/go-plugin`. <!-- TODO(maintainers): confirm certificates are ephemeral per plugin process (go-plugin AutoMTLS) -->
  * **Supply chain:** Releases are built in GitHub Actions with pinned action versions, SLSA build provenance attestations, and PyPI publishing from the workflow. The project does not yet publish SBOMs with releases.

## Day 1 - Installation and Deployment Phase

### Project Installation and Configuration

* **Installation and configuration:** Trestle installs into a Python virtual environment with pip and is configured per workspace (a `.trestle` directory created by `trestle init`). Catalogs, profiles, component definitions, and mappings are ordinary OSCAL files in the workspace. In CI, install from PyPI in the pipeline job. C2P is installed from PyPI and configured with the component definition, plugin selection, and plugin settings. The Agile Authoring repository provides ready-to-use CI/CD pipeline configuration and repository setup scripts.

### Project Enablement and Rollback

* **Enable and disable in a live cluster:** Trestle is not deployed into a cluster, so enabling or disabling it involves no control plane or node changes. C2P generates policy resources for the user's chosen engine; they are enabled and disabled by applying or deleting those resources with the user's normal GitOps or `kubectl` workflow. No control plane or node downtime is required by the project itself.
* **Changes to default cluster behavior:** None from the project's own code. The generated policies change admission or audit behavior according to their content, and users choose audit or enforce mode.
* **Testing enablement and disablement:** The C2P end-to-end walkthrough applies generated policies to a live cluster and collects results. <!-- TODO(maintainers): confirm whether CI includes a live-cluster apply/delete test -->
* **Cleanup of resources:** The project creates no CRDs and no cluster resources of its own for Trestle. Policy resources generated by C2P are removed by deleting them with the same tooling that applied them.

### Rollout, Upgrade and Rollback Planning

* **Compatibility with Kubernetes and orchestration tools:** C2P tracks policy engine API changes through plugins and adds a plugin when an engine introduces a successor API. Trestle is independent of Kubernetes.
* **Rollback procedures:** Because artifacts and tool versions are pinned in Git and in pipeline configuration, rolling back is a revert of the pull request or a pin to the previous tool version (`pip install compliance-trestle==<version>`).
* **How a rollout or rollback can fail:** A Trestle upgrade can fail validation of existing content if the OSCAL schema version supported by the release has changed, or can fail on import if a major release has raised the minimum Python version (v5 raised it from 3.10 to 3.11). Neither affects already-running workloads. A bad generated policy can block or flag workloads in enforce mode; users can limit the impact by rolling out in audit mode first.
* **Metrics informing a rollback:** Validation failures in the pipeline, and policy report failure counts after a policy rollout.
* **Upgrade and rollback testing:** Upgrades are covered by the Trestle test suite and by the documented [upgrade guide](https://github.com/oscal-compass/compliance-trestle/blob/v5.2.2/docs/upgrading.md) for major versions. <!-- TODO(maintainers): describe any explicit upgrade->downgrade->upgrade testing, or state that it is not performed -->
* **Deprecations and removals:** Communicated through changelogs, release notes, the upgrade guide, and `Deprecated:` notices in code (for example the legacy `compliance-to-policy/go` module is marked deprecated in favor of `compliance-to-policy-go`).
* **Alpha and beta capabilities:** Pre-release versions are published as release candidates or alpha tags (for example `compliance-to-policy-go` v2.0.0-rc.1) and can be installed by pinning the version explicitly.
