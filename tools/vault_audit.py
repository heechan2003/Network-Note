#!/usr/bin/env python3
"""Read-only Obsidian vault audit and deterministic baseline reporting."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any, Iterable, Iterator
from urllib.parse import unquote, urlparse


SCHEMA_VERSION = 1
BASELINE_EXCEPTION_SCHEMA_VERSION = 1

CONTENT_ROOTS = {
    "OneNote",
    "Inbox",
    "Networking",
    "Cloud",
    "Cybersecurity",
    "Linux",
    "Automation",
    "Foundations",
    "Archive",
}
IGNORED_ROOTS = {".git", ".obsidian", ".trash", "tools", "reports"}
ASSET_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".svg",
    ".pdf",
    ".mp3",
    ".mp4",
    ".wav",
    ".mov",
}

ALLOWED_TYPES = {
    "concept",
    "reference",
    "procedure",
    "command",
    "moc",
    "lab",
    "troubleshooting",
}
ALLOWED_DOMAINS = {
    "networking",
    "cloud",
    "cybersecurity",
    "linux",
    "automation",
    "foundations",
}
ALLOWED_STATUSES = {"imported", "draft", "reviewed", "verified", "deprecated"}
ALLOWED_PROPERTIES = {
    "type",
    "domain",
    "status",
    "aliases",
    "sources",
    "last_verified",
}
REQUIRED_PROPERTIES = {"type", "domain", "status"}

EXTERNAL_SCHEMES = {"http", "https", "mailto", "data", "ftp", "onenote"}
EMAIL_RE = re.compile(
    r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b"
)
HIGH_CONFIDENCE_SECRET_PATTERNS = {
    "private key": re.compile(r"BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY"),
    "AWS access key": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b"),
}

CRITICAL_CATEGORIES = {
    "ambiguous_asset_link",
    "ambiguous_note_link",
    "case_collision",
    "duplicate_asset_content",
    "duplicate_note_content",
    "external_onenote_embed",
    "invalid_canvas",
    "orphan_asset",
    "secret_pattern",
    "unbalanced_code_fence",
    "unresolved_anchor",
    "unresolved_canvas_file",
    "unresolved_local_asset",
    "unresolved_note_link",
}


@dataclass(frozen=True, order=True)
class Issue:
    category: str
    path: str
    detail: str
    severity: str = "warning"

    @property
    def fingerprint(self) -> str:
        value = f"{self.category}\0{self.path}\0{self.detail}".encode("utf-8")
        return hashlib.sha256(value).hexdigest()[:20]

    def as_dict(self) -> dict[str, str]:
        return {
            "category": self.category,
            "path": self.path,
            "detail": self.detail,
            "severity": self.severity,
            "fingerprint": self.fingerprint,
        }


@dataclass(frozen=True)
class MarkdownLink:
    image: bool
    label: str
    target: str
    line: int


def relpath(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def is_ignored(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    return bool(relative.parts and relative.parts[0] in IGNORED_ROOTS)


def is_knowledge_note(path: Path, root: Path) -> bool:
    relative = path.relative_to(root)
    return (
        path.suffix.lower() == ".md"
        and bool(relative.parts)
        and relative.parts[0] in CONTENT_ROOTS
    )


def collect_files(root: Path) -> tuple[list[Path], list[Path], list[Path]]:
    notes: list[Path] = []
    assets: list[Path] = []
    canvases: list[Path] = []

    for path in root.rglob("*"):
        if not path.is_file() or is_ignored(path, root):
            continue
        suffix = path.suffix.lower()
        if is_knowledge_note(path, root):
            notes.append(path)
        elif suffix in ASSET_EXTENSIONS:
            assets.append(path)
        elif suffix == ".canvas":
            canvases.append(path)

    return sorted(notes), sorted(assets), sorted(canvases)


def mask_fenced_code(text: str) -> str:
    """Replace fenced blocks with spaces while preserving offsets and newlines."""

    output: list[str] = []
    active_char: str | None = None
    active_length = 0

    for line in text.splitlines(keepends=True):
        match = re.match(r"^\s*(?:[-*+]\s+)?(`{3,}|~{3,})", line)
        if active_char is None and match:
            marker = match.group(1)
            active_char = marker[0]
            active_length = len(marker)
            output.append("".join("\n" if char == "\n" else " " for char in line))
            continue

        if active_char is not None:
            if match:
                marker = match.group(1)
                if marker[0] == active_char and len(marker) >= active_length:
                    active_char = None
                    active_length = 0
            output.append("".join("\n" if char == "\n" else " " for char in line))
            continue

        output.append(line)

    return "".join(output)


def iter_markdown_links(text: str) -> Iterator[MarkdownLink]:
    """Parse inline Markdown links, including escaped and nested parentheses."""

    masked = mask_fenced_code(text)
    length = len(masked)
    index = 0

    while index < length:
        image = masked.startswith("![", index)
        if image:
            label_start = index + 2
        elif masked[index] == "[" and not masked.startswith("[[", index):
            label_start = index + 1
        else:
            index += 1
            continue

        cursor = label_start
        bracket_depth = 1
        label_end: int | None = None
        while cursor < length:
            char = masked[cursor]
            if char == "\\":
                cursor += 2
                continue
            if char == "[":
                bracket_depth += 1
            elif char == "]":
                bracket_depth -= 1
                if bracket_depth == 0:
                    label_end = cursor
                    break
            cursor += 1

        if label_end is None or label_end + 1 >= length:
            index += 1
            continue
        if masked[label_end + 1] != "(":
            index = label_end + 1
            continue

        target_start = label_end + 2
        cursor = target_start
        paren_depth = 1
        target_end: int | None = None
        while cursor < length:
            char = masked[cursor]
            if char == "\\":
                cursor += 2
                continue
            if char == "(":
                paren_depth += 1
            elif char == ")":
                paren_depth -= 1
                if paren_depth == 0:
                    target_end = cursor
                    break
            cursor += 1

        if target_end is None:
            index += 1
            continue

        line = text.count("\n", 0, index) + 1
        yield MarkdownLink(
            image=image,
            label=text[label_start:label_end],
            target=text[target_start:target_end],
            line=line,
        )
        index = target_end + 1


def iter_wikilinks(text: str) -> Iterator[tuple[bool, str, int]]:
    masked = mask_fenced_code(text)
    for match in re.finditer(r"(!?)\[\[([^\]]+)\]\]", masked):
        yield bool(match.group(1)), text[match.start(2) : match.end(2)], (
            text.count("\n", 0, match.start()) + 1
        )


def markdown_destination(raw: str) -> str:
    value = raw.strip()
    if value.startswith("<") and ">" in value:
        value = value[1 : value.index(">")]
    else:
        value = re.split(r"(?<!\\)\s+", value, maxsplit=1)[0]
    value = re.sub(r"\\([\\() ])", r"\1", value)
    return unquote(value)


def split_target(raw: str) -> tuple[str, str | None]:
    value = raw.split("|", 1)[0].strip()
    if "#" in value:
        path, anchor = value.split("#", 1)
        return unquote(path), unquote(anchor)
    return unquote(value), None


def is_external_target(target: str) -> bool:
    return urlparse(target).scheme.lower() in EXTERNAL_SCHEMES


def sensitive_email_count(text: str) -> int:
    count = 0
    generic_locals = {"admin", "name", "test", "user", "username"}
    for match in EMAIL_RE.finditer(text):
        local, domain = match.group(0).rsplit("@", 1)
        normalized_domain = domain.casefold()
        if normalized_domain in {"example.com", "example.net", "example.org"}:
            continue
        if normalized_domain.endswith(
            (".example.com", ".example.net", ".example.org")
        ):
            continue
        if local.casefold() in generic_locals:
            continue
        count += 1
    return count


def safe_candidate(root: Path, candidate: Path) -> Path | None:
    try:
        resolved_root = root.resolve()
        resolved = candidate.resolve(strict=False)
        resolved.relative_to(resolved_root)
        return resolved
    except (OSError, ValueError):
        return None


def resolve_asset(
    root: Path,
    source_note: Path,
    target: str,
    asset_paths: set[Path],
    assets_by_name: dict[str, list[Path]],
) -> tuple[str, Path | None]:
    target_path = Path(target.lstrip("/"))
    candidates: list[tuple[str, Path]] = []

    if not target.startswith("/"):
        candidates.append(("note_relative", source_note.parent / target_path))
    candidates.append(("vault_root", root / target_path))

    for mode, candidate in candidates:
        safe = safe_candidate(root, candidate)
        if safe is not None and safe in asset_paths:
            return mode, safe

    if "/" in target.replace("\\", "/"):
        return "missing", None

    matches = assets_by_name.get(target_path.name.casefold(), [])
    if len(matches) == 1:
        return "unique_basename", matches[0]
    if len(matches) > 1:
        return "ambiguous", None
    return "missing", None


def resolve_note(
    root: Path,
    source_note: Path,
    target: str,
    note_paths: set[Path],
    notes_by_stem: dict[str, list[Path]],
) -> tuple[str, Path | None]:
    if not target:
        return "current", source_note.resolve()

    target_path = Path(target.lstrip("/"))
    candidates: list[Path] = []
    if not target.startswith("/"):
        candidates.append(source_note.parent / target_path)
    candidates.append(root / target_path)

    expanded: list[Path] = []
    for candidate in candidates:
        expanded.append(candidate)
        if candidate.suffix.lower() != ".md":
            expanded.append(candidate.with_suffix(".md"))

    for candidate in expanded:
        safe = safe_candidate(root, candidate)
        if safe is not None and safe in note_paths:
            return "path", safe

    if "/" in target.replace("\\", "/"):
        return "missing", None

    matches = notes_by_stem.get(target_path.stem.casefold(), [])
    if len(matches) == 1:
        return "unique_basename", matches[0]
    if len(matches) > 1:
        return "ambiguous", None
    return "missing", None


def parse_frontmatter(text: str) -> tuple[dict[str, Any] | None, str | None]:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, None

    lines = text.splitlines()
    closing: int | None = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            closing = index
            break
    if closing is None:
        return None, "frontmatter has no closing delimiter"

    result: dict[str, Any] = {}
    current_list: str | None = None
    for line_number, line in enumerate(lines[1:closing], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue

        list_match = re.match(r"^\s+-\s*(.*)$", line)
        if list_match and current_list is not None:
            value = list_match.group(1).strip().strip("\"'")
            result[current_list].append(value)
            continue

        if line[:1].isspace() or ":" not in line:
            return None, f"unsupported frontmatter syntax on line {line_number}"

        key, raw_value = line.split(":", 1)
        key = key.strip()
        raw_value = raw_value.strip()
        current_list = None

        if not key:
            return None, f"empty frontmatter key on line {line_number}"
        if key in result:
            return None, f"duplicate frontmatter key {key!r}"

        if not raw_value:
            result[key] = []
            current_list = key
        elif raw_value.startswith("[") and raw_value.endswith("]"):
            body = raw_value[1:-1].strip()
            result[key] = (
                []
                if not body
                else [item.strip().strip("\"'") for item in body.split(",")]
            )
        else:
            result[key] = raw_value.strip("\"'")

    return result, None


def heading_data(text: str) -> list[tuple[int, str, int]]:
    masked = mask_fenced_code(text)
    result: list[tuple[int, str, int]] = []
    for line_number, line in enumerate(masked.splitlines(), start=1):
        match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line)
        if match:
            result.append((len(match.group(1)), match.group(2).strip(), line_number))
    return result


def heading_slug(value: str) -> str:
    value = value.strip().casefold()
    value = re.sub(r"[^\w\s-]", "", value)
    value = re.sub(r"\s+", "-", value)
    return re.sub(r"-+", "-", value).strip("-")


def anchor_exists(text: str, anchor: str) -> bool:
    if anchor.startswith("^"):
        block_id = re.escape(anchor[1:])
        return bool(re.search(rf"(?:^|\s)\^{block_id}(?:\s|$)", text, re.MULTILINE))

    wanted = anchor.casefold().strip()
    wanted_slug = heading_slug(anchor)
    for _, title, _ in heading_data(text):
        if title.casefold() == wanted or heading_slug(title) == wanted_slug:
            return True
    return False


def code_fence_data(text: str) -> tuple[int, int, bool]:
    blocks = 0
    untyped = 0
    active_char: str | None = None
    active_length = 0

    for line in text.splitlines():
        match = re.match(r"^\s*(?:[-*+]\s+)?(`{3,}|~{3,})(.*)$", line)
        if not match:
            continue
        marker, remainder = match.groups()

        if active_char is None:
            active_char = marker[0]
            active_length = len(marker)
            blocks += 1
            if not remainder.strip():
                untyped += 1
        elif marker[0] == active_char and len(marker) >= active_length:
            active_char = None
            active_length = 0

    return blocks, untyped, active_char is not None


def add_schema_issues(
    issues: list[Issue], path: str, properties: dict[str, Any]
) -> None:
    missing = sorted(REQUIRED_PROPERTIES - properties.keys())
    for key in missing:
        issues.append(
            Issue("metadata_missing", path, f"required property {key!r} is absent")
        )

    unknown = sorted(properties.keys() - ALLOWED_PROPERTIES)
    for key in unknown:
        issues.append(
            Issue("metadata_unknown", path, f"property {key!r} is not in the contract")
        )

    enum_fields = {
        "type": ALLOWED_TYPES,
        "domain": ALLOWED_DOMAINS,
        "status": ALLOWED_STATUSES,
    }
    for key, allowed in enum_fields.items():
        value = properties.get(key)
        if value is not None and (not isinstance(value, str) or value not in allowed):
            issues.append(
                Issue(
                    "metadata_value",
                    path,
                    f"{key!r} must be one of {', '.join(sorted(allowed))}",
                )
            )

    for key in ("aliases", "sources"):
        value = properties.get(key)
        if value is not None and not isinstance(value, list):
            issues.append(
                Issue("metadata_value", path, f"{key!r} must be a YAML list")
            )

    if properties.get("status") == "verified":
        sources = properties.get("sources")
        if not isinstance(sources, list) or not any(str(item).strip() for item in sources):
            issues.append(
                Issue(
                    "verified_without_sources",
                    path,
                    "verified notes require at least one primary source",
                )
            )
        verified = properties.get("last_verified")
        if not isinstance(verified, str):
            issues.append(
                Issue(
                    "verified_without_date",
                    path,
                    "verified notes require last_verified: YYYY-MM-DD",
                )
            )
        else:
            try:
                date.fromisoformat(verified)
            except ValueError:
                issues.append(
                    Issue(
                        "verified_without_date",
                        path,
                        "last_verified must use a valid YYYY-MM-DD date",
                    )
                )


def walk_canvas_files(value: Any) -> Iterator[str]:
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "file" and isinstance(child, str):
                yield child
            else:
                yield from walk_canvas_files(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_canvas_files(child)


def directory_breakdown(notes: Iterable[Path], root: Path) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for path in notes:
        parts = path.relative_to(root).parts
        key = "/".join(parts[:2]) if len(parts) > 1 else parts[0]
        counts[key] += 1
    return dict(sorted(counts.items()))


def scan_vault(root: Path) -> dict[str, Any]:
    root = root.resolve()
    notes, assets, canvases = collect_files(root)
    issues: list[Issue] = []
    metrics: Counter[str] = Counter()

    note_paths = {path.resolve() for path in notes}
    asset_paths = {path.resolve() for path in assets}
    notes_by_stem: dict[str, list[Path]] = defaultdict(list)
    assets_by_name: dict[str, list[Path]] = defaultdict(list)
    for path in notes:
        notes_by_stem[path.stem.casefold()].append(path.resolve())
    for path in assets:
        assets_by_name[path.name.casefold()].append(path.resolve())

    texts: dict[Path, str] = {}
    headings_by_note: dict[Path, list[tuple[int, str, int]]] = {}
    properties_by_note: dict[Path, dict[str, Any] | None] = {}
    file_records: list[dict[str, Any]] = []
    note_hashes: dict[str, list[str]] = defaultdict(list)
    asset_hashes: dict[str, list[str]] = defaultdict(list)

    for path in notes:
        text = path.read_text(encoding="utf-8", errors="replace")
        texts[path.resolve()] = text
        headings_by_note[path.resolve()] = heading_data(text)
        digest = sha256_file(path)
        note_hashes[digest].append(relpath(path, root))
        file_records.append(
            {
                "path": relpath(path, root),
                "kind": "note",
                "bytes": path.stat().st_size,
                "sha256": digest,
            }
        )

    for path in assets:
        digest = sha256_file(path)
        asset_hashes[digest].append(relpath(path, root))
        file_records.append(
            {
                "path": relpath(path, root),
                "kind": "asset",
                "bytes": path.stat().st_size,
                "sha256": digest,
            }
        )

    for path in canvases:
        digest = sha256_file(path)
        file_records.append(
            {
                "path": relpath(path, root),
                "kind": "canvas",
                "bytes": path.stat().st_size,
                "sha256": digest,
            }
        )

    for stem, paths in sorted(notes_by_stem.items()):
        if len(paths) > 1:
            relative_paths = sorted(relpath(path, root) for path in paths)
            metrics["duplicate_note_basename_groups"] += 1
            metrics["notes_in_duplicate_basename_groups"] += len(paths)
            issues.append(
                Issue(
                    "duplicate_note_basename",
                    relative_paths[0],
                    f"{stem!r} also appears at: {', '.join(relative_paths[1:])}",
                )
            )

    for digest, paths in sorted(note_hashes.items()):
        if len(paths) > 1:
            metrics["duplicate_note_content_groups"] += 1
            issues.append(
                Issue(
                    "duplicate_note_content",
                    sorted(paths)[0],
                    f"same SHA-256 as: {', '.join(sorted(paths)[1:])}",
                )
            )

    for digest, paths in sorted(asset_hashes.items()):
        if len(paths) > 1:
            metrics["duplicate_asset_content_groups"] += 1
            issues.append(
                Issue(
                    "duplicate_asset_content",
                    sorted(paths)[0],
                    f"same SHA-256 as: {', '.join(sorted(paths)[1:])}",
                )
            )

    paths_by_case: dict[str, list[str]] = defaultdict(list)
    for record in file_records:
        paths_by_case[record["path"].casefold()].append(record["path"])
    for paths in paths_by_case.values():
        if len(paths) > 1:
            issues.append(
                Issue(
                    "case_collision",
                    sorted(paths)[0],
                    f"case-insensitive collision with: {', '.join(sorted(paths)[1:])}",
                )
            )

    for path in notes:
        resolved = path.resolve()
        relative = relpath(path, root)
        text = texts[resolved]
        headings = headings_by_note[resolved]
        blocks, untyped_blocks, unbalanced = code_fence_data(text)

        metrics["note_lines"] += len(text.splitlines())
        metrics["note_words"] += len(re.findall(r"\b[\w'-]+\b", text, re.UNICODE))
        metrics["code_blocks"] += blocks
        metrics["untyped_code_blocks"] += untyped_blocks
        metrics["h1_headings"] += sum(level == 1 for level, _, _ in headings)
        metrics["object_replacement_characters"] += text.count("\ufffc")
        metrics["nonbreaking_spaces"] += text.count("\u00a0")
        metrics["replacement_characters"] += text.count("\ufffd")
        metrics["email_like_occurrences"] += sensitive_email_count(text)

        properties, frontmatter_error = parse_frontmatter(text)
        properties_by_note[resolved] = properties
        if properties is None:
            metrics["notes_without_frontmatter"] += 1
            category = "invalid_frontmatter" if frontmatter_error else "missing_frontmatter"
            detail = frontmatter_error or "required curated-note properties are absent"
            issues.append(Issue(category, relative, detail))
        else:
            metrics["notes_with_frontmatter"] += 1
            add_schema_issues(issues, relative, properties)

        if not text.strip():
            metrics["empty_notes"] += 1
            issues.append(Issue("empty_note", relative, "note contains no content"))

        if not headings:
            metrics["notes_without_headings"] += 1
            issues.append(Issue("no_heading", relative, "note has no Markdown headings"))
            metrics["notes_without_h1"] += 1
            issues.append(Issue("missing_h1", relative, "note has no H1"))
        else:
            if headings[0][0] != 1:
                metrics["notes_first_heading_not_h1"] += 1
                issues.append(
                    Issue(
                        "first_heading_not_h1",
                        relative,
                        f"first heading is H{headings[0][0]} on line {headings[0][2]}",
                    )
                )

            h1_count = sum(level == 1 for level, _, _ in headings)
            if h1_count == 0:
                metrics["notes_without_h1"] += 1
                issues.append(Issue("missing_h1", relative, "note has no H1"))
            elif h1_count > 1:
                metrics["notes_with_multiple_h1"] += 1
                issues.append(
                    Issue(
                        "multiple_h1",
                        relative,
                        f"note contains {h1_count} H1 headings",
                    )
                )

            jumps = 0
            for previous, current in zip(headings, headings[1:]):
                if current[0] > previous[0] + 1:
                    jumps += 1
            if jumps:
                metrics["heading_level_jumps"] += jumps
                metrics["notes_with_heading_level_jumps"] += 1
                issues.append(
                    Issue(
                        "heading_jump",
                        relative,
                        f"note contains {jumps} heading-level jump(s)",
                    )
                )

        if untyped_blocks:
            metrics["notes_with_untyped_code_blocks"] += 1
            issues.append(
                Issue(
                    "untyped_code_fence",
                    relative,
                    f"{untyped_blocks} fenced code block(s) have no language",
                )
            )
        if unbalanced:
            issues.append(
                Issue("unbalanced_code_fence", relative, "code fence is not closed")
            )

        for character, category, label in (
            ("\ufffc", "object_replacement_character", "U+FFFC"),
            ("\u00a0", "nonbreaking_space", "U+00A0"),
            ("\ufffd", "replacement_character", "U+FFFD"),
        ):
            count = text.count(character)
            if count:
                issues.append(
                    Issue(category, relative, f"{count} {label} occurrence(s)")
                )

        email_count = sensitive_email_count(text)
        if email_count:
            metrics["notes_with_email_like_text"] += 1
            issues.append(
                Issue(
                    "email_like_text",
                    relative,
                    f"{email_count} email-like occurrence(s); values omitted",
                )
            )

        for label, pattern in HIGH_CONFIDENCE_SECRET_PATTERNS.items():
            count = len(pattern.findall(text))
            if count:
                metrics["high_confidence_secret_occurrences"] += count
                issues.append(
                    Issue(
                        "secret_pattern",
                        relative,
                        f"{count} possible {label} occurrence(s); values omitted",
                        severity="error",
                    )
                )

    referenced_assets: Counter[str] = Counter()
    moc_targets: set[Path] = set()
    external_resource_number = 0

    def record_note_link(
        source_path: Path, raw_target: str, line: int, link_kind: str
    ) -> None:
        source_relative = relpath(source_path, root)
        target_path, anchor = split_target(raw_target)
        mode, resolved_target = resolve_note(
            root, source_path, target_path, note_paths, notes_by_stem
        )
        metrics["internal_note_links"] += 1

        if mode == "ambiguous":
            issues.append(
                Issue(
                    "ambiguous_note_link",
                    source_relative,
                    f"line {line}: {raw_target!r} matches multiple notes",
                    severity="error",
                )
            )
            return
        if mode == "missing" or resolved_target is None:
            issues.append(
                Issue(
                    "unresolved_note_link",
                    source_relative,
                    f"line {line}: {raw_target!r} does not resolve",
                    severity="error",
                )
            )
            return

        source_properties = properties_by_note.get(source_path.resolve()) or {}
        if source_properties.get("type") == "moc":
            moc_targets.add(resolved_target)

        if "/" not in target_path and target_path:
            issues.append(
                Issue(
                    "basename_only_internal_link",
                    source_relative,
                    f"line {line}: {link_kind} link {raw_target!r} is not path-qualified",
                )
            )

        if anchor and not anchor_exists(texts[resolved_target], anchor):
            issues.append(
                Issue(
                    "unresolved_anchor",
                    source_relative,
                    f"line {line}: anchor {anchor!r} is absent from "
                    f"{relpath(resolved_target, root)}",
                    severity="error",
                )
            )

    for path in notes:
        text = texts[path.resolve()]
        source_relative = relpath(path, root)

        for link in iter_markdown_links(text):
            target = markdown_destination(link.target)
            if not target:
                continue

            if link.image:
                metrics["markdown_image_embeds"] += 1
                metrics["total_image_embeds"] += 1
                if is_external_target(target):
                    metrics["external_image_embeds"] += 1
                    if (
                        "graph.microsoft.com" in target.casefold()
                        and "/onenote/resources/" in target.casefold()
                    ):
                        external_resource_number += 1
                        metrics["external_onenote_embeds"] += 1
                        issues.append(
                            Issue(
                                "external_onenote_embed",
                                source_relative,
                                f"line {link.line}: external OneNote resource "
                                f"embed #{external_resource_number} is not local",
                                severity="error",
                            )
                        )
                    continue

                target_path, _ = split_target(target)
                mode, resolved_asset = resolve_asset(
                    root, path, target_path, asset_paths, assets_by_name
                )
                if mode == "ambiguous":
                    issues.append(
                        Issue(
                            "ambiguous_asset_link",
                            source_relative,
                            f"line {link.line}: {target!r} matches multiple assets",
                            severity="error",
                        )
                    )
                elif mode == "missing" or resolved_asset is None:
                    issues.append(
                        Issue(
                            "unresolved_local_asset",
                            source_relative,
                            f"line {link.line}: {target!r} does not resolve",
                            severity="error",
                        )
                    )
                else:
                    asset_relative = relpath(resolved_asset, root)
                    referenced_assets[asset_relative] += 1
                    metrics["local_asset_embeds"] += 1
                    if mode != "note_relative":
                        metrics["markdown_asset_targets_not_relative"] += 1
                    issues.append(
                        Issue(
                            "noncanonical_asset_link",
                            source_relative,
                            f"line {link.line}: Markdown embed resolves by {mode}; "
                            "use a path-qualified Obsidian embed",
                        )
                    )
                continue

            if is_external_target(target):
                metrics["external_markdown_links"] += 1
            elif target.startswith("#"):
                metrics["internal_note_links"] += 1
                if not anchor_exists(text, target[1:]):
                    issues.append(
                        Issue(
                            "unresolved_anchor",
                            source_relative,
                            f"line {link.line}: local anchor {target[1:]!r} is absent",
                            severity="error",
                        )
                    )
            else:
                record_note_link(path, target, link.line, "Markdown")

        for image, body, line in iter_wikilinks(text):
            target_path, _ = split_target(body)
            asset_mode, resolved_asset = resolve_asset(
                root, path, target_path, asset_paths, assets_by_name
            )
            looks_like_asset = Path(target_path).suffix.lower() in ASSET_EXTENSIONS

            if image and (resolved_asset is not None or looks_like_asset):
                metrics["wiki_image_embeds"] += 1
                metrics["total_image_embeds"] += 1
                if asset_mode == "ambiguous":
                    issues.append(
                        Issue(
                            "ambiguous_asset_link",
                            source_relative,
                            f"line {line}: {body!r} matches multiple assets",
                            severity="error",
                        )
                    )
                elif asset_mode == "missing" or resolved_asset is None:
                    issues.append(
                        Issue(
                            "unresolved_local_asset",
                            source_relative,
                            f"line {line}: {body!r} does not resolve",
                            severity="error",
                        )
                    )
                else:
                    referenced_assets[relpath(resolved_asset, root)] += 1
                    metrics["local_asset_embeds"] += 1
                    if "/" not in target_path:
                        issues.append(
                            Issue(
                                "noncanonical_asset_link",
                                source_relative,
                                f"line {line}: asset embed {body!r} is not path-qualified",
                            )
                        )
                continue

            record_note_link(path, body, line, "wikilink embed" if image else "wikilink")

    for path in assets:
        relative = relpath(path, root)
        if Path(relative).parts[0] != "Attachments":
            metrics["assets_outside_managed_area"] += 1
            issues.append(
                Issue(
                    "asset_outside_managed_area",
                    relative,
                    "asset is outside the approved Attachments area",
                )
            )
        count = referenced_assets[relative]
        if count == 0:
            metrics["orphan_assets"] += 1
            issues.append(
                Issue(
                    "orphan_asset",
                    relative,
                    "asset has no resolvable embed",
                    severity="error",
                )
            )
        elif count > 1:
            metrics["assets_referenced_more_than_once"] += 1

    metrics["referenced_assets"] = sum(
        1 for path in assets if referenced_assets[relpath(path, root)] > 0
    )

    curated_statuses = {"draft", "reviewed", "verified", "deprecated"}
    for path, properties in properties_by_note.items():
        if not properties:
            continue
        if properties.get("type") == "moc":
            continue
        if properties.get("status") not in curated_statuses:
            continue
        if path not in moc_targets:
            metrics["curated_notes_unreachable_from_moc"] += 1
            issues.append(
                Issue(
                    "unreachable_from_moc",
                    relpath(path, root),
                    "curated note is not linked from a MOC",
                )
            )

    for path in canvases:
        relative = relpath(path, root)
        try:
            raw = path.read_text(encoding="utf-8")
            if not raw.strip():
                raise ValueError("canvas is empty")
            canvas = json.loads(raw)
        except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
            metrics["invalid_canvases"] += 1
            issues.append(
                Issue("invalid_canvas", relative, str(error), severity="error")
            )
            continue

        metrics["valid_canvases"] += 1
        for target in walk_canvas_files(canvas):
            candidate = safe_candidate(root, root / unquote(target.lstrip("/")))
            if candidate is None or not candidate.is_file():
                issues.append(
                    Issue(
                        "unresolved_canvas_file",
                        relative,
                        f"canvas file reference {target!r} does not resolve",
                        severity="error",
                    )
                )

    issue_counts = Counter(issue.category for issue in issues)
    inventory = {
        "note_count": len(notes),
        "asset_count": len(assets),
        "canvas_count": len(canvases),
        "content_file_count": len(file_records),
        "note_bytes": sum(path.stat().st_size for path in notes),
        "asset_bytes": sum(path.stat().st_size for path in assets),
        "canvas_bytes": sum(path.stat().st_size for path in canvases),
        "content_bytes": sum(record["bytes"] for record in file_records),
        "asset_extensions": dict(
            sorted(Counter(path.suffix.lower() for path in assets).items())
        ),
        "notes_by_area": directory_breakdown(notes, root),
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "scope": {
            "root": ".",
            "content_roots": sorted(CONTENT_ROOTS),
            "ignored_roots": sorted(IGNORED_ROOTS),
        },
        "inventory": inventory,
        "metrics": dict(sorted(metrics.items())),
        "issue_counts": dict(sorted(issue_counts.items())),
        "issues": [issue.as_dict() for issue in sorted(issues)],
        "files": sorted(file_records, key=lambda item: item["path"]),
    }


def human_bytes(value: int) -> str:
    units = ["B", "KiB", "MiB", "GiB"]
    amount = float(value)
    for unit in units:
        if amount < 1024 or unit == units[-1]:
            return f"{amount:.2f} {unit}" if unit != "B" else f"{int(amount)} B"
        amount /= 1024
    raise AssertionError("unreachable")


def render_markdown(report: dict[str, Any]) -> str:
    inventory = report["inventory"]
    metrics = report["metrics"]
    issue_counts = report["issue_counts"]
    lines = [
        "# Vault Import Baseline",
        "",
        "This deterministic report describes the imported knowledge content before "
        "vault organization. Governance files, Git data, Obsidian configuration, "
        "tools, and reports are outside the content inventory.",
        "",
        "## Inventory",
        "",
        "| Measure | Value |",
        "|---|---:|",
        f"| Markdown notes | {inventory['note_count']} |",
        f"| Local assets | {inventory['asset_count']} |",
        f"| Canvas files | {inventory['canvas_count']} |",
        f"| Content files | {inventory['content_file_count']} |",
        f"| Content size | {human_bytes(inventory['content_bytes'])} |",
        f"| Total image embeds | {metrics.get('total_image_embeds', 0)} |",
        f"| Local asset embeds | {metrics.get('local_asset_embeds', 0)} |",
        f"| External OneNote embeds | {metrics.get('external_onenote_embeds', 0)} |",
        f"| Internal note links | {metrics.get('internal_note_links', 0)} |",
        "",
        "### Notes by imported area",
        "",
        "| Area | Notes |",
        "|---|---:|",
    ]
    for area, count in inventory["notes_by_area"].items():
        lines.append(f"| `{area}` | {count} |")

    lines.extend(
        [
            "",
            "## High-signal findings",
            "",
            f"- {metrics.get('notes_without_frontmatter', 0)} notes have no "
            "frontmatter.",
            f"- {metrics.get('duplicate_note_basename_groups', 0)} duplicate "
            "basename groups affect "
            f"{metrics.get('notes_in_duplicate_basename_groups', 0)} notes.",
            f"- {metrics.get('notes_without_h1', 0)} notes have no H1; "
            f"{metrics.get('notes_without_headings', 0)} have no headings at all.",
            f"- {metrics.get('untyped_code_blocks', 0)} fenced code blocks are "
            "untyped.",
            f"- {metrics.get('markdown_asset_targets_not_relative', 0)} imported "
            "Markdown asset targets do not resolve relative to their notes.",
            f"- {metrics.get('assets_outside_managed_area', 0)} local assets remain "
            "outside the approved `Attachments` area.",
            f"- {metrics.get('orphan_assets', 0)} local assets are orphaned; "
            f"{metrics.get('duplicate_asset_content_groups', 0)} exact duplicate "
            "asset groups were detected.",
            f"- {metrics.get('object_replacement_characters', 0)} U+FFFC import "
            "characters occur in the notes.",
            f"- {metrics.get('empty_notes', 0)} note(s) and "
            f"{metrics.get('invalid_canvases', 0)} canvas file(s) are empty or "
            "invalid.",
            "",
            "## Issue summary",
            "",
            "| Category | Count |",
            "|---|---:|",
        ]
    )
    for category, count in issue_counts.items():
        lines.append(f"| `{category}` | {count} |")

    duplicate_issues = [
        issue
        for issue in report["issues"]
        if issue["category"] == "duplicate_note_basename"
    ]
    if duplicate_issues:
        lines.extend(["", "## Duplicate note basenames", ""])
        for issue in duplicate_issues:
            lines.append(f"- `{issue['path']}` — {issue['detail']}")

    recovery_issues = [
        issue
        for issue in report["issues"]
        if issue["category"] in {"external_onenote_embed", "invalid_canvas", "empty_note"}
    ]
    if recovery_issues:
        def recovery_sort_key(issue: dict[str, Any]) -> tuple[str, str, int]:
            line_match = re.search(r"\bline (\d+)", issue["detail"])
            line = int(line_match.group(1)) if line_match else 0
            return issue["path"], issue["category"], line

        recovery_issues.sort(key=recovery_sort_key)
        lines.extend(["", "## Recovery items", ""])
        for issue in recovery_issues:
            lines.append(
                f"- `{issue['path']}` (`{issue['category']}`): {issue['detail']}"
            )

    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            "The baseline records known import debt rather than declaring the vault "
            "clean. Baseline checks allow existing debt to remain or decrease but "
            "reject new regressions. Strict checks require all reported issues to be "
            "resolved.",
            "",
        ]
    )
    return "\n".join(lines)


def print_summary(report: dict[str, Any]) -> None:
    inventory = report["inventory"]
    metrics = report["metrics"]
    canvas_word = "canvas" if inventory["canvas_count"] == 1 else "canvases"
    print(
        "Vault content: "
        f"{inventory['note_count']} notes, "
        f"{inventory['asset_count']} assets, "
        f"{inventory['canvas_count']} {canvas_word}, "
        f"{human_bytes(inventory['content_bytes'])}"
    )
    print(
        "Links: "
        f"{metrics.get('internal_note_links', 0)} internal note links, "
        f"{metrics.get('local_asset_embeds', 0)} local asset embeds, "
        f"{metrics.get('external_onenote_embeds', 0)} external OneNote embeds"
    )
    print(
        f"Issues: {sum(report['issue_counts'].values())} across "
        f"{len(report['issue_counts'])} categories"
    )
    for category, count in report["issue_counts"].items():
        print(f"  {category}: {count}")


def baseline_failures(
    current: dict[str, Any],
    baseline: dict[str, Any],
    exceptions: dict[str, Any] | None = None,
) -> list[str]:
    failures: list[str] = []
    if baseline.get("schema_version") != SCHEMA_VERSION:
        failures.append(
            "baseline schema version does not match this audit tool"
        )
        return failures

    approved_decreases: Counter[str] = Counter()
    if exceptions is not None:
        if (
            exceptions.get("schema_version")
            != BASELINE_EXCEPTION_SCHEMA_VERSION
        ):
            failures.append(
                "baseline exception schema version does not match this audit tool"
            )
        removals = exceptions.get("approved_removals")
        if not isinstance(removals, list):
            failures.append(
                "baseline exceptions must contain an approved_removals list"
            )
            removals = []

        baseline_files = {
            record.get("path"): record
            for record in baseline.get("files", [])
            if isinstance(record, dict) and isinstance(record.get("path"), str)
        }
        current_paths = {
            record.get("path")
            for record in current.get("files", [])
            if isinstance(record, dict) and isinstance(record.get("path"), str)
        }
        inventory_field_by_kind = {
            "asset": "asset_count",
            "canvas": "canvas_count",
            "note": "note_count",
        }
        seen_paths: set[str] = set()
        required_text_fields = ("approved_on", "reason", "rollback")

        for index, removal in enumerate(removals):
            label = f"approved_removals[{index}]"
            if not isinstance(removal, dict):
                failures.append(f"{label} must be an object")
                continue

            path = removal.get("path")
            kind = removal.get("kind")
            digest = removal.get("sha256")
            if not isinstance(path, str) or not path:
                failures.append(f"{label}.path must be a non-empty string")
                continue
            if path in seen_paths:
                failures.append(f"duplicate approved removal path: {path}")
                continue
            seen_paths.add(path)

            if kind not in inventory_field_by_kind:
                failures.append(
                    f"{label}.kind must be one of asset, canvas, or note"
                )
                continue
            if not isinstance(digest, str) or not re.fullmatch(
                r"[0-9a-f]{64}", digest
            ):
                failures.append(
                    f"{label}.sha256 must be a lowercase SHA-256 digest"
                )
                continue
            for field in required_text_fields:
                value = removal.get(field)
                if not isinstance(value, str) or not value.strip():
                    failures.append(
                        f"{label}.{field} must be a non-empty string"
                    )

            baseline_record = baseline_files.get(path)
            if baseline_record is None:
                failures.append(
                    f"approved removal is absent from baseline inventory: {path}"
                )
                continue
            if baseline_record.get("kind") != kind:
                failures.append(
                    f"approved removal kind does not match baseline for {path}"
                )
                continue
            if baseline_record.get("sha256") != digest:
                failures.append(
                    f"approved removal digest does not match baseline for {path}"
                )
                continue

            if path not in current_paths:
                approved_decreases[inventory_field_by_kind[kind]] += 1
                approved_decreases["content_file_count"] += 1

    for field in ("note_count", "asset_count", "canvas_count", "content_file_count"):
        current_value = current["inventory"].get(field, 0)
        baseline_value = baseline["inventory"].get(field, 0)
        minimum_value = baseline_value - approved_decreases[field]
        if current_value < minimum_value:
            failures.append(
                f"inventory regression: {field} decreased from "
                f"{baseline_value} to {current_value}, beyond "
                f"{approved_decreases[field]} approved removal(s)"
            )

    current_counts = Counter(current["issue_counts"])
    baseline_counts = Counter(baseline["issue_counts"])
    for category, count in sorted(current_counts.items()):
        allowed = baseline_counts.get(category, 0)
        if count > allowed:
            failures.append(
                f"issue regression: {category} increased from {allowed} to {count}"
            )

    for category in sorted(CRITICAL_CATEGORIES):
        baseline_issues = [
            issue
            for issue in baseline.get("issues", [])
            if issue["category"] == category
        ]
        current_issues = [
            issue
            for issue in current.get("issues", [])
            if issue["category"] == category
        ]
        if category == "external_onenote_embed":
            def relocation_key(issue: dict[str, Any]) -> str:
                detail = re.sub(r"^line \d+:\s*", "", issue["detail"])
                return re.sub(r"embed #\d+", "embed", detail)

            remaining = Counter(relocation_key(issue) for issue in baseline_issues)
            new_issues = []
            for issue in current_issues:
                key = relocation_key(issue)
                if remaining[key] > 0:
                    remaining[key] -= 1
                else:
                    new_issues.append(issue)
        else:
            baseline_fingerprints = {
                issue["fingerprint"] for issue in baseline_issues
            }
            new_issues = [
                issue
                for issue in current_issues
                if issue["fingerprint"] not in baseline_fingerprints
            ]
        for issue in new_issues[:5]:
            failures.append(
                f"new critical issue: {category} at {issue['path']}: "
                f"{issue['detail']}"
            )
        if len(new_issues) > 5:
            failures.append(
                f"new critical issue: {category} has "
                f"{len(new_issues) - 5} additional occurrence(s)"
            )

    return failures


def strict_failures(report: dict[str, Any]) -> list[str]:
    failures: list[str] = []
    by_category: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for issue in report["issues"]:
        by_category[issue["category"]].append(issue)

    for category in sorted(by_category):
        issues = by_category[category]
        samples = "; ".join(
            f"{issue['path']}: {issue['detail']}" for issue in issues[:3]
        )
        suffix = (
            f"; plus {len(issues) - 3} more" if len(issues) > 3 else ""
        )
        failures.append(f"{category} ({len(issues)}): {samples}{suffix}")
    return failures


def write_report(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="vault root (defaults to the parent of tools/)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("scan", help="print a read-only audit summary")

    baseline = subparsers.add_parser(
        "baseline", help="write deterministic JSON and Markdown reports"
    )
    baseline.add_argument("--json", type=Path, required=True)
    baseline.add_argument("--markdown", type=Path, required=True)

    check = subparsers.add_parser("check", help="check baseline or strict policy")
    group = check.add_mutually_exclusive_group(required=True)
    group.add_argument("--baseline", type=Path)
    group.add_argument("--strict", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = args.root.resolve()
    if not root.is_dir():
        parser.error(f"vault root is not a directory: {root}")

    report = scan_vault(root)

    if args.command == "scan":
        print_summary(report)
        return 0

    if args.command == "baseline":
        json_path = args.json if args.json.is_absolute() else root / args.json
        markdown_path = (
            args.markdown if args.markdown.is_absolute() else root / args.markdown
        )
        write_report(
            json_path,
            json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        )
        write_report(markdown_path, render_markdown(report))
        print(f"Wrote {json_path}")
        print(f"Wrote {markdown_path}")
        return 0

    if args.baseline is not None:
        baseline_path = (
            args.baseline
            if args.baseline.is_absolute()
            else root / args.baseline
        )
        exceptions_path = baseline_path.with_name(
            f"{baseline_path.stem}-exceptions.json"
        )
        try:
            baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            print(f"FAIL: cannot read baseline: {error}", file=sys.stderr)
            return 2
        exceptions = None
        if exceptions_path.exists():
            try:
                exceptions = json.loads(
                    exceptions_path.read_text(encoding="utf-8")
                )
            except (OSError, json.JSONDecodeError) as error:
                print(
                    f"FAIL: cannot read baseline exceptions: {error}",
                    file=sys.stderr,
                )
                return 2
        failures = baseline_failures(report, baseline, exceptions)
        if failures:
            print("FAIL: baseline regression check")
            for failure in failures:
                print(f"  - {failure}")
            return 1
        approved_paths = []
        if exceptions is not None:
            current_paths = {
                record["path"] for record in report.get("files", [])
            }
            approved_paths = [
                removal["path"]
                for removal in exceptions.get("approved_removals", [])
                if removal.get("path") not in current_paths
            ]
        if approved_paths:
            print(
                "PASS: no unapproved inventory or issue regressions from "
                "baseline; approved removals: "
                + ", ".join(sorted(approved_paths))
            )
        else:
            print("PASS: no inventory or issue regressions from baseline")
        return 0

    failures = strict_failures(report)
    if failures:
        print("FAIL: strict vault policy")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print("PASS: strict vault policy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
