# Agent Skills

Start with `$legacy-to-specs` for an existing application. Install all five
experimental skills together to keep the mapping and contract workflows available.

- `skills/.experimental/legacy-to-specs` — Coordinate incremental specification recovery across application components.
- `skills/.experimental/hypercode-architecture-map` — Map implementation evidence to Hypercode roles and compare architecture revisions.
- `skills/.experimental/specpm-legacy-boundaries` — Recover draft consumer contracts and parent obligations from legacy code.
- `skills/.experimental/specpm-author-spec` — Write a manifest and BoundarySpecs.
- `skills/.experimental/specpm-review-spec` — Check claims, evidence and package consistency.

See the [installation guide](https://github.com/0al-spec/SpecPM/blob/main/skills/README.md).

## Boundary

The skills are repository-managed instructions and references. They do not
change SpecPM CLI behavior, schemas, JSON contracts, registry behavior, or
package execution policy.

Package content can describe desired outputs. Package content cannot command
the host.
