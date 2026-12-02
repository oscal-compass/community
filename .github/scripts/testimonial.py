#!/usr/bin/env python3
"""Turn an "Add my testimonial" issue into a TESTIMONIALS.md entry and judge it.

Reads the GitHub issue event JSON, validates the submitted fields, renders a
Markdown entry, and inserts (or replaces) it in TESTIMONIALS.md.

Writes to --out-dir: result.txt ("pass" or "fail"), problems.md, title.txt, pr-body.md.
Always exits 0 when the event could be processed; the pass/fail verdict is in result.txt.
The issue content is untrusted: it is only ever read from the event file and written to files.
"""
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

MARKER = "<!-- Add new testimonials below this line"
PLACEHOLDER = "_No testimonials yet."

# Form headings, in template order, mapped to field keys.
HEADINGS = {
    "Your name": "name",
    "Your role": "role",
    "Organization or project": "organization",
    "Organization website (optional)": "url",
    "OSCAL Compass projects used": "projects",
    "Your testimonial": "testimonial",
    "Consent": "consent",
}
CONSENT_COUNT = 3
SINGLE_LINE = ("name", "role", "organization", "projects")
MAX_SINGLE_LINE = 100
MIN_WORDS, MAX_WORDS = 20, 200

BAD_CHARS = re.compile(r"[<>\[\]`]")
LINK = re.compile(r"https?://|www\.", re.I)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"\+?\d[\d\s().-]{8,}\d")
SECRET = re.compile(
    r"AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
    r"|\b(?:api[_-]?key|password|secret|token)\s*[:=]",
    re.I,
)


def parse_issue_body(body):
    """Return ({field: value}, [duplicate headings]) from an issue-form body."""
    body = body.replace("\r\n", "\n")
    alternatives = "|".join(re.escape(h) for h in HEADINGS)
    pattern = re.compile(
        rf"^### ({alternatives})[ \t]*\n(.*?)(?=^### (?:{alternatives})[ \t]*$|\Z)",
        re.S | re.M,
    )
    fields, duplicates = {}, []
    for match in pattern.finditer(body):
        key = HEADINGS[match.group(1)]
        value = match.group(2).strip()
        if value == "_No response_":
            value = ""
        if key in fields:
            duplicates.append(match.group(1))
        fields[key] = value
    return fields, duplicates


def judge(fields, duplicates):
    """Return a list of problems; an empty list means the testimonial passes."""
    problems = []
    if duplicates:
        problems.append("The form sections are duplicated or altered: " + ", ".join(sorted(set(duplicates))) + ".")

    for key in SINGLE_LINE:
        value = fields.get(key, "")
        label = next(h for h, k in HEADINGS.items() if k == key)
        if not value:
            problems.append(f'"{label}" is required.')
        elif len(value) > MAX_SINGLE_LINE or "\n" in value:
            problems.append(f'"{label}" must be a single line of at most {MAX_SINGLE_LINE} characters.')
        elif BAD_CHARS.search(value):
            problems.append(f'"{label}" must not contain < > [ ] or backticks.')
        elif LINK.search(value) or EMAIL.search(value):
            problems.append(f'"{label}" must not contain links or email addresses.')

    url = fields.get("url", "")
    if url:
        parsed = urlparse(url)
        if (
            parsed.scheme != "https"
            or "." not in (parsed.hostname or "")
            or len(url) > 200
            or re.search(r"[\s()<>\[\]`]", url)
        ):
            problems.append("The organization website must be a valid https:// link.")

    text = fields.get("testimonial", "")
    words = len(text.split())
    if not text:
        problems.append('"Your testimonial" is required.')
    else:
        if not MIN_WORDS <= words <= MAX_WORDS:
            problems.append(f"The testimonial has {words} words; it must have {MIN_WORDS} to {MAX_WORDS}.")
        if LINK.search(text):
            problems.append("The testimonial must not contain links.")
        if EMAIL.search(text) or PHONE.search(text):
            problems.append("The testimonial must not contain email addresses or phone numbers.")
        if SECRET.search(text):
            problems.append("The testimonial appears to contain a credential or secret.")

    consent = fields.get("consent", "")
    checked = len(re.findall(r"^- \[[xX]\]", consent, re.M))
    if checked < CONSENT_COUNT or re.search(r"^- \[ \]", consent, re.M):
        problems.append("All consent boxes must be checked.")
    return problems


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def render(fields, issue_number, date):
    def field(key):
        return escape(fields.get(key, "").strip()) or "(missing)"

    quote = "\n".join(
        "> " + escape(line).rstrip() if line.strip() else ">"
        for line in fields.get("testimonial", "").strip().splitlines()
    ) or "> (missing)"
    organization = field("organization")
    url = fields.get("url", "")
    if url and urlparse(url).scheme == "https" and not re.search(r"[\s()<>\[\]`]", url):
        organization_link = f"[{organization}]({url})"
    else:
        organization_link = organization
    return "\n".join(
        [
            f"<!-- testimonial:start {issue_number} -->",
            f"### {organization}",
            "",
            quote,
            "",
            f"— **{field('name')}**, {field('role')}, {organization_link}",
            "",
            f"- **OSCAL Compass projects used:** {field('projects')}",
            f"- **Date:** {date}",
            f"<!-- testimonial:end {issue_number} -->",
        ]
    )


def insert_entry(content, entry, issue_number):
    """Replace this issue's entry if present, else insert it directly below the marker."""
    existing = re.compile(
        rf"<!-- testimonial:start {issue_number} -->.*?<!-- testimonial:end {issue_number} -->",
        re.S,
    )
    if existing.search(content):
        return existing.sub(lambda _: entry, content)
    lines = [line for line in content.split("\n") if not line.startswith(PLACEHOLDER)]
    for index, line in enumerate(lines):
        if line.startswith(MARKER):
            lines[index + 1 : index + 1] = ["", entry]
            return "\n".join(lines)
    raise SystemExit(f"Insertion marker not found in testimonials file: {MARKER}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--event", required=True, help="GitHub event JSON (GITHUB_EVENT_PATH)")
    parser.add_argument("--file", required=True, help="TESTIMONIALS.md")
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    issue = json.loads(Path(args.event).read_text(encoding="utf-8"))["issue"]
    number = int(issue["number"])
    author = re.sub(r"[^A-Za-z0-9-]", "", issue["user"]["login"])
    date = issue["created_at"][:7]

    fields, duplicates = parse_issue_body(issue.get("body") or "")
    problems = judge(fields, duplicates)

    path = Path(args.file)
    path.write_text(
        insert_entry(path.read_text(encoding="utf-8"), render(fields, number, date), number),
        encoding="utf-8",
    )

    verdict = "pass" if not problems else "fail"
    body = [
        f"Adds the testimonial submitted in #{number} by @{author}.",
        "",
        f"## Automated review: {'PASSED' if not problems else 'FAILED'}",
        "",
    ]
    if problems:
        body += [f"- {p}" for p in problems]
        body += ["", f"The submitter can edit #{number}; this pull request updates automatically and is re-checked."]
    else:
        body += ["All automated checks passed (required fields, length, no links or personal data, consent given)."]
    body += [
        "",
        "## Reviewer",
        "",
        "The automated check does not judge tone or accuracy. Please read the entry, confirm it is appropriate, "
        "then approve and merge.",
        "",
        f"Closes #{number}",
    ]

    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "result.txt").write_text(verdict, encoding="utf-8")
    (out / "problems.md").write_text("".join(f"- {p}\n" for p in problems), encoding="utf-8")
    (out / "title.txt").write_text(f"Add testimonial from issue #{number}", encoding="utf-8")
    (out / "pr-body.md").write_text("\n".join(body) + "\n", encoding="utf-8")
    print(f"testimonial issue #{number}: {verdict}")
    for problem in problems:
        print(f"  - {problem}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
