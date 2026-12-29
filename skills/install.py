"""Install all five sibling skills into an explicitly selected skills directory."""

import argparse
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

NAMES = (
    "legacy-to-specs",
    "hypercode-architecture-map",
    "specpm-legacy-boundaries",
    "specpm-author-spec",
    "specpm-review-spec",
)


def install(target: Path) -> None:
    source = Path(__file__).resolve().parent / ".experimental"
    for name in NAMES:
        folder = source / name
        if folder.is_symlink() or any(p.is_symlink() for p in folder.rglob("*")):
            raise SystemExit(f"Unexpected source link in {folder}")
        for required in ("SKILL.md", "LICENSE.txt", "agents/openai.yaml"):
            if not (folder / required).is_file():
                raise SystemExit(f"Incomplete skill: {name}/{required}")
        existing = target / name
        if existing.exists() or existing.is_symlink():
            raise SystemExit(f"Already installed: {existing}. Compare and back up before updating.")
    target.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=target) as staging:
        for name in NAMES:
            shutil.copytree(source / name, Path(staging) / name)
        for name in NAMES:
            (Path(staging) / name).rename(target / name)
            print(target / name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, required=True, help="Destination skills directory")
    target = parser.parse_args().target.expanduser()
    try:
        install(target)
    except PermissionError as error:
        parser.exit(2, f"{error}\nRetry from a permitted terminal with the same target: {target}\n")
