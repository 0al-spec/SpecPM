---
name: hypercode-architecture-map
description: "Create, iteratively simplify, and compare source-grounded application architecture maps in Hypercode (.hc/.hcs). Use for application mapping, architectural map refactoring, and architecture-focused pull-request review across languages and platforms."
---

# Hypercode Architecture Map

Produce a compact, reviewable composition with implementation evidence. Mapping does not authorize code changes or publishing review comments.

## Tool availability

Check `hypercode --help` or an explicitly provided executable. For installation see [the Hypercode guide](https://github.com/0al-spec/Hypercode#readme).
If a tool is missing, continue source review, report the exact checks left unrun and keep the result provisional. Ask before installing dependencies. Never assume a sibling checkout.

## Model boundary

- `.hc`: one root for the agreed scope, responsibility names, nesting, optional `.class` and `#id`. Composition does not imply execution order, data flow, inheritance, or arbitrary graph edges.
- Choose a useful abstraction level; a role can span multiple implementations. State omissions rather than inventorying every file/type/view.
- `.hcs`: properties, contextual differences, source bindings. Domain semantics belong to the consumer; bindings are not executable imports.
- Algorithms/runtime decisions stay in code or its policy engine. CLI contexts do not automatically evaluate preferences or feature flags.

## Build and simplify in small passes

1. **Ground scope.** Inspect entrypoints, state owners, composition, shared capabilities, and existing maps. Record the source revision. Start with one representative component when establishing conventions; update an established map directly.
2. **Describe parts.** Use consistent granularity. Expand leaves when internals matter. Compare similar implementations at comparable depth; deliberate opaque boundaries may remain leaves.
3. **Remove redundant identity.** Prefer `Sampling` to `Sampling#sampling` or `Sampling.sampling`. Use class/id for meaningful distinctions or required durable identity. Preserve identities already used by tools.
4. **Factor commonality.** Declare shared properties once through type selectors; use ancestor selectors for distinct composition roles. Collapse alternatives for one logical component into one subtree with `.hcs` contexts. Independent responsibilities/instances remain separate. Shared roles do not prove shared code.
5. **Scale out.** Reuse this vocabulary for the application map. Describe shared capabilities once at this level and document consumers through evidence. Separate detailed maps when useful; `detail` is a navigation hint, not an include.

Make each pass reviewable: what changed, why, and whether behavior changed. Preserve unrelated names/order. Distinguish description corrections, proposed architecture, and actual code refactoring.

### Example: one component, contextual behavior

```hc
Application
  Preview
    Interaction
    Content
    Presentation
```

```hcs
Content:
  implementation: "SharedRenderer"
Presentation:
  boundary: "viewport"
@mode[embedded]:
  Presentation:
    boundary: "component"
```

Names are illustrative. Multiple implementations need not create multiple Preview nodes. Check supported Hypercode syntax before adding references, aliases, or predicates.

## Evidence and validation

- Bind roles to real repository-relative paths/symbols. Mark uncertainty and partial coverage; file existence does not prove semantic conformity.
- Run `hypercode parse map.hc` and `hypercode validate map.hc --hcs map.hcs`, with `--ctx key=value` for relevant profiles. Use supported contracts for required properties/types/ranges. Report syntax/cascade/contracts separately from code/runtime verification; disclose unavailable checks.
- Deliver `.hc`, minimal `.hcs`, and a short explanation of bindings, contexts, and assumptions. Mapping alone does not require application builds/tests.

## Pull-request review

Pin base/head revisions. Keep scope, vocabulary, granularity, contexts, and mapping procedure comparable. Apply map simplification to both sides so description changes do not masquerade as source changes.

Inspect source diff and surrounding composition. Separate source facts, inferred effects, and validation evidence. An unchanged map cannot establish unchanged code; unmapped relations are unknown, not absent.

For resolved comparison, emit both maps with the same supported IR version/contexts, then use `hypercode diff`. It compares declared IR, not code observations. Report affected roles/properties, source evidence, and unchecked implications. Publish only when explicitly authorized.

See [validation.md](references/validation.md) for a worked check.
