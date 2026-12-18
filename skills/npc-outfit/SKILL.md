---
name: npc-outfit
description: Assemble or modify NPC outfits using existing Horizon/TG clothing assets, validate typepaths and worn appearance; use for visual NPC outfit configuration.
---

# NPC outfit assembly
1. Identify the actual outfit consumer (visual-only snapshot or real equipping) and confirm code path. Real NPCs use the same organism systems as players.
2. Clarify role, silhouette and visual brief. Use existing assets; new final sprites and visual concept changes require approval.
3. Search existing outfit datums, clothing definitions and custom _horizon objects. Verify typepaths, inheritance, slots, icon_state/worn_icon_state, colors, coverage and face visibility.
4. Check inhand and worn visuals separately; inspect all relevant directions. Use the bundled extractor for first-frame previews; it is not a full worn composite or animation.
5. For actual equipment also verify protection, storage, implants, weapon behavior and balance. No hidden artificial health or NPC-only shortcuts.
6. Wire into the verified consumer and test actual NPC spawn. Report visual evidence and missing verification.
`python skills/npc-outfit/tools/extract_dmi.py path/to/icon.dmi --list` (use the actual installed skill path). Pillow required.
