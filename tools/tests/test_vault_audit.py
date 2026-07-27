from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


TOOLS_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS_DIR))

import vault_audit  # noqa: E402


VALID_MOC = """\
---
type: moc
domain: networking
status: reviewed
---
# Networking

[[Networking/OSPF|OSPF]]
"""

VALID_NOTE = """\
---
type: concept
domain: networking
status: verified
aliases: [Open Shortest Path First]
sources: [https://www.rfc-editor.org/rfc/rfc2328]
last_verified: 2026-07-27
---
# OSPF (Open Shortest Path First)

![[Attachments/Networking/OSPF/packet-format.png]]
"""


class VaultFixture:
    def __init__(self, root: Path) -> None:
        self.root = root

    def text(self, relative: str, content: str) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def binary(self, relative: str, content: bytes = b"asset") -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        return path


class VaultAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tempdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tempdir.name)
        self.fixture = VaultFixture(self.root)

    def tearDown(self) -> None:
        self.tempdir.cleanup()

    def categories(self, report: dict) -> set[str]:
        return set(report["issue_counts"])

    def make_clean_vault(self) -> dict:
        self.fixture.text("Networking/Networking MOC.md", VALID_MOC)
        self.fixture.text("Networking/OSPF.md", VALID_NOTE)
        self.fixture.binary(
            "Attachments/Networking/OSPF/packet-format.png", b"png fixture"
        )
        return vault_audit.scan_vault(self.root)

    def test_clean_path_qualified_vault_has_no_issues(self) -> None:
        report = self.make_clean_vault()

        self.assertEqual(report["inventory"]["note_count"], 2)
        self.assertEqual(report["inventory"]["asset_count"], 1)
        self.assertEqual(report["metrics"]["internal_note_links"], 1)
        self.assertEqual(report["metrics"]["local_asset_embeds"], 1)
        self.assertEqual(report["issue_counts"], {})

    def test_broken_links_and_orphan_asset_are_reported(self) -> None:
        note = """\
---
type: concept
domain: networking
status: draft
---
# Broken references

[[Networking/Missing Note]]
![[Attachments/Networking/Missing/image.png]]
"""
        self.fixture.text("Networking/Broken.md", note)
        self.fixture.binary("Attachments/Networking/Unused/image.png")

        categories = self.categories(vault_audit.scan_vault(self.root))

        self.assertIn("unresolved_note_link", categories)
        self.assertIn("unresolved_local_asset", categories)
        self.assertIn("orphan_asset", categories)

    def test_duplicate_note_basenames_are_case_insensitive(self) -> None:
        networking = VALID_NOTE.replace(
            "domain: networking", "domain: networking"
        ).replace("# OSPF (Open Shortest Path First)", "# Overview")
        cloud = networking.replace("domain: networking", "domain: cloud")
        self.fixture.text("Networking/Protocols/Overview.md", networking)
        self.fixture.text("Cloud/AWS/overview.md", cloud)

        report = vault_audit.scan_vault(self.root)

        self.assertEqual(report["metrics"]["duplicate_note_basename_groups"], 1)
        self.assertIn("duplicate_note_basename", self.categories(report))

    def test_verified_metadata_requires_sources_and_date(self) -> None:
        note = """\
---
type: concept
domain: networking
status: verified
---
# Verified without evidence
"""
        self.fixture.text("Networking/Unverified.md", note)

        categories = self.categories(vault_audit.scan_vault(self.root))

        self.assertIn("verified_without_sources", categories)
        self.assertIn("verified_without_date", categories)
        self.assertIn("unreachable_from_moc", categories)

    def test_import_artifacts_and_heading_debt_are_reported(self) -> None:
        self.fixture.text("OneNote/IT/Imported.md", "Imported\ufffcvalue\u00a0\n")

        report = vault_audit.scan_vault(self.root)

        self.assertEqual(report["metrics"]["notes_without_frontmatter"], 1)
        self.assertEqual(report["metrics"]["notes_without_h1"], 1)
        self.assertIn("object_replacement_character", self.categories(report))
        self.assertIn("nonbreaking_space", self.categories(report))

    def test_multiline_external_onenote_embed_is_parsed_once(self) -> None:
        note = """\
---
type: concept
domain: networking
status: draft
---
# HTTP

![Diagram
resource](https://graph.microsoft.com/v1.0/users\\('user@example.com'\\)/onenote/resources/abc/$value)
"""
        self.fixture.text("Networking/HTTP.md", note)

        report = vault_audit.scan_vault(self.root)

        self.assertEqual(report["metrics"]["markdown_image_embeds"], 1)
        self.assertEqual(report["metrics"]["external_onenote_embeds"], 1)
        self.assertEqual(report["issue_counts"]["external_onenote_embed"], 1)

    def test_email_scan_ignores_placeholders(self) -> None:
        text = (
            "user@example.com user@gmail.com admin@example.net "
            "real.person@gmail.com"
        )

        self.assertEqual(vault_audit.sensitive_email_count(text), 1)

    def test_asset_outside_managed_area_is_reported(self) -> None:
        note = """\
---
type: concept
domain: networking
status: imported
---
# Legacy asset

![[legacy.png]]
"""
        self.fixture.text("OneNote/Network/Legacy.md", note)
        self.fixture.binary("legacy.png")

        categories = self.categories(vault_audit.scan_vault(self.root))

        self.assertIn("asset_outside_managed_area", categories)
        self.assertIn("noncanonical_asset_link", categories)

    def test_fenced_markdown_examples_are_not_treated_as_links(self) -> None:
        note = """\
---
type: reference
domain: automation
status: reviewed
---
# Markdown example

```markdown
[[Automation/Missing]]
![[Attachments/missing.png]]
```
"""
        self.fixture.text("Automation/Markdown Example.md", note)

        report = vault_audit.scan_vault(self.root)

        self.assertEqual(report["metrics"].get("internal_note_links", 0), 0)
        self.assertEqual(report["metrics"].get("total_image_embeds", 0), 0)
        self.assertNotIn("unresolved_note_link", self.categories(report))
        self.assertNotIn("unresolved_local_asset", self.categories(report))

    def test_empty_canvas_is_invalid(self) -> None:
        self.fixture.text("Untitled.canvas", "")

        report = vault_audit.scan_vault(self.root)

        self.assertEqual(report["metrics"]["invalid_canvases"], 1)
        self.assertIn("invalid_canvas", self.categories(report))

    def test_baseline_check_detects_new_regression(self) -> None:
        baseline = self.make_clean_vault()
        self.fixture.binary("Attachments/Networking/Orphan/new.png")
        current = vault_audit.scan_vault(self.root)

        failures = vault_audit.baseline_failures(current, baseline)

        self.assertTrue(any("orphan_asset" in failure for failure in failures))

    def test_baseline_allows_known_external_onenote_embed_relocation(self) -> None:
        note = """\
---
type: concept
domain: networking
status: imported
---
# HTTP

![Diagram
resource](https://graph.microsoft.com/v1.0/users\\('user@example.com'\\)/onenote/resources/abc/$value)
"""
        source = self.fixture.text("OneNote/Network/HTTP.md", note)
        baseline = vault_audit.scan_vault(self.root)

        destination = self.root / "OneNote/Network/Application/HTTP.md"
        destination.parent.mkdir(parents=True)
        source.rename(destination)
        destination.write_text(note.replace("# HTTP\n", "# HTTP\n\n"), encoding="utf-8")
        current = vault_audit.scan_vault(self.root)

        failures = vault_audit.baseline_failures(current, baseline)

        self.assertFalse(
            any("external_onenote_embed" in failure for failure in failures)
        )

    def test_baseline_allows_documented_inventory_removal(self) -> None:
        self.fixture.text("Untitled.canvas", "")
        baseline = vault_audit.scan_vault(self.root)
        canvas_record = next(
            record
            for record in baseline["files"]
            if record["path"] == "Untitled.canvas"
        )
        (self.root / "Untitled.canvas").unlink()
        current = vault_audit.scan_vault(self.root)

        unapproved = vault_audit.baseline_failures(current, baseline)
        exceptions = {
            "schema_version": 1,
            "approved_removals": [
                {
                    "path": "Untitled.canvas",
                    "kind": "canvas",
                    "sha256": canvas_record["sha256"],
                    "approved_on": "2026-07-28",
                    "reason": "The empty canvas was intentionally removed.",
                    "rollback": "Restore it from the recorded source commit.",
                }
            ],
        }
        approved = vault_audit.baseline_failures(
            current, baseline, exceptions
        )

        self.assertTrue(
            any("canvas_count" in failure for failure in unapproved)
        )
        self.assertFalse(
            any("canvas_count" in failure for failure in approved)
        )

    def test_baseline_rejects_inventory_exception_digest_mismatch(self) -> None:
        self.fixture.text("Untitled.canvas", "")
        baseline = vault_audit.scan_vault(self.root)
        (self.root / "Untitled.canvas").unlink()
        current = vault_audit.scan_vault(self.root)
        exceptions = {
            "schema_version": 1,
            "approved_removals": [
                {
                    "path": "Untitled.canvas",
                    "kind": "canvas",
                    "sha256": "0" * 64,
                    "approved_on": "2026-07-28",
                    "reason": "The empty canvas was intentionally removed.",
                    "rollback": "Restore it from the recorded source commit.",
                }
            ],
        }

        failures = vault_audit.baseline_failures(
            current, baseline, exceptions
        )

        self.assertTrue(
            any("digest does not match baseline" in failure for failure in failures)
        )
        self.assertTrue(
            any("canvas_count" in failure for failure in failures)
        )

    def test_report_is_deterministic(self) -> None:
        first = self.make_clean_vault()
        second = vault_audit.scan_vault(self.root)

        self.assertEqual(first, second)
        self.assertEqual(
            vault_audit.render_markdown(first),
            vault_audit.render_markdown(second),
        )


if __name__ == "__main__":
    unittest.main()
