from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


CANON_GLOBS = ("**/*.md", "**/*.txt", "**/*.markdown")


@dataclass(frozen=True)
class CanonDocument:
    path: Path
    relative_path: str
    kind: str
    text: str
    mtime_ns: int


def _kind_for(rel: str) -> str:
    parts = Path(rel).parts
    if not parts:
        return "other"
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
                )
            )
    return docs


def canon_fingerprint(docs: list[CanonDocument]) -> dict:
    return {
        "documents": [
            {"path": d.relative_path, "mtime_ns": d.mtime_ns, "chars": len(d.text)}
            for d in docs
        ],
        "count": len(docs),
        "total_chars": sum(len(d.text) for d in docs),
    }
