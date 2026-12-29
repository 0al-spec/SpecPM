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

From a trusted SpecPM checkout, install all five in one command with Python
3.10 or newer. Run this from the SpecPM root with an absolute product path.

```sh
python3 skills/install.py --target /path/to/product/.codex/skills
```

For a user-wide installation use `--target "${CODEX_HOME:-$HOME/.codex}/skills"`
instead. Existing skill names block installation before copying. Preserve
local changes before updating. Keep the five directories together. Start a
fresh Codex session in the product and ask it to use `$legacy-to-specs`.

If Codex cannot write to the project skills directory, stop and report the
exact command to run from a permitted terminal. Keep the same target path.
A plain `skills/` folder is not a substitute for Codex discovery. Verify
the installed names in a fresh session before declaring setup complete.

## CLI prerequisites

The installer only copies skill files. Check `specpm --help` and
`hypercode --help` separately. For missing tools see the
[SpecPM](https://github.com/0al-spec/SpecPM#readme) and
[Hypercode](https://github.com/0al-spec/Hypercode#readme) setup instructions.
Source review can proceed offline. Report each unrun check explicitly.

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
