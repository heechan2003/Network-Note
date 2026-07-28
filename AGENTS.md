# Network-Note Structure Guide

## Vault Model

Network-Note is a private technical knowledge base maintained in Obsidian. Its
stable top-level areas are:

- `Inbox`
- `Networking`
- `Cloud`
- `Cybersecurity`
- `Linux`
- `Automation`
- `Foundations`
- `Attachments`
- `Archive`

Each knowledge domain has a root Map of Content named `<Domain> MOC.md`. Every
note belongs to one primary domain and should be reachable from at least one
domain MOC. Use MOCs and meaningful links for cross-domain discovery instead of
duplicating notes.

Use broad, stable folders for domains and subdomains. Express facets such as
vendor, protocol layer, platform, and certification through properties and
links rather than deep folder nesting.

## Filenames and Headings

- Use readable, vault-wide unique filenames with official product, command, and
  protocol casing.
- Add a qualifier when a basename would otherwise be ambiguous, for example
  `Routing (AWS VPC).md` or `SSH (Cisco IOS).md`.
- Avoid generic filenames such as `Overview.md`.
- Preserve useful previous names as aliases.
- Give every note exactly one meaningful H1 corresponding to its canonical
  subject.
- Organize subsections with H2 and H3 headings without heading-level jumps.

## Note Properties

Every note requires YAML frontmatter:

```yaml
---
type: concept
domain: networking
status: draft
---
```

Allowed values:

- `type`: `concept`, `reference`, `procedure`, `command`, `moc`, `lab`, or
  `troubleshooting`
- `domain`: `networking`, `cloud`, `cybersecurity`, `linux`, `automation`, or
  `foundations`
- `status`: `draft`, `reviewed`, `verified`, or `deprecated`

Optional properties:

- `aliases`: YAML list of useful alternative names
- `sources`: YAML list of primary source URLs
- `last_verified: YYYY-MM-DD`: required when `status` is `verified`

Status meanings:

- `draft`: actively written or edited and not yet fully reviewed
- `reviewed`: structure and clarity have been reviewed
- `verified`: substantive facts have been checked against current primary
  sources
- `deprecated`: retained historical material that identifies its replacement

## Content Layout

- Keep commands, output, and explanatory prose distinct.
- Use typed code fences such as `bash`, `powershell`, `python`, `json`, `yaml`,
  `console`, or `text`.
- Preserve exact command spelling and significant whitespace.
- Scope time-sensitive syntax, limits, and behavior to the relevant version,
  platform, or verification date.
- Put primary supporting URLs in `sources` when verifying factual material.

## Links and Attachments

Use path-qualified Obsidian wikilinks for internal notes and embeds:

```markdown
[[Networking/Layer 3/Open Shortest Path First (OSPF)|OSPF]]
![[Attachments/Networking/Open Shortest Path First (OSPF)/packet-format.png]]
```

Use normal Markdown links for external sources. Do not introduce basename-only
internal links.

Store note-owned assets under:

```text
Attachments/<Domain>/<Owning Note>/
```

Move or rename an attachment only while updating every embed that references
it. Use `Attachments/Shared/` only when an asset is genuinely referenced by
multiple notes.

## Maps of Content

- Set MOC notes to `type: moc`.
- Link each MOC to its immediate child MOCs and notes with path-qualified
  wikilinks.
- Keep MOCs navigational and concise; substantive explanations belong in
  dedicated notes.
- Add cross-domain links only when they represent a useful conceptual
  relationship.
