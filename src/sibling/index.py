from __future__ import annotations

import json
import math
import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone

from sibling.canon import CanonDocument, canon_fingerprint, discover_canon
from sibling.chunk import Chunk, chunk_corpus, chunks_to_jsonable
from sibling.config import SiblingConfig
from sibling.packs import discover_packs

TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9'_-]*", re.IGNORECASE)

# Multiplier applied to a chunk's score by its canon kind. Authored pack files
# (profile, principles, playbooks, exemplars) stay at 1.0. Large reference
# manuals (copied docs) are down-weighted so they do not crowd out the
# pack's own guidance.
KIND_WEIGHT: dict[str, float] = {"manuals": 0.5}


# Common question words that match almost everything and add noise to ranking.
# Dropped from queries unless the query has nothing else left.
STOPWORDS: frozenset[str] = frozenset(
    {
        "a", "an", "and", "are", "be", "can", "do", "does", "for", "how", "i",
        "in", "is", "it", "of", "on", "or", "should", "that", "the", "this",
        "to", "we", "what", "when", "which", "why", "with", "my", "use", "using",
        "you", "your",
    }
)

# A query term that appears in a document's title counts this much extra.
# A page titled "strlen" should beat pages that merely mention strlen.
TITLE_BOOST = 2.0

_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)


def document_title(text: str) -> str:
    """First meaningful line of a document, with comments and '#' markers removed."""
    body = _COMMENT_RE.sub("", text)
    for line in body.splitlines():
        line = line.strip().lstrip("#").strip()
        if line:
            return line[:200]
    return ""


def tokenize(text: str) -> list[str]:
    return [t.lower() for t in TOKEN_RE.findall(text)]


def allowed_packs(pack_ids: list[str] | None, include_root: bool) -> set[str | None] | None:
    """Which pack_id values a search may return. None means no restriction.

    pack_ids None + include_root False (default): profession root only.
    pack_ids None + include_root True: everything.
    pack_ids set: those packs; include_root adds the profession root.
    """
    if pack_ids is None and not include_root:
        return {None}
    if pack_ids is None:
        return None
    allowed: set[str | None] = set(pack_ids)
    if include_root:
        allowed.add(None)
    return allowed


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float


class LexicalIndex:
    """Simple TF-IDF-ish inverted index. No ML deps; rebuild from canon anytime."""

    def __init__(self, chunks: list[Chunk]):
        self.chunks = chunks
        self._df: Counter[str] = Counter()
        self._tf: list[Counter[str]] = []
        self._doc_len: list[int] = []
        # Title tokens per document path, taken from the document's first chunk.
        titles: dict[str, set[str]] = {}
        for chunk in chunks:
            if chunk.start == 0 and chunk.path not in titles:
                titles[chunk.path] = set(tokenize(document_title(chunk.text)))
        self._title_tokens: list[set[str]] = [titles.get(c.path, set()) for c in chunks]
        for chunk in chunks:
            tf = Counter(tokenize(chunk.text))
            self._tf.append(tf)
            self._doc_len.append(sum(tf.values()) or 1)
            for term in tf:
                self._df[term] += 1
        self.n_docs = max(len(chunks), 1)

    def search(
        self,
        query: str,
        top_k: int = 6,
        *,
        pack_ids: list[str] | None = None,
        include_root: bool = False,
    ) -> list[Hit]:
        """
        Search chunks.

        pack_ids None + include_root False (default ask without --pack):
          only root profession canon (pack_id is None).
        pack_ids set: those packs; include_root adds pack_id None.
        """
        all_terms = tokenize(query)
        q_terms = [t for t in all_terms if t not in STOPWORDS] or all_terms
        if not q_terms or not self.chunks:
            return []

        allowed = allowed_packs(pack_ids, include_root)

        q_tf = Counter(q_terms)
        scores = [0.0] * len(self.chunks)
        for term, q_weight in q_tf.items():
            df = self._df.get(term, 0)
            if df == 0:
                continue
            idf = math.log((self.n_docs + 1) / (df + 1)) + 1.0
            for i, tf in enumerate(self._tf):
                if allowed is not None and self.chunks[i].pack_id not in allowed:
                    continue
                if term not in tf:
                    continue
                freq = tf[term]
                denom = freq + 1.2 * (0.25 + 0.75 * self._doc_len[i] / 200)
                scores[i] += q_weight * idf * (freq * 2.2) / denom
        unique_terms = set(q_terms)
        for i, score in enumerate(scores):
            if score > 0:
                title_hits = len(unique_terms & self._title_tokens[i])
                if title_hits:
                    score *= 1.0 + TITLE_BOOST * title_hits / len(unique_terms)
                scores[i] = score * KIND_WEIGHT.get(self.chunks[i].kind, 1.0)
        ranked = sorted(
            (
                Hit(chunk=self.chunks[i], score=scores[i])
                for i in range(len(scores))
                if scores[i] > 0
            ),
            key=lambda h: h.score,
            reverse=True,
        )
        return ranked[:top_k]


def build_index(cfg: SiblingConfig) -> tuple[LexicalIndex, list[CanonDocument], list[Chunk]]:
    docs = discover_canon(cfg.canon_dir)
    chunks = chunk_corpus(
        docs,
        chunk_size=cfg.retrieval.chunk_size,
        overlap=cfg.retrieval.chunk_overlap,
    )
    index = LexicalIndex(chunks)
    return index, docs, chunks


def save_index(cfg: SiblingConfig, docs: list[CanonDocument], chunks: list[Chunk]) -> None:
    cfg.derived_dir.mkdir(parents=True, exist_ok=True)
    packs = discover_packs(cfg.canon_dir)
    payload = {
        "version": 2,
        "backend": "lexical",
        "built_at": datetime.now(timezone.utc).isoformat(),
        "chunks": chunks_to_jsonable(chunks),
        "packs": [
            {
                "id": p.id,
                "language": p.language,
                "version": p.version,
                "title": p.title,
                "default": p.default,
            }
            for p in packs
        ],
    }
    cfg.index_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    meta = {
        "backend": "lexical",
        "built_at": payload["built_at"],
        "chunk_count": len(chunks),
        "fingerprint": canon_fingerprint(docs),
        "packs": [p.id for p in packs],
        "retrieval": {
            "chunk_size": cfg.retrieval.chunk_size,
            "chunk_overlap": cfg.retrieval.chunk_overlap,
            "top_k": cfg.retrieval.top_k,
        },
    }
    cfg.meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")


def load_index(cfg: SiblingConfig) -> LexicalIndex:
    if not cfg.index_path.is_file():
        raise FileNotFoundError(
            f"No index at {cfg.index_path}. Run `sibling index` first."
        )
    raw = json.loads(cfg.index_path.read_text(encoding="utf-8"))
    chunks = [
        Chunk(
            id=c["id"],
            path=c["path"],
            kind=c["kind"],
            text=c["text"],
            start=int(c["start"]),
            end=int(c["end"]),
            pack_id=c.get("pack_id"),
        )
        for c in raw.get("chunks", [])
    ]
    return LexicalIndex(chunks)


def index_is_stale(cfg: SiblingConfig, docs: list[CanonDocument] | None = None) -> bool:
    if not cfg.meta_path.is_file() or not cfg.index_path.is_file():
        return True
    docs = docs if docs is not None else discover_canon(cfg.canon_dir)
    meta = json.loads(cfg.meta_path.read_text(encoding="utf-8"))
    return meta.get("fingerprint") != canon_fingerprint(docs)
