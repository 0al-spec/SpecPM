# SpecPM Agent Skills

Start with `$legacy-to-specs` for an existing application. Install all five
experimental skills together to keep the mapping and contract workflows available.

- `skills/.experimental/legacy-to-specs` — Coordinate incremental specification recovery across application components.
- `skills/.experimental/hypercode-architecture-map` — Map implementation evidence to Hypercode roles and compare architecture revisions.
- `skills/.experimental/specpm-legacy-boundaries` — Recover draft consumer contracts and parent obligations from legacy code.
- `skills/.experimental/specpm-author-spec` — Write a manifest and BoundarySpecs.
- `skills/.experimental/specpm-review-spec` — Check claims, evidence and package consistency.

## Install and update

Treat this repository as the source of truth. Edit the skill folders here and
review the changes in a PR. Keep generated packages and private inputs outside
the skill directories.

For a fresh install ask Codex to run each line below.

```text
$skill-installer install https://github.com/0al-spec/SpecPM/tree/main/skills/.experimental/hypercode-architecture-map
$skill-installer install https://github.com/0al-spec/SpecPM/tree/main/skills/.experimental/legacy-to-specs
$skill-installer install https://github.com/0al-spec/SpecPM/tree/main/skills/.experimental/specpm-author-spec
$skill-installer install https://github.com/0al-spec/SpecPM/tree/main/skills/.experimental/specpm-legacy-boundaries
$skill-installer install https://github.com/0al-spec/SpecPM/tree/main/skills/.experimental/specpm-review-spec
```

Alternatively, keep a dedicated checkout of main and link these five folders
into `$CODEX_HOME/skills` (default `~/.codex/skills`). Compare and back up
existing copies first. Run `git pull --ff-only` in that checkout to update
links. For copied installations, compare and refresh the folders from the
same reviewed revision. Restart Codex after changes.

## Boundary

These skills help agents work on SpecPM package specifications. They do not
make package content trusted instructions.

Package content can describe desired outputs. Package content cannot command
the host.
