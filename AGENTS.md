# Network-Note Structure Guide

## Vault Model

Network-Note is a private technical knowledge base maintained in Obsidian. Its
stable top-level areas are:

- `Networking`
- `Cloud`
- `Cybersecurity`
- `Automation`
- `Foundations`
- `Attachments`
- `Templates`

Each knowledge domain has a root Map of Content named `<Domain> MOC.md`. Every
note belongs to one primary domain and should be reachable from at least one
domain MOC. Use MOCs and meaningful links for cross-domain discovery instead of
duplicating notes.

Use broad, stable folders for domains and subdomains. Express facets such as
vendor, protocol layer, platform, and certification through properties and
links rather than deep folder nesting.

## Reference Material (agents only)

A shared CCNP reference set lives one directory above this vault at
`../references/` (`~/CCNP/references/`). It is not part of this repository and is
not synced with the vault. It exists so agents can check scope, depth, and facts
when explaining or updating notes for the user; it is not user-facing content and
must not be copied into the vault wholesale.

- Read `../references/README.md` first. It explains how the pieces fit together.
- `scope/*-exam-topics.pdf` define exam scope (ENCOR 350-401 v1.2 and ENARSI 300-410 v1.1 are separate exams; do not blend them). `scope/*-course-overview.pdf` and the v1.1-to-v1.2 release notes indicate teaching depth and what changed.
- `private/ocg/` holds the user's purchased Official Cert Guides. Use them for explanation, but do not quote them at length, paste their text into notes, or commit them anywhere.
- `source-registry.yaml` indexes every reference plus Cisco docs and RFCs, each with an `authority` level and an `accessed` date. Cite sources by registry key (for example `encor_ocg_2e`), not by file path.
- Consult these when adding or revising substantive material, and record primary supporting URLs in a note's `sources` property when verifying facts.

## Filenames and Headings

- Use readable, vault-wide unique filenames with official product, command, and protocol casing.
- Add a qualifier when a basename would otherwise be ambiguous, for example `Routing (AWS VPC).md` or `SSH (Cisco IOS).md`.
- Avoid generic filenames such as `Overview.md`.
- Preserve useful previous names as aliases.
- Give every note exactly one meaningful H1 corresponding to its canonical subject.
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

- `type`: `concept`, `reference`, `procedure`, `command`, `moc`, or `lab`
- `domain`: `networking`, `cloud`, `cybersecurity`, `automation`, or `foundations`
- `status`: `draft`, `reviewed`, `verified`, or `deprecated`

Optional properties:

- `aliases`: YAML list of useful alternative names
- `sources`: YAML list of primary source URLs
- `last_verified: YYYY-MM-DD`: required when `status` is `verified`
- `commands`: YAML list of quoted wikilinks from a concept note to its Cisco IOS command note or command headings
- `concepts`: YAML list of quoted wikilinks from a Cisco IOS command note to the concepts it configures

Status meanings:

- `draft`: actively written or edited and not yet fully reviewed
- `reviewed`: structure and clarity have been reviewed
- `verified`: substantive facts have been checked against current primary sources
- `deprecated`: retained historical material that identifies its replacement

## Content Layout

- Keep commands, output, and explanatory prose distinct.
- Table spacing is discretionary: do not automatically add blank lines above or below Markdown tables. A table may directly follow a heading. After ordinary prose, retain a leading blank line only when correct Obsidian parsing is more important than compact source formatting. Keep top-level bullet lists directly after their introducing line without a blank line.
- Write each bullet or numbered list item's full text on a single source line, however long. Do not wrap a list item's text onto a following indented line: this vault renders single newlines as visible line breaks, so a wrapped item displays as disconnected fragments instead of one continuous line.
- Use typed code fences such as `bash`, `powershell`, `python`, `json`, `yaml`, `console`, or `text`.
- Preserve exact command spelling and significant whitespace.
- Give every Markdown table a concise, non-empty header row with semantic column names inferred from its content; do not use blank or generic headers.
- Scope time-sensitive syntax, limits, and behavior to the relevant version, platform, or verification date.
- Put primary supporting URLs in `sources` when verifying factual material.

### Cisco IOS Command Formatting

- Keep H2 and H3 headings concise and concept-based, such as `## Verification`, `## Static Routes`, or `### Interface Assignment`. Do not use IOS modes, long task sentences, or individual commands as headings.
- Group commands under the same heading only when they belong to the same concept. Use an H3 when a concept has meaningful subdivisions.
- Prefix every displayed command or configuration line, including inline command definitions, with a compact IOS prompt marker that omits the device name: `>` for user EXEC, `#` for privileged EXEC, `(config)#` for global configuration, and the appropriate parenthesized marker for a submode.
- In abstract syntax, write fixed keywords and fixed numeric values literally. Enclose each required user-supplied value in angle brackets using a concise kebab-case name, such as `<vlan-id>` or `<interface-name>`.
- Use `[element]` for an optional element and `[<value>]` for an optional user-supplied value. Use `{a | b}` for one required choice, `[a | b]` for one optional choice, and `[x {a | b}]` for an optional group containing a required internal choice. Append `...` only when the preceding element can repeat.
- Treat `< >`, `[ ]`, `{ }`, `|`, and `...` as metasyntax that the reader does not type. Put numeric ranges, defaults, and platform-dependent constraints in explanatory prose rather than overloading the placeholder.
- Use actual values rather than metavariables in concrete examples and literal transcripts.
- Show CLI transitions by changing the marker on the following command. Do not add separate **Mode:**, **Starting mode:**, or **Enters:** annotations.
- Treat compact markers as context annotations rather than literal prompts. Keep abstract prompt-marked syntax in `text` fences; use `console` only for literal device prompts, command output, or interactive transcripts.
- Do not use `//` or an IOS `!` comment solely as a Markdown section label.
- Never nest a fenced code block directly under a list marker. Use inline code for short keywords in a list, or place a multi-line command block at the top level.
- Keep explanatory prose outside command fences. Retain `!` only when it is part of literal IOS configuration or captured output.

## Links and Attachments

Use path-qualified Obsidian wikilinks for internal notes and embeds:

```markdown
[[Networking/Layer 3/Open Shortest Path First (OSPF)|OSPF]]
![[Attachments/Networking/Open Shortest Path First (OSPF)/packet-format.png]]
```

Use normal Markdown links for external sources. Do not introduce basename-only
internal links.

### Link Relationships

A note-to-note link must represent a strong, stated relationship. Allowed
relationships:

- Configures or implements: a command note and the concept it configures.
- Depends on: a prerequisite the reader needs, or a mechanism the note relies on.
- Attacks or mitigates: an attack and the protocol it abuses or the control that counters it.
- Replaces: a successor and its predecessor.
- Compares: siblings in the same family whose differences the note explains.

Rules:

- Place each link inline, in the sentence or section that explains the relationship. Do not add bare `Related Notes` or `See also` lists.
- Link a target once per note, at its first meaningful mention. Additional links to the same note are allowed only when they point to different headings.
- Prefer a heading anchor when the relationship concerns one section of the target, for example `[[Networking/Cisco IOS/Commands/STP (Cisco IOS)#MST|MST commands]]`.
- Do not link upward to a broad parent topic or a MOC only for navigation; MOCs own hierarchy.
- Do not link terms that are merely mentioned in passing.

### Concept and Command Pairs

A concept note and its command note must link to each other through properties, not body lines:

- The concept note lists its command note in `commands`, for example `commands:` followed by `  - "[[Networking/Cisco IOS/Commands/OSPF (Cisco IOS)|OSPF (Cisco IOS)]]"`.
- The command note lists its concept in `concepts`, for example `concepts:` followed by `  - "[[Networking/Layer 3/Open Shortest Path First (OSPF)|OSPF]]"`.
- Quote each wikilink so YAML parses it as a string.
- When one command note covers several concepts, list each concept in the command note's `concepts`, and point each concept's `commands` entry at the matching command heading.
- A command note may keep a plain-text scope sentence under its H1 when it adds information, such as `Cisco IOS commands for DHCP servers, relays, and clients.`, without repeating the pair link.
- Inline body links to specific command headings remain allowed where a section explains that relationship.

Store note-owned assets under:

```text
Attachments/<Domain>/<Owning Note>/
```

Move or rename an attachment only while updating every embed that references
it. Use `Attachments/Shared/` only when an asset is genuinely referenced by
multiple notes.

## Maps of Content

- Set MOC notes to `type: moc`.
- Link each MOC to its immediate child MOCs and notes with path-qualified wikilinks.
- List a note in its owning MOC. List it in a second MOC only when it plays a genuine role in that MOC's subject. Do not list sibling MOCs; the parent MOC links them.
- List Cisco IOS command notes only in `Cisco IOS Commands MOC`. Readers reach them from concept notes through concept-command pair links.
- Keep MOCs navigational and concise; substantive explanations belong in dedicated notes.
- Add cross-domain links only when they represent a useful conceptual relationship.
