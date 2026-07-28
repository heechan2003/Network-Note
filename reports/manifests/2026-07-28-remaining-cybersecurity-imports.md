# Proposed organization manifest: remaining cybersecurity imports

- Status: approved, applied, and validated
- Prepared: 2026-07-28
- Approved: 2026-07-28 by the user's instruction, "Apply the last batch"
- Scope: 16 imported notes, 41 attachments, four new subdomain MOCs, and one root MOC update
- Proposed commit: `Organize remaining cybersecurity threats and controls`

## Pre-application evidence

- The worktree was clean on `main` at `6b8e7d6`.
- `python3 tools/vault_audit.py scan` reported 283 notes, 607 assets, five retained external OneNote embeds, and 161 known issues.
- `python3 tools/vault_audit.py check --baseline reports/vault-baseline.json` passed with no unapproved inventory or issue regressions.
- The tag `pre-org-2026-07-27` and external pre-organization snapshot are not in scope and will not be changed.

## Batch rules

- Relocate each source note one-to-one; do not merge or discard note content.
- Add the required `type`, `domain`, and `status` properties. Keep every migrated note at `status: imported`.
- Normalize each note to one meaningful H1 and ordered H2/H3 sections.
- Repair only mechanical import defects such as repeated headings, broken table rows, object-replacement characters, and malformed line breaks. Do not fact-check, modernize, or otherwise semantically rewrite claims in this structural batch.
- Preserve useful source titles as aliases.
- Move every locally embedded image to `Attachments/Cybersecurity/<Owning Note>/` and replace its embed with a path-qualified Obsidian embed while preserving the imported alt text.
- Use only path-qualified internal note links.
- Do not modify `.obsidian`, OneNote importer state, baseline files, or the five unresolved external Microsoft Graph/OneNote embeds.

## Note manifest

| ID | Source | Destination | Action and reason | Note-link update | Attachment update | Per-item rollback |
|---|---|---|---|---|---|---|
| N01 | `OneNote/Network/Security/Wireless Security/WEP.md` | `Cybersecurity/Wireless Security/Wired Equivalent Privacy (WEP).md` | Move and mechanically normalize under the official expanded name. | Link to `Networking/Wireless/Wireless Networking.md` and N02. Add to M01. | A01-A07. | Move the note back to its source path, restore its original body, and reverse A01-A07. |
| N02 | `OneNote/Network/Security/Wireless Security/WPA.md` | `Cybersecurity/Wireless Security/Wi-Fi Protected Access (WPA).md` | Move and mechanically normalize under the canonical family name. | Link to N01, `Networking/Wireless/Wireless Networking.md`, `Cybersecurity/Identity and Access/IEEE 802.1X Port-Based Network Access Control.md`, and `Cybersecurity/Cryptography/Diffie-Hellman Key Exchange.md`. Add to M01. | A08-A15. | Move the note back to its source path, restore its original body, and reverse A08-A15. |
| N03 | `OneNote/Network/Security/Attacks/Reflection.md` | `Cybersecurity/Threats and Attacks/Reflection and Amplification Attacks.md` | Move and mechanically normalize; the expanded title reflects both existing sections. | Link to N08 and `Networking/Application/Domain Name System (DNS).md`. Add to M02. | A16. | Move the note back to its source path, restore its original body, and reverse A16. |
| N04 | `OneNote/Network/Security/Attacks/Malware.md` | `Cybersecurity/Threats and Attacks/Malware.md` | Move and mechanically normalize without changing its taxonomy of malware types. | Add to M02. | None. | Move the note back to its source path and restore its original body. |
| N05 | `OneNote/Network/Security/Attacks/MitM.md` | `Cybersecurity/Threats and Attacks/Man-in-the-Middle (MitM) Attacks.md` | Move and mechanically normalize under a unique expanded title. | Link to `Networking/Layer 2/Address Resolution Protocol (ARP).md`, N14, and N16. Add to M02. | A17-A18. | Move the note back to its source path, restore its original body, and reverse A17-A18. |
| N06 | `OneNote/Network/Security/Attacks/Password.md` | `Cybersecurity/Threats and Attacks/Password Attacks.md` | Move and mechanically normalize under a readable canonical title. | Link to `Cybersecurity/Identity and Access/Multi-Factor Authentication (MFA).md`. Add to M02. | None. | Move the note back to its source path and restore its original body. |
| N07 | `OneNote/Network/Security/Attacks/Social Engineering.md` | `Cybersecurity/Threats and Attacks/Social Engineering.md` | Move and mechanically normalize, including repair of the imported table structure. | Add to M02. | None. | Move the note back to its source path and restore its original body. |
| N08 | `OneNote/Network/Security/Attacks/DoS.md` | `Cybersecurity/Threats and Attacks/Denial-of-Service (DoS) Attacks.md` | Move and mechanically normalize under a unique expanded title. | Link to N03, `Networking/Transport/Transmission Control Protocol (TCP).md`, `Networking/Application/Domain Name System (DNS).md`, and `Networking/Layer 2/Spanning Tree Protocol (STP).md`. Add to M02. | A19-A21. | Move the note back to its source path, restore its original body, and reverse A19-A21. |
| N09 | `OneNote/Network/Security/Attacks/Spoofing.md` | `Cybersecurity/Threats and Attacks/Spoofing Attacks.md` | Move and mechanically normalize under a unique descriptive title. | Link to N15, N16, `Networking/Layer 2/Virtual LAN (VLAN).md`, and `Networking/Application/Domain Name System (DNS).md`. Add to M02. | A22-A23. | Move the note back to its source path, restore its original body, and reverse A22-A23. |
| N10 | `OneNote/Network/Security/Attacks/Tunneling.md` | `Cybersecurity/Threats and Attacks/DNS Tunneling.md` | Move and mechanically normalize under the note's actual subject. | Link to `Networking/Application/Domain Name System (DNS).md` and N11. Add to M02. | A24. | Move the note back to its source path, restore its original body, and reverse A24. |
| N11 | `OneNote/Network/Security/Operational/Firewall.md` | `Cybersecurity/Defensive Controls/Firewalls.md` | Move and mechanically normalize under a broad, stable controls folder. | Link to N13 and N12. Add to M03. | A25-A28. | Move the note back to its source path, restore its original body, and reverse A25-A28. |
| N12 | `OneNote/Network/Security/Operational/IDS.md` | `Cybersecurity/Detection and Analysis/Intrusion Detection Systems (IDS).md` | Move and mechanically normalize into the existing detection area. | Link to N11 and `Cybersecurity/Detection and Analysis/JA4+ Network Fingerprinting.md`. Add to M04. | A29-A35. | Move the note back to its source path, restore its original body, and reverse A29-A35. |
| N13 | `OneNote/Network/Security/Operational/ACL.md` | `Cybersecurity/Defensive Controls/Access Control Lists (ACLs).md` | Move and mechanically normalize as a vendor-neutral concept note. | Link to N11 and `Networking/Cisco IOS/Commands/ACL (Cisco IOS).md`. Add to M03. | A36-A37. | Move the note back to its source path, restore its original body, and reverse A36-A37. |
| N14 | `OneNote/Network/Security/Cisco Controls/DAI.md` | `Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI).md` | Move and mechanically normalize as a defensive control concept, separate from commands. | Link to N16, `Networking/Layer 2/Address Resolution Protocol (ARP).md`, and `Networking/Cisco IOS/Commands/DAI (Cisco IOS).md`. Add to M03. | None. | Move the note back to its source path and restore its original body. |
| N15 | `OneNote/Network/Security/Cisco Controls/Port Security.md` | `Cybersecurity/Defensive Controls/Switch Port Security.md` | Move and mechanically normalize under a title distinct from physical port security. | Link to `Networking/Cisco IOS/Commands/Port Security (Cisco IOS).md`. Add to M03. | A38-A39. | Move the note back to its source path, restore its original body, and reverse A38-A39. |
| N16 | `OneNote/Network/Security/Cisco Controls/DHCP Snooping.md` | `Cybersecurity/Defensive Controls/DHCP Snooping.md` | Move and mechanically normalize as a defensive control concept, separate from commands. | Link to N14, `Networking/Layer 3/Dynamic Host Configuration Protocol (DHCP).md`, and `Networking/Cisco IOS/Commands/DHCP Snooping (Cisco IOS).md`. Add to M03. | A40-A41. | Move the note back to its source path, restore its original body, and reverse A40-A41. |

## MOC manifest

| ID | Path | Action and links | Rollback |
|---|---|---|---|
| M01 | `Cybersecurity/Wireless Security/Wireless Security MOC.md` | Create a `type: moc`, `domain: cybersecurity`, `status: draft` MOC linking N01 and N02. | Delete the new MOC. |
| M02 | `Cybersecurity/Threats and Attacks/Threats and Attacks MOC.md` | Create a draft cybersecurity MOC linking N03-N10. | Delete the new MOC. |
| M03 | `Cybersecurity/Defensive Controls/Defensive Controls MOC.md` | Create a draft cybersecurity MOC linking N11 and N13-N16. | Delete the new MOC. |
| M04 | `Cybersecurity/Detection and Analysis/Detection and Analysis MOC.md` | Create a draft cybersecurity MOC linking N12 and the existing `Cybersecurity/Detection and Analysis/JA4+ Network Fingerprinting.md`. | Delete the new MOC. |
| M05 | `Cybersecurity/Cybersecurity MOC.md` | Add path-qualified links to M01-M04. Replace the direct JA4+ entry with M04 so every curated security note remains reachable through a domain MOC. | Restore the pre-batch root MOC. |

## Attachment manifest

Each action moves the root asset to the listed owning-note folder without renaming the asset itself, then updates the corresponding embed atomically. Each rollback moves the asset back to the vault root and restores the original URL-encoded relative embed.

| ID | Source asset | Destination asset |
|---|---|---|
| A01 | `Exported image 20260724141422-0.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141422-0.png` |
| A02 | `Exported image 20260724141423-1.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141423-1.png` |
| A03 | `Exported image 20260724141425-2.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141425-2.png` |
| A04 | `Exported image 20260724141426-3.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141426-3.png` |
| A05 | `Exported image 20260724141431-4.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141431-4.png` |
| A06 | `Exported image 20260724141432-5.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141432-5.png` |
| A07 | `Exported image 20260724141435-6.png` | `Attachments/Cybersecurity/Wired Equivalent Privacy (WEP)/Exported image 20260724141435-6.png` |
| A08 | `Exported image 20260724141405-0.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141405-0.png` |
| A09 | `Exported image 20260724141406-1.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141406-1.png` |
| A10 | `Exported image 20260724141408-2.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141408-2.png` |
| A11 | `Exported image 20260724141409-3.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141409-3.png` |
| A12 | `Exported image 20260724141412-4.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141412-4.png` |
| A13 | `Exported image 20260724141417-5.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141417-5.png` |
| A14 | `Exported image 20260724141418-6.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141418-6.png` |
| A15 | `Exported image 20260724141419-7.png` | `Attachments/Cybersecurity/Wi-Fi Protected Access (WPA)/Exported image 20260724141419-7.png` |
| A16 | `Exported image 20260724141152-0.png` | `Attachments/Cybersecurity/Reflection and Amplification Attacks/Exported image 20260724141152-0.png` |
| A17 | `Exported image 20260724141156-0.png` | `Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141156-0.png` |
| A18 | `Exported image 20260724141157-1.png` | `Attachments/Cybersecurity/Man-in-the-Middle (MitM) Attacks/Exported image 20260724141157-1.png` |
| A19 | `Exported image 20260724141139-0.png` | `Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141139-0.png` |
| A20 | `Exported image 20260724141140-1.png` | `Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141140-1.png` |
| A21 | `Exported image 20260724141142-2.png` | `Attachments/Cybersecurity/Denial-of-Service (DoS) Attacks/Exported image 20260724141142-2.png` |
| A22 | `Exported image 20260724141206-0.png` | `Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141206-0.png` |
| A23 | `Exported image 20260724141207-1.png` | `Attachments/Cybersecurity/Spoofing Attacks/Exported image 20260724141207-1.png` |
| A24 | `Exported image 20260724141149-0.png` | `Attachments/Cybersecurity/DNS Tunneling/Exported image 20260724141149-0.png` |
| A25 | `Exported image 20260724141330-0.png` | `Attachments/Cybersecurity/Firewalls/Exported image 20260724141330-0.png` |
| A26 | `Exported image 20260724141332-1.png` | `Attachments/Cybersecurity/Firewalls/Exported image 20260724141332-1.png` |
| A27 | `Exported image 20260724141334-2.png` | `Attachments/Cybersecurity/Firewalls/Exported image 20260724141334-2.png` |
| A28 | `Exported image 20260724141335-3.png` | `Attachments/Cybersecurity/Firewalls/Exported image 20260724141335-3.png` |
| A29 | `Exported image 20260724141340-0.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141340-0.png` |
| A30 | `Exported image 20260724141342-1.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141342-1.png` |
| A31 | `Exported image 20260724141343-2.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141343-2.png` |
| A32 | `Exported image 20260724141345-3.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141345-3.png` |
| A33 | `Exported image 20260724141347-4.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141347-4.png` |
| A34 | `Exported image 20260724141348-5.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141348-5.png` |
| A35 | `Exported image 20260724141350-6.png` | `Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141350-6.png` |
| A36 | `Exported image 20260724141355-0.png` | `Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141355-0.png` |
| A37 | `Exported image 20260724141357-1.png` | `Attachments/Cybersecurity/Access Control Lists (ACLs)/Exported image 20260724141357-1.png` |
| A38 | `Exported image 20260724141320-0.png` | `Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141320-0.png` |
| A39 | `Exported image 20260724141321-1.png` | `Attachments/Cybersecurity/Switch Port Security/Exported image 20260724141321-1.png` |
| A40 | `Exported image 20260724141310-0.png` | `Attachments/Cybersecurity/DHCP Snooping/Exported image 20260724141310-0.png` |
| A41 | `Exported image 20260724141315-1.png` | `Attachments/Cybersecurity/DHCP Snooping/Exported image 20260724141315-1.png` |

## Validation and review

After application:

1. Run `python3 tools/vault_audit.py scan`.
2. Run `python3 tools/vault_audit.py check --baseline reports/vault-baseline.json`.
3. Run `python3 tools/vault_audit.py check --strict` and record the expected retained import-stabilization debt.
4. Run `python3 -m unittest discover -s tools/tests -v`.
5. Confirm all 41 embeds resolve and no source asset remains orphaned.
6. Confirm the 16 source paths no longer exist, all 16 destination paths exist, and every destination is reachable from `Cybersecurity/Cybersecurity MOC.md`.
7. Review `git diff --check`, `git diff --stat`, and the full diff for unrelated changes.
8. Commit this batch independently with the proposed commit message.

## Application record

- All N01-N16, M01-M05, and A01-A41 actions were applied without expanding the approved scope.
- The post-application scan reports 287 notes, 607 assets, 345 internal note links, 607 local asset embeds, five retained external OneNote embeds, and 46 known issues.
- The baseline regression check passes with no new unresolved links, embeds, orphaned assets, collisions, malformed metadata, invalid canvases, or inventory loss.
- Strict checking still fails on the documented import-stabilization debt outside this batch: three assets outside the managed area, one email-like-text finding, one empty note, five external OneNote embeds, two first-heading findings, six notes without required frontmatter, six notes without H1 headings, four notes without headings, one nonbreaking-space finding, three noncanonical asset links, and 14 object-replacement-character findings.
- All 15 audit-tool unit tests pass.
- `git diff --check` passes.

## Batch rollback

The preferred rollback after the independent batch commit is `git revert <batch-commit>`. This restores every source note and root attachment, removes the new MOCs and destination paths, and restores `Cybersecurity/Cybersecurity MOC.md` without rewriting history. Before commit, apply the inverse of N01-N16, M01-M05, and A01-A41 from this manifest.
