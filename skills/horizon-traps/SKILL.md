---
name: horizon-traps
description: Review and debug Horizon BYOND DM, TGUI, Rust integrations, Multi-Z rendering, orbital and map-generation systems; use before changing these systems or reviewing generated code.
---

# Horizon engineering checks
Read the project AGENTS.md first. Verify each claim on the current checkout; project branches diverge.
- Trace definitions, inheritance, override order and call sites (including lifecycle, signals, callbacks and cleanup). Verify default arguments, null, lists, units and direction conventions. Verify custom DME includes.
- Check every state transition and resource lifetime: deletion, reconnects, timers, concurrent operations, rollback. Do not mask failures with arbitrary null guards.
- For orbital behavior verify axes, yaw/pitch, ATAN2 convention, thrust vs nose, units, timestep, SAS and autopilot handoff. Test cardinal vectors and failure states.
- For Multi-Z check physical vs virtual z, allocation ownership and release, adjacency assumptions of render planes, z-1 consumers and ordering. Never change allocation or render invariants without confirming the actual branch.
- For Rust verify exported symbols, ABI, architecture, serialization, error paths, unload/cleanup and bounds. Test deterministic seed and failure recovery where relevant.
- For TGUI use boolean checks for numeric DM flags, static vs dynamic data, server-side authorization/validation, safe text rendering. Inspect actual rendered layout.
- For maps use dmm-mapping; no new finished maps. For visuals inspect DMI state/direction/frame and offsets/layering.
- For generated/ported code review activation, includes, referenced typepaths, performance per tick and lifecycle. Report build/test/playtest separately.

See [engineering review checklist](references/review.md) for branch-specific investigations. The upstream references are background, not authoritative for Horizon.
