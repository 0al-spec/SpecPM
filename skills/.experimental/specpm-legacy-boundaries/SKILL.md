---
name: specpm-legacy-boundaries
description: "Recover reviewable SpecPM BoundarySpec drafts from legacy code using a Hypercode architecture map. Use for incremental specification of existing applications or subsystems, including consumer contracts, parent assembly obligations, conflicts, and evidence."
---

# SpecPM Legacy Boundaries

Recover contracts that let a consumer judge and use an existing component without reading its implementation. Begin with one bounded capability and its significant parts; expand through the application after reviewing that pilot. Specification recovery does not authorize application fixes, acceptance, or publication.

## Tool availability

Check `hypercode --help` or an explicitly provided executable. For installation see [the Hypercode guide](https://github.com/0al-spec/Hypercode#readme).
Check `specpm --help` or an explicitly provided executable. For installation see [the SpecPM guide](https://github.com/0al-spec/SpecPM#readme).
If a tool is missing, continue source review, report the exact checks left unrun and keep the result provisional. Ask before installing dependencies. Never assume a sibling checkout.

## Keep three decisions separate

- **Origin:** observed behavior, stated product requirement, or inferred integration obligation.
- **Acceptance:** draft versus requirements accepted by the responsible owner.
- **Evidence:** source reading, conditional derivation, structural validation, or execution against identified artifacts.

Legacy quirks may be expressed as draft `MUST` constraints. Preserve their origin and profile, and expose conflicts with product goals or other contracts. Do not weaken a desired requirement to make existing code conform. A precise draft requirement is neither accepted nor proven merely because it uses normative wording.

## 1. Pin the boundary and baseline

Identify the consumer, its question/goal, HC root, relevant profiles, and output location. Reuse an existing map; apply `hypercode-architecture-map` when available for creation or simplification. Otherwise consult the current Hypercode syntax. HC nesting describes composition, not execution order, data flow, or arbitrary graph edges. One logical role can have multiple implementations and profile differences.

Record source revision and dirty/untracked state, identities of maps and implementation files actually examined, and tool/schema identities. Hash dirty or untracked inputs; HEAD alone does not identify them. Preserve unrelated work. For evidence outside the package, keep permitted snapshots or precise excerpts with original paths, symbols, and full-file digests. Bindings to copied files must retain their original implementation identity. Recheck relevant identities before finishing; report changes or re-extract affected claims.

## 2. Allocate goals from the root

For each consumer goal, identify the parent's observable obligation and assign contributions to children or another boundary. Explain non-applicability; an excluded obligation still needs an owner or an explicit unknown. Do not impose a parent guarantee on a child whose interface cannot provide it.

Keep observed constraints and desired requirements distinguishable, including unresolved desired requirements. Scope claims to analyzed entrypoints and profiles; a read-only helper does not prove application-wide immutability.

## 3. Recover significant boundaries from leaves upward

Apply `specpm-author-spec` when available for packaging guidance. Check the current RFC, executable validator/schema, and maintained examples rather than copying a skill skeleton as the format authority. Keep unsupported review annotations in a companion matrix instead of inventing SpecPM fields.

For each meaningful node, capture intent, includes/excludes, provided/required capabilities, interfaces, preconditions, outputs, errors/absence, effects, constraints, evidence, bindings, and provenance. Include units, coordinate spaces, ownership, freshness, lifecycle, and profile differences when they affect correct use. For external effects distinguish request, handoff, observed completion, cancellation/failure, and cleanup; specify payload lifetime across asynchronous handoff. Keep observable thresholds; omit algorithms/private types unless the consumer needs them. Record inline policy decisions as implementation observations and possible later refactoring candidates.

Treat each significant HC node as a candidate boundary, not an automatic package. Group related specs by ownership, consumers, versioning, and reuse. Fold decorative leaves into their enclosing contract. Keep stable claim IDs and connect constraints to specific evidence.

## 4. Review compatibility and parent assembly

Compare child outputs with the inputs/preconditions they serve. The parent must state obligations not guaranteed by individual children: adapting coordinates/data, synchronizing identities and freshness, maintaining lifecycle, propagating failures, and selecting compatible profiles.

Maintain a compact matrix:

`consumer question → draft obligation → child contribution → assembly assumption → pinned binding → evidence level → conflict/unknown → owner decision`

Walk relevant normal, boundary, empty/invalid, cancellation, and profile/source-change scenarios. Distinguish source facts, conditional deductions, and unobserved runtime behavior. Read [claim-review.md](references/claim-review.md) when choosing evidence labels, reviewing conflicts, or deciding whether a contract is sufficient.

Stop adding detail when the consumer can determine inputs, outcomes, prerequisites, effects, limits, and integration duties without implementation bodies. Explicit unknowns can make a draft reviewable; they do not establish fitness or conformance. Report unresolved blockers to that decision.

## 5. Validate and hand off for review

Run available SpecPM structural validation and HC parse/validation for analyzed profiles. Record commands, cwd, tool identity, exit codes, and full diagnostics. Correct format/path errors; explain unresolved dependencies and warnings without deleting real obligations just to obtain a clean report.

Structural success does not validate implementation semantics. Test source is a declared expectation; a test pass needs an identified run artifact. Hand calculations are analytical witnesses. Create/run application tests only when requested; disclose unavailable runtime evidence.

Deliver draft package(s), baseline identity, claim/scenario matrix, validation record, and concrete review decisions. Mark newly recovered specs `metadata.status: draft`; preserve existing acceptance unless authorized to change it. Review may accept, revise, defer, or reject individual requirements; runtime evidence and application fixes are separate tasks.

For later source changes or PR analysis, pin comparable base/head baselines, re-extract affected boundaries, and revisit dependent parent obligations. Invalidate affected evidence; do not rewrite accepted requirements to match changed behavior automatically. Report map-only edits separately from code changes and record unmapped relations as unknown.
