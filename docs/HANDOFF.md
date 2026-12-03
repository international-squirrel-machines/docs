# Consumer hardware handoff

## Storage

- The [storage range](https://github.com/squirelworks/international-squirrel-machines/blob/80413a16e998a8346da3adf542d6badb1a64caca/storage/README.md) includes carrier designs through SATA. SCSI [#236](https://github.com/squirelworks/international-squirrel-machines/pull/236) and SATA [#242](https://github.com/squirelworks/international-squirrel-machines/pull/242) landed. Functional bridge work remains tracked separately, including the SATA follow-up [#241](https://github.com/squirelworks/international-squirrel-machines/issues/241).
- Squirrel-ROM [#58](https://github.com/squirelworks/international-squirrel-machines/issues/58) and Squirrel-Floppy [#59](https://github.com/squirelworks/international-squirrel-machines/issues/59) share a [block-media contract](https://github.com/squirelworks/international-squirrel-machines/blob/80413a16e998a8346da3adf542d6badb1a64caca/storage/backend/README.md). Both product lines cover both of their variants.
- Optical, ROM cartridge, and flash-backed floppy have host file adapters. Physical floppy has an in-memory reference. Firmware and hardware transport integration remain open for all four variants. Host image semantics and physical device behavior are separate milestones.

## Open work

- Define reference hosts and transport constraints before committing to a physical-media controller or enclosure.
- Track UPS under [#29](https://github.com/squirelworks/international-squirrel-machines/issues/29). PSU Track A already has a fab-ready design.
- Keep device-specific follow-ups linked to their [roadmap entries](https://github.com/squirelworks/international-squirrel-machines/blob/80413a16e998a8346da3adf542d6badb1a64caca/docs/roadmap.md). The deferred appliance scope for microwave remains controls, user interface, and enclosure.
