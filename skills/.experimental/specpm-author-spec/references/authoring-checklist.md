# SpecPM Authoring Checklist

## Minimal Layout

```text
specpm.yaml
specs/<package-or-boundary>.spec.yaml
evidence/      optional
foreign/       optional
```

Use the repository's existing layout if present. Prefer lowercase `specs/` for
new work to avoid case-sensitive filesystem surprises.

## `specpm.yaml` Skeleton

```yaml
apiVersion: specpm.dev/v0.1
kind: SpecPackage
metadata:
  id: example.package
  name: Example Package
  version: 0.1.0
  summary: Short package summary.
  license: MIT
  authors:
    - name: Example Team
specs:
  - path: specs/example.package.spec.yaml
index:
  provides:
    capabilities:
      - example.capability
    intents:
      - intent.example.capability
  requires:
    capabilities: []
compatibility:
  platforms:
    - any
  languages:
    - python
keywords:
  - example
foreignArtifacts: []
```

## `BoundarySpec` Skeleton

```yaml
apiVersion: specpm.dev/v0.1
kind: BoundarySpec
metadata:
  id: example.package
  title: Example Package Boundary
  version: 0.1.0
  status: draft
  authors:
    - name: Example Team
intent:
  summary: What reusable intent this package carries.
scope:
  boundedContext: example
  includes:
    - Specific in-scope behavior.
  excludes:
    - Specific out-of-scope behavior.
provides:
  capabilities:
    - id: example.capability
      role: primary
      summary: What this capability enables.
      intentIds:
        - intent.example.capability
requires:
  capabilities: []
interfaces:
  inbound: []
  outbound: []
constraints: []
effects:
  sideEffects: []
evidence: []
provenance:
  sourceConfidence:
    intent: medium
    boundary: medium
    behavior: low
implementationBindings: []
```

## Evidence Guidance

Prefer evidence that a reviewer can inspect:

- CLI help, command docs, or tests for command surfaces.
- Public API files for importable functions/classes.
- Workflows for CI/deployment contracts.
- Examples and fixtures for package behavior.
- PRD/Workplan/RFC documents for intentional boundaries.

Avoid unsupported claims such as "production-ready", "secure", or "complete"
unless the repository evidence directly supports them.

Evidence `supports` entries should reference real targets in the BoundarySpec:
capability IDs, constraint IDs, interface IDs, effect IDs, implementation
binding IDs, foreign artifact IDs, or explicitly supported structural fields
such as `intent.summary`, `scope.includes`, and `provides.capabilities`.
Do not point BoundarySpec evidence at fields that only exist in the manifest,
such as `metadata.license`.

Keep IDs unambiguous across document sections. Do not reuse the same id for an
evidence entry and a constraint, interface, effect, implementation binding, or
foreign artifact.

## Capability IDs

Use lowercase dotted IDs:

```text
domain.area.action
specpm.package.validate
specpm.registry.public_static_index
```

Keep IDs stable, specific, and reviewable. Do not use natural-language
sentences as IDs.

## Intent IDs

Use `intentIds` only for package-neutral canonical user needs that the
capability clearly satisfies.

Good:

```text
intent.document_conversion.email_to_markdown
intent.identity.enterprise_sso
intent.authorization.rbac
```

Do not use package, repository, or publisher names as the `intent.*` authority.
Those belong in package metadata and capability IDs.

When `index.provides.intents` is present in `specpm.yaml`, keep it as an exact
summary of the BoundarySpec capability `intentIds`. Do not add an intent to the
manifest unless a concrete `provides.capabilities[].intentIds` mapping backs it,
and do not omit a declared capability intent from the manifest summary.

## Validation Commands

```bash
PYTHONPATH=src python3 -m specpm.cli validate . --json
PYTHONPATH=src python3 -m specpm.cli inspect . --json
PYTHONPATH=src python3 -m specpm.cli pack . -o /tmp/package.specpm.tgz --json
specpm validate <package-dir> --json
```

For PRs to external repositories, include a short motivation paragraph, state
that runtime package behavior is unchanged when applicable, and explain whether
a changeset or version bump is required.
