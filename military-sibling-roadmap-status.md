> Migrated from private SW @ `1e7f6c9`. Device columns refer to org repos. Issue links remain historical SW references.

# Military sibling roadmap status (reconcile)

**Purpose:** GitHub roadmap issues for these devices still show unticked boxes even though boards / fab / BOM exist in-tree. This page is the **in-repo source of truth** until issue bodies are synced (agent token cannot `updateIssue`).

**Polish** remains open on every sibling (inquire-for-release). Soft is N/A for non-FJ siblings.

| Device | Issue | Design note | KiCad | Structural | Gerbers+STL | BOM/assembly | Polish |
|--------|-------|-------------|-------|------------|-------------|--------------|--------|
| [Warship](https://github.com/international-squirrel-machines/warship) | [#43](https://github.com/squirelworks/international-squirrel-machines/issues/43) | done | done | done | done | done | open |
| [Submarine](https://github.com/international-squirrel-machines/submarine) | [#44](https://github.com/squirelworks/international-squirrel-machines/issues/44) | done | done | done | done | done | open |
| [Aircraft carrier](https://github.com/international-squirrel-machines/aircraft-carrier) | [#45](https://github.com/squirelworks/international-squirrel-machines/issues/45) | done | done | done | done | done | open |
| [Gundam](https://github.com/international-squirrel-machines/gundam) | [#46](https://github.com/squirelworks/international-squirrel-machines/issues/46) | done | done | done | done | done | open |
| [Rocket](https://github.com/international-squirrel-machines/rocket) | [#41](https://github.com/squirelworks/international-squirrel-machines/issues/41) | done | done | done | done | done | open |
| [Satellite](https://github.com/international-squirrel-machines/satellite) | [#31](https://github.com/squirelworks/international-squirrel-machines/issues/31) | done | done | done | done | done | open |
| [Space station](https://github.com/international-squirrel-machines/space-station) | [#42](https://github.com/squirelworks/international-squirrel-machines/issues/42) | done | done | done | done | done | open |
| [Sonar](https://github.com/international-squirrel-machines/sonar) | [#40](https://github.com/squirelworks/international-squirrel-machines/issues/40) | done | done | done | done | done | open |

**Audit result (4a):** no missing design notes, structural docs, fab packages, or BOM/assembly files for the rows above. No new roadmap issues required — each device already has one. Remaining gap = **polish / inquire** (and GitHub checkbox sync).

**[Fighter jet](https://github.com/international-squirrel-machines/fighter-jet) (#85 / #78):** bay Gerbers + study BOM done; Soft #79/#80 blocked on Steve; product decisions in [`fighter-jet/docs/decisions.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/decisions.md) are **FROZEN 2026-11-17** (D1–D5).

## Weapons boundary
Stores-integration only across military siblings: mass/footprint or SAFE/INHIBIT / educational echo / civil habitat / hobby rocket / payload stubs as applicable. **No** guidance, seekers, munition propulsion, warheads, fuzing, arming, or weapon-protocol internals. Open non-export-controlled sources only.
