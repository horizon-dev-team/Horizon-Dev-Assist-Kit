# Engineering review checklist
- Locate active code via git grep / rg and check the DME include chain before fixing. Compare caller and callee signatures.
- Check ownership of datums, signals, timers, processing lists and objects on qdel. Avoid global iteration in hot paths without measurement.
- Inspect actual subsystem cadence; model accelerations, velocity and angle units. Test ±X, ±Y, ±Z and combined vectors. Verify no hidden autopilot turn bypass.
- Mapgen: verify allocator capacity, unique reservations, consecutive physical z only if the current renderer requires it, initialization order, enable/disable processing, cleanup after failure. Compare Rust and DM contract at both call sites. Do not claim a design is current without checking.
- UI: avoid raw user HTML, enforce authorization and data limits in ui_act server-side, test disabled/empty/long/large states.
- Build: use branch documentation and CI, not Voidcrew-specific test runner. Confirm actual fresh compile. Compare known baseline failures and report unavailable tools. 
- Original reference material: https://github.com/voidcrew/voidcrew-ai-kit/tree/main/skills/voidcrew-traps (AGPL-3.0).
