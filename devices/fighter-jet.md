> Handbook device brief for the org [`fighter-jet`](https://github.com/international-squirrel-machines/fighter-jet) repo. Program paths below link to that repository. Weapons boundary: stores-integration only.

# Fighter Jet (ISM-FJ-1 “Nutcracker”)

Official ISM air-vehicle design program. The bay KiCad board and OpenSCAD shell are **one electrical/mechanical slice**, not the whole device.

## Form factor
Single-seat, twin-engine (baseline), single-fin multirole fighter. Industrial Warp-era lines; ISM squirrel badge on the vertical stabilizer. Original geometry — not a replica of any specific aircraft.

## Program areas (in-repo)
| Area | Path |
|------|------|
| Diagrams / blueprints | [`fighter-jet/diagrams/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/diagrams/) (cite `ISM-FJ-DWG-*`) |
| Flight Lab parameters | [`fighter-jet/parameters/ism-fj-1.ismfj-params`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/parameters/ism-fj-1.ismfj-params) (#88) |
| Flight Lab interfaces | [`fighter-jet/interfaces/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/interfaces/) (YAML + `bay-io.ismfj-iface`) |
| Materials | [`fighter-jet/materials/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/materials/) |
| Mechanical | [`fighter-jet/mechanical/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/mechanical/) |
| Hydraulics / EHA | [`fighter-jet/hydraulics/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/hydraulics/) |
| Fly-by-wire | [`fighter-jet/flight-controls/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/flight-controls/) |
| Avionics | [`fighter-jet/avionics/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/avionics/) |
| Sensors & stores integration (fictional; stores = mass/SAFE/INHIBIT only) | [`fighter-jet/sensors-weapons/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/sensors-weapons/) |
| Research notes | [`fighter-jet/docs/research/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/docs/research/) (comparative survey #95) |
| Viability / geometry | [`fighter-jet/docs/viability.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/viability.md), [`fighter-jet/geometry/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/geometry/) |
| Tooling | [`fighter-jet/tooling/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/tooling/) (#106) — fab-ready study STL/STEP/BOM |
| Firmware (bay I/O) | [`fighter-jet/firmware/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/firmware/) (#84) |
| BOM / assembly / validation | [`fighter-jet/docs/bom/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/docs/bom/), [`assembly-notes.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/assembly-notes.md), [`validation.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/validation.md) (#78) |
| Bay/study educational BOM | [`fighter-jet/docs/bom.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/bom.md), [`assembly.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/assembly.md) (#85 Gerbers follow-on) |
| Product decisions (FROZEN 2026-11-17) | [`fighter-jet/docs/decisions.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/decisions.md) |
| Bay PCB | [`fighter-jet/kicad/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/kicad/) |
| Bay fab (study Gerbers) | [`fighter-jet/fab/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/fab/) |
| Study shell + STL | [`fighter-jet/shell/`](https://github.com/international-squirrel-machines/fighter-jet/tree/main/shell/) |

## ICD freeze (Rev A)
Pinned interface list: [`fighter-jet/docs/icd-freeze.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/icd-freeze.md) · manifest [`schema-manifest.yaml`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/interfaces/schema-manifest.yaml). Key renames require Rev B.

## Branding
Warm grays / soft browns; single accent TBD. See [branding](../branding.md).

## Product decisions (FROZEN 2026-11-17)

**FROZEN baselines:** [`fighter-jet/docs/decisions.md`](https://github.com/international-squirrel-machines/fighter-jet/blob/main/docs/decisions.md) (D1–D5 approved). Soft #79/#80 = Steve’s lane (inquire gates stay unticked).

1. Twin vs single engine
2. Empty-weight / scale class (conceptual full-size vs study-only)
3. All-composite wing box vs hybrid Al-Li + CFRP
4. All-moving HT vs separate elevator
5. Gear retract: electric vs EHA
6. FCC quadruplex vs triplex
7. Clean bay / EW pallet vs reserved mass placeholder (no gun/fire-control design)
8. Accent color for livery and HUD chrome

## Weapons boundary
Stores / weapons in-program = **mass / footprint / SAFE / INHIBIT** placeholders only. Bay board has no stores fire channels. **No** seekers, guidance, munition propulsion, warheads, fuzing, or arming.
