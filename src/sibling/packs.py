from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class LanguagePack:
    id: str
    language: str
    version: str
    title: str
    default: bool
    sources: tuple[str, ...]
    path: Path  # pack directory under canon


def pack_id_from_relative_path(rel: str) -> str | None:
    """Return pack id (e.g. php/7) for paths under languages/<lang>/<version>/."""
    parts = Path(rel).parts
    if len(parts) >= 3 and parts[0] == "languages":
        return f"{parts[1]}/{parts[2]}"
    return None


def _load_pack_yaml(pack_dir: Path, language: str, version: str) -> dict[str, Any]:
    meta_path = pack_dir / "pack.yaml"
    raw: dict[str, Any] = {}
    if meta_path.is_file():
        loaded = yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
        if isinstance(loaded, dict):
            raw = loaded
    pack_id = str(raw.get("id") or f"{language}/{version}")
    return {
        "id": pack_id,
        "language": str(raw.get("language") or language),
        "version": str(raw.get("version") or version),
        "title": str(raw.get("title") or f"{language} {version}"),
        "default": bool(raw.get("default", False)),
        "sources": tuple(str(s) for s in (raw.get("sources") or [])),
    }


def discover_packs(canon_dir: Path) -> list[LanguagePack]:
    """Scan canon/languages/<lang>/<version>/ for packs."""
    root = canon_dir / "languages"
    if not root.is_dir():
        return []

    packs: list[LanguagePack] = []
    for lang_dir in sorted(p for p in root.iterdir() if p.is_dir()):
        for ver_dir in sorted(p for p in lang_dir.iterdir() if p.is_dir()):
            meta = _load_pack_yaml(ver_dir, lang_dir.name, ver_dir.name)
            packs.append(
                LanguagePack(
                    id=meta["id"],
                    language=meta["language"],
                    version=meta["version"],
                    title=meta["title"],
                    default=meta["default"],
                    sources=meta["sources"],
                    path=ver_dir,
                )
            )
    return packs


def resolve_pack_ids(
    requested: list[str] | None,
    *,
    packs: list[LanguagePack],
) -> list[str] | None:
    """
    Resolve CLI --pack values.

    Returns:
      None  -> no pack filter requested (caller applies safe default search scope)
      list  -> explicit pack ids to include
    """
    if not requested:
        return None
    known = {p.id for p in packs}
    resolved: list[str] = []
    for raw in requested:
        pid = raw.strip()
        if not pid:
            continue
        if pid not in known:
            raise ValueError(
                f"Unknown pack {pid!r}. Known: {', '.join(sorted(known)) or '(none)'}"
            )
        if pid not in resolved:
            resolved.append(pid)
    if not resolved:
        return None
    return resolved
