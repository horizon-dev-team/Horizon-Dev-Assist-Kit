---
name: dmm-mapping
description: Inspect, render, validate, convert and make targeted edits to existing Horizon SS13 DMM/TGM maps; create only technical test fixtures and basic placeholders. Never create finished gameplay maps or redesign layouts.
---

# Restricted mapping workflow
**Hard scope:** do not create finished playable maps, ruins, stations, ships, or redesign existing layouts. Only targeted existing map fixes, object replacement/movement, conversions, adaptation and minimal technical placeholders/test fixtures. Escalate expanded scope to a human mapper.
1. Inspect map and current git diff, identify affected coordinates/Z levels and exact intended change. Preserve unrelated tiles, key format, areas and mapper edits.
2. Verify all object/turf/area typepaths and var overrides against the current DME. Confirm template dimensions and multi-Z ordering.
3. Render before and after using SpacemanDMM; run mapmerge/maplint according to available game tools. Check doors, access, walkability, orientation, cable/atmos infrastructure as relevant. Review actual images. 
4. Work with existing maps only; do not use crop/export as a shortcut to make finished levels. For placeholders keep minimal geometry and clearly identify purpose.
5. Run checks against current Horizon behaviors. Script findings are heuristics, not truth; validate false positives in code. Report missing renderer/compiler and regression risks.
 
From game checkout root, use bundled scripts by their actual installed path:
- `python <skill>/scripts/dmm_tools.py --which` finds dmm-tools and dreamchecker on PATH or DMM_TOOLS.
- `python <skill>/scripts/dmm_tools.py minimap <existing-map.dmm>` render (use --help to verify options).
- `python <skill>/scripts/check_directions.py <map.dmm>` inspect object orientations.
- `python <skill>/scripts/map_stats.py <subcommand> ...` see script docstring; use read-only bbox/stats/lint or local inspection crop.
- `python <skill>/scripts/power_audit.py <map.dmm>` inspect wiring (heuristic).
Requires Python 3.11+, game tools/mapmerge2, bidict and Pillow where used. No auto-download or execution of unknown binaries.
