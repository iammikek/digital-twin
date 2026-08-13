from __future__ import annotations

import shutil
from pathlib import Path

from sibling.config import SiblingConfig, find_repo_root


def starter_root(repo: Path | None = None) -> Path:
    root = repo or find_repo_root()
    path = root / "templates" / "starter"
    if not path.is_dir():
        raise FileNotFoundError(f"Starter templates missing at {path}")
    return path


def init_blank(cfg: SiblingConfig, *, force: bool = False) -> list[str]:
    """Replace working canon/runtime system prompt with blank starter templates."""
    starter = starter_root(cfg.root)
    canon_src = starter / "canon"
    system_src = starter / "runtime" / "system.md"

    if not force and any(cfg.canon_dir.glob("**/*")):
        raise FileExistsError(
            f"{cfg.canon_dir} is not empty. Re-run with --force to replace the sample canon."
        )

    written: list[str] = []
    if cfg.canon_dir.exists():
        shutil.rmtree(cfg.canon_dir)
    shutil.copytree(canon_src, cfg.canon_dir)
    written.append(str(cfg.canon_dir.relative_to(cfg.root)) + "/")

    cfg.runtime_dir.mkdir(parents=True, exist_ok=True)
    dest_system = cfg.runtime_dir / "system.md"
    shutil.copy2(system_src, dest_system)
    written.append(str(dest_system.relative_to(cfg.root)))

    # Drop derived index so the next ask rebuilds cleanly.
    for path in (cfg.index_path, cfg.meta_path):
        if path.exists():
            path.unlink()
            written.append(f"removed {path.relative_to(cfg.root)}")

    return written
