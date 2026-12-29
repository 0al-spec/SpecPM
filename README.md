# SpecPM

Intent-level dependency management for local `SpecPackage` and `BoundarySpec`
bundles.

[The first draft of RFC with Specification Package format](https://github.com/0al-spec/SpecPM/blob/main/RFC/SpecGraph-RFC-0001.md)

License: MIT. See `LICENSE`.

Current status and future tracks are summarized in [`ROADMAP.md`](ROADMAP.md)
and the DocC [Roadmap](https://0al-spec.github.io/SpecPM/documentation/specpm/roadmap/).

Live public registry viewer:
[https://0al-spec.github.io/SpecPM/viewer/](https://0al-spec.github.io/SpecPM/viewer/).
Use `https://0al-spec.github.io/SpecPM` as the `specpm remote --registry`
root; the remote client reads the `/v0` endpoints under that root. Strict JSON
consumers can use
[https://0al-spec.github.io/SpecPM/v0/status/index.json](https://0al-spec.github.io/SpecPM/v0/status/index.json).

## Documentation

- [https://0al-spec.github.io/SpecPM](https://0al-spec.github.io/SpecPM/documentation/specpm/)

The browser catalog at [SpecPM.dev](https://specpm.dev/viewer/) and
[GitHub Pages](https://0al-spec.github.io/SpecPM/viewer/) ranks metadata matches
with BM25. CI prebuilds `/v0/search/catalog-index.json` once per publication
using the same JavaScript engine and document projection as the viewer, then
includes it in both public site artifacts. The browser restores the postings
and statistics without tokenizing the corpus. A SHA-256 hash of the search
documents binds the index to the loaded metadata; schema and engine versions
also have to match. The hash detects a mismatched snapshot, not publisher trust.

Missing, incompatible, malformed or stale indexes fall back to browser-local
assembly, including third-party registries that only implement the existing
`/v0` API. Metadata requests use HTTP cache revalidation. Opening the page or
pressing **Load Registry** reloads the data and index; open tabs do not poll.
Viewer script URLs include the publication revision to avoid mixing cached
JavaScript versions across deployments.
Names, keywords and IDs receive higher weights than
summaries; exact IDs take priority, and the last query word supports prefix
completion. Multiple words match independently, with deterministic ranking.
An empty query keeps the normal browse order. Package, intent and capability
scope filters still apply. Search uses the loaded registry snapshot and sends
no query requests to a backend.
It does not search full BoundarySpec or evidence files, translate queries,
infer synonyms, or change the exact `/v0` capability and intent lookup APIs.

Run the dependency-free search checks with Node.js 24 or newer:

```sh
node --test tests/catalog-search.test.cjs
```

After generating a static registry, prebuild its browser search index with:

```sh
node scripts/build_catalog_search.cjs <generated-site-directory>
```

## MVP baseline

Install locally:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/specpm --help
```

The `Makefile` prefers `.venv/bin/python` when the virtual environment exists.
This avoids accidentally using macOS/Xcode `/usr/bin/python3`, which may be
older than SpecPM's declared `Python >= 3.10` runtime.

Run without installing by using the source tree:

```bash
PYTHONPATH=src python3 -m specpm.cli validate examples/email_tools --json
PYTHONPATH=src python3 -m specpm.cli inspect examples/email_tools --json
PYTHONPATH=src python3 -m specpm.cli pack examples/email_tools -o /tmp/email_tools.specpm.tgz --json
PYTHONPATH=src python3 -m specpm.cli index examples/email_tools --index /tmp/specpm-index.json --json
PYTHONPATH=src python3 -m specpm.cli search document_conversion.email_to_markdown --index /tmp/specpm-index.json --json
PYTHONPATH=src python3 -m specpm.cli yank document_conversion.email_tools@0.1.0 --index /tmp/specpm-index.json --reason "local lifecycle smoke" --json
PYTHONPATH=src python3 -m specpm.cli unyank document_conversion.email_tools@0.1.0 --index /tmp/specpm-index.json --json
PYTHONPATH=src python3 -m specpm.cli add document_conversion.email_to_markdown --index /tmp/specpm-index.json --project /tmp/specpm-project --json
PYTHONPATH=src python3 -m specpm.cli diff examples/email_tools examples/email_tools --json
PYTHONPATH=src python3 -m specpm.cli inbox list --root tests/fixtures/specgraph_exports --json
PYTHONPATH=src python3 -m specpm.cli inbox inspect specgraph.core_repository_facade --root tests/fixtures/specgraph_exports --json
PYTHONPATH=src python3 -m specpm.cli public-index generate --manifest public-index/accepted-packages.yml --output /tmp/specpm-public-index --registry https://registry.example.invalid --json
```

For an authoring-only abstract package example, see
`examples/abstract_email_to_markdown_contract`. It pairs with the concrete
`examples/email_tools` package to show the difference between a provider-neutral
abstract contract and a provider package. The abstract example is not listed in
`public-index/accepted-packages.yml`.

Run through Docker:

```bash
docker build -t specpm:dev .
docker compose run --rm specpm validate examples/email_tools --json
docker compose run --rm specpm inspect examples/email_tools --json
docker compose run --rm specpm pack examples/email_tools -o /tmp/email_tools.specpm.tgz --json
docker compose run --rm specpm index examples/email_tools --index /tmp/specpm-index.json --json
docker compose run --rm specpm search document_conversion.email_to_markdown --index /tmp/specpm-index.json --json
docker compose run --rm specpm yank document_conversion.email_tools@0.1.0 --index /tmp/specpm-index.json --reason "local lifecycle smoke" --json
docker compose run --rm specpm unyank document_conversion.email_tools@0.1.0 --index /tmp/specpm-index.json --json
docker compose run --rm specpm add document_conversion.email_to_markdown --index /tmp/specpm-index.json --project /tmp/specpm-project --json
docker compose run --rm specpm diff examples/email_tools examples/email_tools --json
docker compose run --rm specpm inbox list --root tests/fixtures/specgraph_exports --json
docker compose run --rm specpm inbox inspect specgraph.core_repository_facade --root tests/fixtures/specgraph_exports --json
docker compose run --rm specpm public-index generate --manifest public-index/accepted-packages.yml --output /tmp/specpm-public-index --registry https://registry.example.invalid --json
```

Run the local public index service:

```bash
make public-index-up
make public-index-smoke
```

The default registry URL is `http://localhost:8081`. The service regenerates
`.specpm/public-index` from `public-index/accepted-packages.yml` and serves the
static `/v0` tree through Docker Compose. `make public-index-smoke` reads
`/v0/status`, `/v0/packages`, observed intent catalog endpoints, and exact
capability/intent search endpoints. Stop it with:

```bash
make public-index-down
```

For integration from another local runtime, override:

```bash
SPECPM_PUBLIC_INDEX_PORT=8082 make public-index-up
SPECPM_PUBLIC_INDEX_REGISTRY_URL=http://localhost:8082 make public-index-smoke
```

Deploy-first local workflow:

```bash
make dev-up
make dev-smoke
make dev-reload
make public-alpha-smoke
make public-alpha-report
make public-index-observation-report
make pages-alpha-smoke
make pages-alpha-report
make pages-observation-report
make dev-down
```

`make dev-up` builds and starts the Docker-backed local registry, then smokes
the live `/v0` surface through `specpm remote`. `make dev-reload` force
recreates the container so changed package manifests, accepted sources, or
generator code regenerate `.specpm/public-index` before smoke tests. `make
public-alpha-smoke` includes the baseline local public-index smoke checks and
then verifies the alpha seed package and capability surface. `make pages-smoke`
verifies the GitHub Pages registry baseline at
`https://0al-spec.github.io/SpecPM`; `make pages-alpha-smoke` includes that
baseline and then checks retained `specpm.core@0.1.0`, current
`specpm.core@0.2.0`, `specnode.core@0.1.0`, and
`specnode.typed_job_protocol`. `make public-alpha-report` and
`make pages-alpha-report` write machine-readable observation reports under
`.specpm/` for downstream tools such as SpecGraph, SpecNode, and ContextBuilder.
For reusable review artifacts, `make public-index-observation-report` writes
`.specpm/registry-observations/local-public-index-observation.json` and
`make pages-observation-report` writes
`.specpm/registry-observations/pages-public-index-observation.json`; see
`specs/REGISTRY_OBSERVATION_REPORTS.md` for naming, retention, and comparison
guidance.

### Private registry for multiple repositories

Keep an `accepted-packages.yml` in a separate directory for this registry.
Add each provider once with its HTTPS repository URL, branch or tag, exact
commit SHA, and package path. The generator checks that the ref still
resolves to the approved SHA. For a repository available only as a local
checkout, place an exported snapshot under that directory and list its
relative `path` in the manifest.

```yaml
schemaVersion: 1
packages:
  - repository: https://github.com/example/provider.git
    ref: v1.0.0
    revision: 0123456789abcdef0123456789abcdef01234567
    path: specs/package
```

From the SpecPM checkout, point Compose to the source and data directories.
The source directory is mounted read-only. The registry publishes on loopback.

```bash
export SPECPM_LOCAL_REGISTRY_SOURCES="$HOME/.config/specpm/local-registry"
export SPECPM_LOCAL_REGISTRY_DATA="$HOME/.local/share/specpm/local-registry"
mkdir -p "$SPECPM_LOCAL_REGISTRY_DATA"
docker compose -f compose.local-registry.yaml up -d --build --wait
specpm remote packages --registry http://127.0.0.1:8081
```

After approving a new source revision in the manifest, rerun `docker compose
-f compose.local-registry.yaml up -d --force-recreate --wait` to regenerate the
index. Set `SPECPM_LOCAL_REGISTRY_PORT` if port 8081 is already in use.

From a consumer repository:

```bash
specpm validate . --registry http://127.0.0.1:8081 --json
```

Validation matches local declarations first and checks each remaining
capability ID once against the registry. A single eligible provider version
resolves the requirement. The JSON report includes the provider's package ID,
version and archive digest, and every location that needs the capability.
Multiple eligible versions are ambiguous. Missing providers and registry
failures have separate diagnostics. A package's indexed versions and yanked
versions cannot satisfy its external requirements. These are declaration
checks. Contract and version compatibility require their own policy.
Plain `specpm validate .` works offline.

### Remote metadata client

Run the post-MVP read-only remote metadata client against a compatible registry:

```bash
PYTHONPATH=src python3 -m specpm.cli remote status --registry https://registry.example.invalid --json
PYTHONPATH=src python3 -m specpm.cli remote packages --registry https://registry.example.invalid --json
PYTHONPATH=src python3 -m specpm.cli remote intents --registry https://registry.example.invalid --json
PYTHONPATH=src python3 -m specpm.cli remote search document_conversion.email_to_markdown --registry https://registry.example.invalid --json
PYTHONPATH=src python3 -m specpm.cli remote observe --registry https://registry.example.invalid --package document_conversion.email_tools --version document_conversion.email_tools@0.1.0 --capability document_conversion.email_to_markdown --intent intent.document_conversion.email_to_markdown --json
docker compose run --rm specpm remote status --registry https://registry.example.invalid --json
docker compose run --rm specpm remote packages --registry https://registry.example.invalid --json
docker compose run --rm specpm remote intents --registry https://registry.example.invalid --json
docker compose run --rm specpm remote search document_conversion.email_to_markdown --registry https://registry.example.invalid --json
```

Quality gates:

```bash
make test
make lint
make format-check
make docker-test
```

Spec authoring quality is measured separately from repository CI health. The
review model for package validity, evidence coverage, boundary discipline,
interface depth, reproducibility, and consumer utility is documented in
`specs/SPEC_QUALITY_MODEL.md`.

Implemented first slice:

- `specpm validate <package-dir> [--registry URL] [--timeout SECONDS] [--json]`
- `specpm inspect <package-dir> [--json]`
- `specpm pack <package-dir> [-o <archive>] [--json]`
- `specpm index <package-dir-or-archive> [--index <path>] [--json]`
- `specpm search <capability-id> [--index <path>] [--json]`
- `specpm search-intent <intent-id> [--index <path>] [--json]`
- `specpm add <capability-id-or-package-ref> [--index <path>] [--project <dir>] [--json]`
- `specpm yank <package-id@version> [--index <path>] --reason <reason> [--json]`
- `specpm unyank <package-id@version> [--index <path>] [--json]`
- `specpm diff <old-package-dir> <new-package-dir> [--json]`
- `specpm inbox list [--root .specgraph_exports] [--json]`
- `specpm inbox inspect <package-id> [--root .specgraph_exports] [--json]`
- `specpm remote status --registry <url> [--json]`
- `specpm remote packages --registry <url> [--json]`
- `specpm remote package <package-id> --registry <url> [--json]`
- `specpm remote version <package-id@version> --registry <url> [--json]`
- `specpm remote search <capability-id> --registry <url> [--json]`
- `specpm remote intents --registry <url> [--json]`
- `specpm remote intent <intent-id> --registry <url> [--json]`
- `specpm remote search-intent <intent-id> --registry <url> [--json]`
- `specpm remote observe --registry <url> [--package <package-id>] [--version <package-id@version>] [--capability <capability-id>] [--json]`
- `specpm public-index generate [<package-dir>...] [--manifest <accepted-packages.yml>] --output <dir> --registry <url> [--issued-at <utc-timestamp>] [--json]`

Inbox JSON includes bundle layout checks, validation status, handoff continuity
fields, and actionable gaps for incomplete SpecGraph export bundles.

Viewer-facing JSON contracts and golden fixtures are documented in
`specs/JSON_CONTRACTS.md`.

Portable conformance artifacts are documented in `specs/CONFORMANCE.md`,
including local package behavior, remote registry payload shape, generated
public static index endpoints, and enterprise registry compatibility payloads.

The post-MVP remote registry API contract is documented in
`specs/REMOTE_REGISTRY_API.md`. The `specpm remote` commands are read-only
metadata clients for that contract; they do not download package archives,
publish packages, mutate remote state, or execute package content.

Public index and enterprise registry deployment options are tracked in
`specs/INDEX_SUBMISSION_FLOW.md`. The deploy-first operating loop is tracked in
`specs/DEPLOY_FIRST.md`, and fresh deploy, backup/restore, and flood/DDoS
planning are tracked in `specs/REGISTRY_OPERATIONS.md`. GitHub Actions runtime
maintenance policy is tracked in `specs/GITHUB_ACTIONS_MAINTENANCE.md`; workflow
permissions, secrets, `pull_request_target`, and deploy trust boundaries are
tracked in `specs/GITHUB_ACTIONS_PERMISSIONS.md`. The
remote package acquisition boundary for future archive fetch, cache, lock, and
remote add behavior is tracked in `specs/REMOTE_PACKAGE_ACQUISITION.md`. The
reference public-index submission form is
`.github/ISSUE_TEMPLATE/add-specpackages.yml`, the reference removal request
form is `.github/ISSUE_TEMPLATE/remove-specpackages.yml`, the reference
namespace claim form is `.github/ISSUE_TEMPLATE/claim-namespace.yml`, and the
reference submission validation workflow is
`.github/workflows/package-submission-check.yml`.
Namespace claim review criteria, labels, outcomes, and dispute handling are
documented in `specs/NAMESPACE_CLAIM_POLICY.md`; the optional triage workflow
for namespace claim labels is `.github/workflows/namespace-claim-triage.yml`,
and the optional maintainer decision report workflow is
`.github/workflows/namespace-claim-decision-report.yml`. Read-only scheduled or
manual aggregation of namespace claim decisions is available through
`.github/workflows/namespace-claim-decision-summary.yml`.
`specpm public-index generate` emits static read-only `/v0` registry metadata
and deterministic package archives for GitHub Pages-style hosting. The checked-in
accepted package source for Pages is `public-index/accepted-packages.yml`; it is
a maintainer-reviewed list of repository-relative package directories or pinned
public Git sources, not a remote mutation API. Remote entries must include a
reviewed `ref` plus exact commit `revision`; generation fails if the checkout no
longer resolves to that revision. The generator does not publish packages,
mutate remote state, grant namespace ownership, install packages, or execute
package content.
Future remote acquisition must keep metadata lookup separate from archive
download, verify archive digests before cache or lock writes, and fail closed on
missing digests, digest mismatches, unsupported profiles, invalid packages, or
mutable source refs without exact revisions.
Package signing and revocation policy is documented in
`specs/PACKAGE_SIGNING_REVOCATION.md`. It separates current digest and
source-revision metadata from future signature verification, revocation,
yanked/deprecated semantics, and provenance receipts. No runtime signature
verification is implemented yet.
The draft provenance receipt schema and audit evidence profile are documented in
`specs/PROVENANCE_RECEIPTS.md`; `specpm public-index generate` emits
non-authoritative receipt artifacts for generated public static index package
versions.
Producer-side receipt requirements for generated `SpecPackage` candidates are
documented in `specs/PRODUCER_RECEIPTS.md`; current SpecPM does not run or
trust producer tools such as SpecHarvester.
SpecPM-side review policy for SpecHarvester-style producer candidate bundles is
documented in `specs/PRODUCER_BUNDLE_PROPOSAL_POLICY.md`; producer evidence can
support a proposal, but maintainer review and SpecPM validation remain the
acceptance boundary.
Shared SpecPM/SpecHarvester fixture alignment is documented in
`specs/PRODUCER_BUNDLE_FIXTURE_POLICY.md`; cross-repository checks should pin
exact commits or copy reviewed local fixtures rather than reading mutable
`main` branches as trust roots.
Producer-backed proposal automation should follow
`specs/PRODUCER_BUNDLE_PROPOSAL_AUTOMATION.md` so pull request bodies expose
machine-readable `producerEvidenceLinks` and `registryAcceptanceDecision`
blocks for SpecPM preflight.
Maintainer acceptance records are documented in
`specs/REGISTRY_ACCEPTANCE_DECISIONS.md`; they link producer evidence to a
SpecPM maintainer decision while keeping producer receipts as `evidence_only`.
Producer-backed pull requests can be checked with
`specpm producer-bundle preflight --body <proposal-body.md> --json`; this
consumer-side preflight reads `producerEvidenceLinks` and
`registryAcceptanceDecision` evidence without running producer tools or
accepting the package.
First-submission or seeded-baseline handoffs from SpecHarvester can be checked
with `specpm producer-bundle preflight-baseline-submission`; passing preflight
is review evidence only and does not seed a baseline or emit a refresh decision.
`docker compose up public-index` serves that generated registry locally for
SpecGraph, ContextBuilder, and manual integration testing.

The public alpha registry is available at `https://0al-spec.github.io/SpecPM`.
Its live read-only registry viewer is
[https://0al-spec.github.io/SpecPM/viewer/](https://0al-spec.github.io/SpecPM/viewer/).
The strict JSON status payload is
[https://0al-spec.github.io/SpecPM/v0/status/index.json](https://0al-spec.github.io/SpecPM/v0/status/index.json).
Pages builds embed the SpecPM implementation version, CI build number, and
source revision in that status payload and render the same metadata on the
landing page and registry viewer.
On `main`, the documentation workflow also uploads the generated static artifact
to `https://SpecPM.dev` over SFTP using the GitHub Environment named `FTP`.
The current alpha package set is documented in `specs/PUBLIC_ALPHA.md` and
includes `specpm.core`, an abstract public repository metadata contract,
and a pinned `specnode.core` source for early SpecGraph and SpecNode
integration.
The DocC guide
[Static Registry Pipeline](https://0al-spec.github.io/SpecPM/documentation/specpm/staticregistrypipeline/)
explains how the public `/v0` API is generated at build time and served by
GitHub Pages without a mutable public backend.

To propose a public package for the index, open the
[Add SpecPackage(s)](https://github.com/0al-spec/SpecPM/issues/new?template=add-specpackages.yml)
issue form. Submissions should point to public HTTPS Git repositories containing
`specpm.yaml` and referenced `specs/*.spec.yaml` files at the repository root or
declared package path. The workflow validates each package and comments with a
report; maintainers review valid submissions before adding pinned sources to
`public-index/accepted-packages.yml`. The public guide is published in the DocC
site as
[Add a SpecPackage](https://0al-spec.github.io/SpecPM/documentation/specpm/addspecpackage/).
Maintainer review labels and acceptance checklists are tracked in
`specs/PUBLIC_INDEX_OPERATOR_GUIDE.md`.

SpecPM does not translate plain-text user intent into canonical `intent.*`
IDs, capability IDs, or package selections. Natural-language discovery,
embeddings, vector search, RAG, and semantic reranking belong in
ContextBuilder, SpecGraph, or a future downstream intent resolver. SpecPM
remains the exact lookup and verification layer for structured package
metadata. Packages may declare explicit capability-to-intent mappings through
`provides.capabilities[*].intentIds`, which can be queried with exact
`search-intent` commands. This boundary is documented in
`specs/INTENT_DISCOVERY_BOUNDARY.md`; the identifier model is documented in
`specs/IDENTIFIER_MODEL.md`. Intent taxonomy governance for proposing,
reviewing, deprecating, superseding, rejecting, and reserving canonical
`intent.*` IDs is documented in `specs/INTENT_TAXONOMY_GOVERNANCE.md`.
Observed public registry intent metadata is discovery evidence, not automatic
standardization.
Read-only registry consumption examples for SpecGraph, ContextBuilder, and
SpecNode are tracked in `specs/DOWNSTREAM_REGISTRY_CONSUMER_GUIDE.md`. That
guide defines endpoint classes, minimum evidence fields, drift/failure
vocabulary, and read-only consumer obligations for `/v0` registry evidence.
SpecGraph-specific registry evidence rules are tracked in
`specs/SPECGRAPH_REGISTRY_OBSERVATION_CONTRACT.md`.

CLI exit code behavior is documented in `specs/CLI_EXIT_CODES.md`. RFC 0001
implementation coverage is tracked in `specs/RFC_0001_COVERAGE.md`. Spec
quality review levels and evidence coverage heuristics are documented in
`specs/SPEC_QUALITY_MODEL.md`.
Package-set boundaries are documented in `specs/PACKAGE_SETS.md`. Package sets
represent repository, workspace, ecosystem, or product-family entrypoints
without making member packages inherit capabilities, trust, lifecycle state, or
acceptance status.
Package relation vocabulary is documented in `specs/PACKAGE_RELATIONS.md`,
including `contains`, `composes`, `refines`, `satisfies`, `supersedes`, and
`related` relation metadata.
Package-set search semantics are documented in `specs/PACKAGE_SET_SEARCH.md`;
exact lookup remains index-based and can return aggregate and scoped package
results without requiring tree traversal.
Package-set registry metadata shape is documented in
`specs/PACKAGE_SET_REGISTRY_METADATA.md` as additive `/v0` fields for
package-set subjects, members, accepted relations, result scope, and relation
context.
SpecHarvester monorepo discovery handoff is documented in
`specs/SPECHARVESTER_MONOREPO_DISCOVERY.md`; it defines workspace inventory,
package-set and scoped member candidates, relation proposals, and review
evidence without making producer output registry authority.
Multi-package producer bundle intake is documented in
`specs/MULTI_PACKAGE_PRODUCER_INTAKE.md`; maintainers can accept package sets,
member packages, and relations independently.
The `xyflow` package-set reference scenario is documented in
`specs/XYFLOW_PACKAGE_SET_REFERENCE.md`, with non-normative fixtures under
`tests/fixtures/package_sets/xyflow-reference/`.

This repository is also a self-describing SpecPM package. The root
`specpm.yaml` and `specs/specpm.spec.yaml` describe the implemented public CLI
surface and importable core functions as a `SpecPackage`. CI validates this
self-spec and checks that it tracks the current CLI commands and exported core
API.

## Agent Skills

Start with `$legacy-to-specs` for an existing application. Install all five
experimental skills together to keep the mapping and contract workflows available.

- `skills/.experimental/legacy-to-specs` — Coordinate incremental specification recovery across application components.
- `skills/.experimental/hypercode-architecture-map` — Map implementation evidence to Hypercode roles and compare architecture revisions.
- `skills/.experimental/specpm-legacy-boundaries` — Recover draft consumer contracts and parent obligations from legacy code.
- `skills/.experimental/specpm-author-spec` — Write a manifest and BoundarySpecs.
- `skills/.experimental/specpm-review-spec` — Check claims, evidence and package consistency.

See [installation and updates](skills/README.md).

These skills are repository-managed instructions and references. They do not
change SpecPM CLI behavior, schemas, JSON contracts, registry behavior, or the
rule that package content is untrusted data.

Build the DocC documentation site locally:

```bash
make docs-build
```

The GitHub Pages workflow builds the same DocC catalog from
`Sources/SpecPM/Documentation.docc`.

The product landing page is deployed to the custom static host at
`https://SpecPM.dev`. GitHub Pages is the technical documentation and static
registry surface: its repository root redirects to the DocC overview at
`/documentation/specpm/`. Do not deploy the product landing page to the GitHub
Pages root, because that root is reserved for documentation entrypoints and
consumer-facing static metadata.

The same Pages artifact also includes the generated read-only public index
metadata under `/v0` and the static registry viewer at
`https://0al-spec.github.io/SpecPM/viewer/`, produced from
`public-index/accepted-packages.yml` by `specpm public-index generate` during
the documentation workflow. This is static hosting only; remote manifest entries
are checked out as untrusted data at a pinned commit before validation and
packing. This does not add `specpm publish`, remote mutation APIs, package
install behavior, or package content execution.
