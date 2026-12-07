# Security Self-Assessment – OSCAL Compass

## Metadata

| Field | Value |
| :--- | :--- |
| **Assessment Stage** | Incomplete (Draft) |
| **Software** | https://github.com/oscal-compass |
| **Security Provider** | Yes (Compliance & Policy-as-Code tooling) |
| **Languages** | Python, Go |
| **SBOM** | <!-- Link to generated SBOMs / release artifacts --> |

## Security Links

| Document | URL |
| :--- | :--- |
| Security Policy | https://github.com/oscal-compass/.github/blob/main/SECURITY.md |
| Security Insights | https://github.com/oscal-compass/community/blob/main/security-insights.yml |
| Governance | https://github.com/oscal-compass/community/blob/main/GOVERNANCE.md |

## Overview
<!-- 1–2 sentences describing OSCAL Compass and its security/compliance purpose -->

### Background
<!-- Context on NIST OSCAL, compliance-as-code, and policy-to-compliance translation -->

### Actors
<!-- Describe isolated components/actors (e.g., CLI users, CI/CD pipelines, Git repositories, Policy Engines / Kubernetes clusters) and trust boundaries -->

### Actions
<!-- Step-by-step flow of how OSCAL artifacts are authored, validated, transformed, and enforced -->

### Goals
<!-- Intended security and integrity guarantees (e.g., schema validation, Git-based auditability, provenance) -->

### Non-goals
<!-- Out-of-scope threats (e.g., runtime kernel hardening of underlying clusters, securing compromised user Git credentials) -->

## Self-assessment use
This self-assessment was created by the OSCAL Compass team to perform an internal analysis of the project's security. It is not intended to provide a security audit of OSCAL Compass, or function as an independent assessment or attestation of OSCAL Compass's security health.

## Security functions and features
* **Critical:** <!-- Non-configurable security design elements (e.g., OSCAL schema enforcement, input validation) -->
* **Security Relevant:** <!-- Configurable security controls (e.g., Git commit signing, RBAC for C2P operators, CI secret handling) -->

## Project compliance
* <!-- Note NIST OSCAL standards alignment and any relevant compliance frameworks -->

## Secure development practices
* **Development Pipeline:** <!-- DCO sign-offs, branch protection, required PR reviews, CI/CD testing, dependency scanning (Dependabot/Renovate), OpenSSF Scorecard -->
* **Communication Channels:**
  * **Internal:** <!-- Maintainer Slack / private channels -->
  * **Inbound:** <!-- GitHub Issues, CNCF Slack #oscal-compass -->
  * **Outbound:** <!-- GitHub Releases, CNCF mailing list / Slack announcements -->
* **Ecosystem:** <!-- Integration with Kubernetes, OPA/Gatekeeper, Kyverno, NIST OSCAL tooling -->

## Security issue resolution
* **Responsible Disclosures Process:** <!-- Reference SECURITY.md and GitHub Private Vulnerability Reporting -->
* **Vulnerability Response Process:** <!-- Who triages reports, SLAs, advisory publication -->
* **Incident Response:** <!-- Triage, confirmation, patch release, and user notification steps -->

## Appendix
* **Known Issues Over Time:** <!-- Summary of past CVEs or note that none have been reported to date -->
* **OpenSSF Best Practices:** <!-- Link to OpenSSF Best Practices badge and current completion status -->
* **Case Studies:** <!-- 2–3 real-world adoption scenarios -->
* **Related Projects / Vendors:** <!-- Comparison with related compliance/policy projects -->
