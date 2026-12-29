---
name: legacy-to-specs
description: "Coordinate Hypercode architecture mapping and SpecPM legacy boundary recovery for one application-wide or multi-component specification goal. Use for incremental source-grounded specification with shared coverage, review, and evidence tracking."
---

# Legacy to Specs

Turn an agreed application scope into a compact HC architecture map and reviewable SpecPM consumer contracts through small passes. This skill coordinates two specialist workflows; it does not replace their semantics or authoring guidance.

## Tool availability

Check `hypercode --help` or an explicitly provided executable. For installation see [the Hypercode guide](https://github.com/0al-spec/Hypercode#readme).
Check `specpm --help` or an explicitly provided executable. For installation see [the SpecPM guide](https://github.com/0al-spec/SpecPM#readme).
If a tool is missing, continue source review, report the exact checks left unrun and keep the result provisional. Ask before installing dependencies. Never assume a sibling checkout.

## Specialist routing

- Apply [hypercode-architecture-map](../hypercode-architecture-map/SKILL.md) to create, simplify, expand, or compare `.hc/.hcs` maps.
- Apply [specpm-legacy-boundaries](../specpm-legacy-boundaries/SKILL.md) to recover contracts, review parent assembly, and package evidence.
- Apply [specpm-author-spec](../specpm-author-spec/SKILL.md) to package draft contracts in the current schema.
- Apply [specpm-review-spec](../specpm-review-spec/SKILL.md) to check the resulting package against sources and report gaps. Keep accepted requirements and application code unchanged unless explicitly authorized.

Read each entrypoint when its pass is needed. Reuse established conventions and completed artifacts. If a required specialist is unavailable, report the missing dependency instead of silently replacing its workflow.

## One goal and one progress record

State the consumer/product goal, repository scope, relevant entrypoints/profiles, existing artifacts, and requested completion level. Default to **reviewable descriptive drafts** when acceptance or runtime conformance was not requested. Preserve source changes and existing acceptance decisions; identifying a defect does not authorize fixing it.

Keep a compact progress record beside the specifications, following repository layout. Include the goal, baseline identities, next subtree, completed passes, and coverage:

| HC role/path | Consumer / profiles | BoundarySpec or folded/excluded reason | Source/map baseline | Evidence / review state | Conflict / unknown / next action |
| --- | --- | --- | --- | --- | --- |

Distinguish folded, deliberately excluded, and unexplored roles. A source revision and a map revision are separate identities; pin dirty/untracked inputs as the specialists require. Record the mapping from roles to spec/claim IDs so later simplification remains traceable. HC nodes, BoundarySpec boundaries, and SpecPackage release boundaries need not correspond one-to-one.

## Incremental cycle

1. **Orient.** Read the application's current composition and goals. Establish a coarse map or inspect the existing one. Check map bindings against relevant source changes; an earlier structural pass does not establish freshness. Allocate product obligations to responsible roles, including obligations crossing subsystem boundaries.
2. **Pilot.** Choose one representative consumer-visible capability. Apply the architecture-map skill in small describe/simplify passes, then apply legacy-boundary recovery to that same source/map baseline. Review whether the abstraction and contracts answer the consumer's questions. Reuse a completed suitable pilot rather than restarting it.
3. **Expand.** Choose the next subtree by unanswered consumer questions, dependency relevance, and unresolved goal ownership. Expand only the useful architectural detail, recover significant child boundaries upward, and add parent assembly obligations. Update coverage after each pass with what changed, why, validation performed, and remaining decisions.
4. **Reconcile.** Check application goals and interactions across covered boundaries. Keep observed behavior, desired requirements, and inferred obligations distinguishable. Preserve profile differences and legacy conflicts instead of averaging them into a false universal promise. Pass discovered boundary mistakes back to mapping, then revisit affected contracts and parent claims.
5. **Close the agreed scope.** Deliver the maps, package(s), shared coverage/claim matrices, baseline identities, validation records, and concrete review backlog. Report draft coverage, acceptance, and runtime evidence separately.

Each iteration should end with a reviewable result and a named next boundary. Continue through the agreed scope; routine uncertainty becomes an explicit unknown with an owner, rather than an excuse to stop the whole effort. Keep unresolved prerequisite choices visible when dependent work cannot proceed.

## Completion and continuation

Draft coverage is complete when agreed entrypoints/profiles are represented, each significant role has a consumer contract or justified folding/exclusion, and relevant parent/cross-boundary obligations have evidence or explicit conflicts/unknowns. Unexplored in-scope behavior remains outstanding. Structural checks must be recorded with their limits and explained remaining diagnostics.

This establishes a reviewable description, not fitness or conformance. If the requested goal also requires accepted requirements or execution evidence, keep those conditions outstanding until actually satisfied. Application refactoring, testing, acceptance, and publication follow their own authorized scope.

On continuation, read the progress record and actual source state. Resume the next useful pass; invalidate changed evidence and revisit dependent parent obligations. For PR analysis, use comparable pinned base/head maps and contracts, and distinguish description-only changes from implementation changes. Do not rewrite accepted requirements merely to match a new implementation.

See [coverage.md](references/coverage.md) for a worked check.
