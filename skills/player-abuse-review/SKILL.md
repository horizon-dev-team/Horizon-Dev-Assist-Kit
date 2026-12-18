---
name: player-abuse-review
description: Review Horizon gameplay, machines, NPCs, persistent ships, planet POIs, rewards, trade, research and resource systems for unintended player exploits and lifecycle bugs.
---

# Player abuse review
List the assumptions of a feature: location, ownership, permissions, infrastructure, input, time, rewards, persistence and cleanup. Trace code, not hypothetical defenses.
For each category, verify expected behavior and find accepted failure modes:
- Destruction/reconstruction: missing or replaced fixtures, moved machinery, dismantling, repair, power loss, atmos changes.
- Movement: carrying, teleport, shuttle relocation, moving between Z levels, crossing boundaries, leaving POIs, unload/reload.
- Ownership and concurrency: multiple users interacting at once, stale UI, changing faction/crew, disconnect, admin deletion, race between check and grant.
- Economy: repeat payouts, duplication, stock restoration on save/load, transfers, inventory full, cancellation, negative input, exploit of low-risk loops.
- Persistence: seasonal timers, restart/reconnect, abandoned ships, regeneration with players/items present, rollback, occupied zones.
- NPC: same organism/medical limitations as players; do not make artificial exceptions to avoid fixing interactions.
- Progression: faction unlocks, traded artifacts, research retries, unique resources; verify intended access, do not call a deliberate rare find an exploit.
For each finding document reproduction preconditions, impacted invariants, evidence, severity, proposed mitigation, regression test and unresolved decisions. Do not introduce unapproved balance or design changes. Use safe local test fixtures, not a live server. Distinguish intended emergent gameplay from violations.
