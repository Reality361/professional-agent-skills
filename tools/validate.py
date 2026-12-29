"""Validate PAS skill metadata, resource paths, and evaluation coverage."""
import argparse
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
INLINE_LINK = re.compile(r"\]\((?:<([^>]+)>|([^)\s]+))\)")
DEFINITION = re.compile(r"^ {0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+(.+?)\s*#*\s*$")
CASE_TYPES = {"activate", "avoid", "ambiguous", "overlap"}


def markdown_lines(content):
    opener = None
    for number, line in enumerate(content.splitlines(), 1):
        fence = FENCE.match(line)
        if fence:
            marker, info = fence.groups()
            if opener is None:
                opener = marker
            elif marker.startswith(opener) and not info.strip():
                opener = None
        elif opener is None:
            yield number, line


def anchors(content):
    seen = set()
    for _, line in markdown_lines(content):
        heading = HEADING.match(line)
        if heading:
            base = re.sub(r"[^\w -]", "", heading[1].lower()).replace(" ", "-")
            slug = base
            index = 1
            while slug in seen:
                slug = f"{base}-{index}"
                index += 1
            seen.add(slug)
    return seen


def check_links(source, content, boundary, issues):
    for number, line in markdown_lines(content):
        # Inline code can contain snippets with bracket or parenthesis syntax.
        line = re.sub(r"(?P<ticks>`+).*?(?P=ticks)", "", line)
        for match in [*INLINE_LINK.finditer(line), *DEFINITION.finditer(line)]:
            destination = match[1] or match[2]
            try:
                url = urlsplit(destination)
                if (url.scheme in {"https", "http"} and url.netloc) or url.scheme == "mailto":
                    continue
                relative = unquote(url.path)
                if url.scheme or url.netloc or relative.startswith("/") or "\\" in relative:
                    raise ValueError("expected a relative project link")
                target = (source.parent / relative).resolve() if relative else source
                if not target.is_relative_to(boundary):
                    raise ValueError("target is outside its distribution boundary")
                if not target.exists():
                    raise ValueError("target does not exist")
                if url.fragment and target.suffix.lower() == ".md":
                    if unquote(url.fragment) not in anchors(target.read_text(encoding="utf-8")):
                        raise ValueError("heading fragment does not exist")
            except (OSError, ValueError, RuntimeError) as exc:
                issues.append(f"{source}:{number}: {destination}: {exc}")


def check_metadata(entry, content, names, issues):
    lines = content.splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        issues.append(f"{entry}: missing YAML frontmatter")
        return
    end = lines.index("---", 1)
    raw = "\n".join(lines[1:end])
    try:
        node = yaml.compose(raw, Loader=yaml.SafeLoader)
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        issues.append(f"{entry}: invalid YAML ({type(exc).__name__})")
        return
    if not isinstance(data, dict) or not isinstance(node, yaml.MappingNode):
        issues.append(f"{entry}: frontmatter must be a mapping")
        return
    if len(node.value) != len(data):
        issues.append(f"{entry}: duplicate or merged frontmatter keys")
    if set(data) - FIELDS:
        issues.append(f"{entry}: unsupported frontmatter keys")
    name = data.get("name")
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        issues.append(f"{entry}: invalid skill name")
    else:
        if name in names:
            issues.append(f"{entry}: duplicate skill name {name}")
        names.add(name)
        if name != entry.parent.name:
            issues.append(f"{entry}: name must match its directory")
    for key, maximum in (("description", 1024), ("compatibility", 500)):
        if key != "description" and key not in data:
            continue
        value = data.get(key)
        if not isinstance(value, str) or not value.strip() or len(value) > maximum:
            issues.append(f"{entry}: {key} must be a nonempty string up to {maximum} characters")
    for key in ("license", "allowed-tools"):
        if key in data and (not isinstance(data[key], str) or not data[key].strip()):
            issues.append(f"{entry}: {key} must be a nonempty string")
    if "metadata" in data:
        metadata = data["metadata"]
        if not isinstance(metadata, dict) or not all(
            isinstance(k, str) and isinstance(v, str) for k, v in metadata.items()
        ):
            issues.append(f"{entry}: metadata must map strings to strings")
    if not any(line.strip() for line in lines[end + 1:]):
        issues.append(f"{entry}: empty instruction body")


def check_cases(root, names, issues):
    path = root / "evaluations" / "cases" / "v0.1.0.json"
    try:
        if not path.resolve().is_relative_to(root) or path.is_symlink():
            raise ValueError("invalid evaluation file location")
        cases = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(cases, list):
            raise ValueError("expected list of cases")
    except (OSError, ValueError) as exc:
        issues.append(f"{path}: {exc}")
        return
    covered = set()
    for case in cases:
        if not isinstance(case, dict):
            issues.append(f"{path}: case must be an object")
            continue
        name = case.get("skill")
        if not isinstance(name, str) or name not in names:
            issues.append(f"{path}: unknown skill {name!r}")
            continue
        activation = case.get("activation")
        outcome = case.get("outcome")
        if name in covered:
            issues.append(f"{path}: duplicate evaluation case for {name}")
        covered.add(name)
        if not isinstance(activation, dict) or set(activation) != CASE_TYPES or not all(
            isinstance(prompt, str) and prompt.strip() for prompt in activation.values()
        ):
            issues.append(f"{path}: invalid activation prompts for {name}")
        if not isinstance(outcome, dict) or not all(
            isinstance(outcome.get(key), str) and outcome[key].strip()
            for key in ("task", "fixture")
        ):
            issues.append(f"{path}: missing outcome task or fixture for {name}")
            continue
        checks = outcome.get("pass")
        if not isinstance(checks, list) or not checks or not all(
            isinstance(check, str) and check.strip() for check in checks
        ):
            issues.append(f"{path}: missing outcome checks for {name}")
    for name in sorted(names - covered):
        issues.append(f"{path}: no evaluation case for {name}")


def validate(root):
    issues = []
    skills = root / "skills"
    if not skills.is_dir() or skills.is_symlink() or not skills.resolve().is_relative_to(root):
        return ["missing or invalid skills directory"]
    names = set()
    for folder in sorted(skills.iterdir()):
        if not folder.is_dir() or folder.is_symlink() or folder.resolve() != folder:
            issues.append(f"{folder}: expected a real skill directory")
            continue
        entry = folder / "SKILL.md"
        if not entry.is_file() or entry.is_symlink():
            issues.append(f"{entry}: missing regular SKILL.md")
        for resource in sorted(folder.rglob("*")):
            if (
                resource.is_symlink()
                or not resource.resolve().is_relative_to(folder)
                or (resource.is_file() and resource.stat().st_size == 0)
                or (resource.is_dir() and not any(resource.iterdir()))
            ):
                issues.append(f"{resource}: linked, external, or empty resource")
                continue
            if resource.is_file() and resource.suffix.lower() == ".md":
                content = resource.read_text(encoding="utf-8")
                if resource == entry:
                    check_metadata(entry, content, names, issues)
                check_links(resource, content, folder, issues)
    if not names:
        issues.append("no valid skills")
    if (root / "evaluations").is_dir():
        check_cases(root, names, issues)
    else:
        issues.append("missing evaluations directory")
    for doc in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob("evaluations/**/*.md")]:
        if doc.resolve().is_relative_to(root) and not doc.is_symlink():
            check_links(doc, doc.read_text(encoding="utf-8"), root, issues)
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        issues = validate(args.root.resolve())
    except (OSError, UnicodeError, ValueError, RuntimeError) as exc:
        print(f"Unable to validate: {exc}", file=sys.stderr)
        return 2
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print("PAS structure, local references, and evaluation coverage passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
