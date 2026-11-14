from __future__ import annotations

from dataclasses import asdict, dataclass

from sibling.canon import CanonDocument


@dataclass(frozen=True)
class Chunk:
    id: str
    path: str
    kind: str
    text: str
    start: int
    end: int
    pack_id: str | None = None


def chunk_document(
    doc: CanonDocument,
    chunk_size: int = 800,
    overlap: int = 120,
) -> list[Chunk]:
    text = doc.text
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and < chunk_size")

    chunks: list[Chunk] = []
    start = 0
    idx = 0
    n = len(text)
    while start < n:
        end = min(start + chunk_size, n)
        # Prefer breaking on paragraph/newline boundaries when possible.
        if end < n:
            window = text[start:end]
            break_at = max(window.rfind("\n\n"), window.rfind("\n"))
            if break_at >= chunk_size // 3:
                end = start + break_at + 1
        piece = text[start:end].strip()
        if piece:
            chunks.append(
                Chunk(
                    id=f"{doc.relative_path}::{idx}",
                    path=doc.relative_path,
                    kind=doc.kind,
                    text=piece,
                    start=start,
                    end=end,
                    pack_id=doc.pack_id,
                )
            )
            idx += 1
        if end >= n:
            break
        start = max(end - overlap, start + 1)
    return chunks


def chunk_corpus(
    docs: list[CanonDocument],
    chunk_size: int = 800,
    overlap: int = 120,
) -> list[Chunk]:
    out: list[Chunk] = []
    for doc in docs:
        out.extend(chunk_document(doc, chunk_size=chunk_size, overlap=overlap))
    return out


def chunks_to_jsonable(chunks: list[Chunk]) -> list[dict]:
    return [asdict(c) for c in chunks]
