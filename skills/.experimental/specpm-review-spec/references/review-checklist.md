# SpecPM Review Checklist

## Manifest Checks

- `apiVersion` and `kind` are correct.
- `metadata.id` is stable and valid.
- `metadata.version` is SemVer.
- `metadata.license` is present and matches repository license.
- `metadata.authors` reflects actual authorship requested by maintainers.
- Every `specs[].path` exists and stays inside package root.
- Every `index.provides.capabilities[]` is declared by a referenced
  BoundarySpec.
- `index.provides.intents[]`, when present, exactly summarizes the
  BoundarySpec-backed `provides.capabilities[].intentIds` set.
- No unknown non-extension top-level fields are introduced accidentally.

## BoundarySpec Checks

- `metadata.id` and version are stable.
- `intent.summary` is concrete.
- `scope.includes` avoids marketing language and maps to actual package
  behavior or accepted intent.
- `scope.excludes` protects adjacent systems and deferred tracks.
- `provides.capabilities[].id` is precise and valid.
- `provides.capabilities[].intentIds`, when present, are exact `intent.*` IDs
  and describe package-neutral needs rather than package ownership.
- `requires.capabilities` is not used as a vague dependency bucket.
- `interfaces` describe real CLI/API/file/HTTP contracts when available.
- `constraints` use MUST/SHOULD language only where intended.
- `effects` identify filesystem/network/security-sensitive behavior when
  relevant.
- `evidence[].path` points to files that exist or is intentionally documented
  as external evidence.
- `evidence[].supports` points to real BoundarySpec targets; avoid dangling
  paths such as `metadata.license` when the field only exists in the manifest.
- `implementationBindings` point to real owned/border files.
- IDs are not reused ambiguously across constraints, evidence, interfaces,
  effects, implementation bindings, or foreign artifacts.
- `kind: unknown` is used only when no more specific known enum value applies.

## Boundary Red Flags

Only for the SpecPM implementation itself, also check these risks.

- SpecPM spec claims PRD generation in core.
- Package content is described as trusted instructions.
- SpecPM is made responsible for graph reasoning or ContextBuilder generation.
- A future profile field is treated as a stable MVP JSON contract.
- Public index workflows imply remote mutation, publish, auth, package install,
  or package execution.
- Namespace claims imply machine-enforced ownership.

## Product package checks

From the target package root, use `specpm validate . --json` and
`specpm inspect . --json`. For an authorized packaging check, run
`specpm pack . -o <new-output-path> --json` with a fresh path outside
the package. Report skipped checks if the tool is unavailable.

## Only for maintainers of SpecPM itself

From the SpecPM source checkout, use its development environment and run
`PYTHONPATH=src python3 -m specpm.cli validate . --json`,
`pytest tests/test_core.py -q` and `git diff --check`.
