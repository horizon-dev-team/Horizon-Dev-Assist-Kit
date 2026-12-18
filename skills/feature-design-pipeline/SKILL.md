---
name: feature-design-pipeline
description: Design or plan Horizon gameplay features, review alternatives and balance, split complex changes into implementation packages, and coordinate approved multiagent delivery.
---

# Feature design pipeline
1. Define player experience, scope, non-goals and decision owner. Identify unknowns and ask only consequential questions. Keep approved design decisions separate from proposals.
2. Discover actual code paths and dependencies; document verified facts with file paths. Reuse existing systems.
3. Propose alternatives with tradeoffs. Prefer systemic gameplay and seasonal persistence. Discuss solo/crew access, interactions and failure conditions.
4. For balance, model relevant scenarios (new player, expert, solo/crew, long-running world). State assumptions, benchmark and sensitivity. No fixed 6-hour round or reputation-tier assumptions. Balance changes require approval.
5. Apply player-abuse-review before finalizing gameplay plans. Include tests and acceptance criteria.
6. If large, agree API, shared contracts and file ownership before independent packages. Explicitly request approval for architectural/design changes outside scope. Use separate worktrees when parallel work is enabled.
7. Implement only approved scope, integrate in order, review and verify. Report implementation, verification, playtest separately; no PR creation or merge.
Store approved game design in Mind-Maps, architecture in Core; temporary drafts and handoffs untracked. Small changes use only relevant steps.

Deliverable: decision log (approved/open), file-level plan, dependencies, tests, risks, and work packages if needed.
