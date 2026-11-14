from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from sibling.packs import pack_id_from_relative_path


CANON_GLOBS = ("**/*.md", "**/*.txt", "**/*.markdown")


@dataclass(frozen=True)
class CanonDocument:
    path: Path
    relative_path: str
    kind: str
    text: str
    mtime_ns: int
    pack_id: str | None = None


def _kind_for(rel: str) -> str:
    parts = Path(rel).parts
    if not parts:
        return "other"
    # languages/<lang>/<ver>/<role>/...
    if len(parts) >= 3 and parts[0] == "languages":
        rest = parts[3:]
        if not rest:
            return "languages"
        if len(rest) == 1:
            return Path(rest[0]).stem
        return rest[0]
    if len(parts) == 1:
        return Path(parts[0]).stem
    return parts[0]


def discover_canon(canon_dir: Path) -> list[CanonDocument]:
    if not canon_dir.is_dir():
        raise FileNotFoundError(f"Canon directory missing: {canon_dir}")

    docs: list[CanonDocument] = []
    seen: set[Path] = set()
    for pattern in CANON_GLOBS:
        for path in sorted(canon_dir.glob(pattern)):
            if not path.is_file():
                continue
            resolved = path.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            rel = path.relative_to(canon_dir).as_posix()
            text = path.read_text(encoding="utf-8").strip()
            if not text:
                continue
            stat = path.stat()
            docs.append(
                CanonDocument(
                    path=path,
                    relative_path=rel,
                    kind=_kind_for(rel),
                    text=text,
                    mtime_ns=stat.st_mtime_ns,
                    pack_id=pack_id_from_relative_path(rel),
                )
            )
    return docs


def canon_fingerprint(docs: list[CanonDocument]) -> dict:
    return {
        "documents": [
            {
                "path": d.relative_path,
                "mtime_ns": d.mtime_ns,
                "chars": len(d.text),
                "pack_id": d.pack_id,
            }
            for d in docs
        ],
        "count": len(docs),
        "total_chars": sum(len(d.text) for d in docs),
    }
