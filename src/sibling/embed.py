"""Optional hybrid search: Ollama embeddings fused with the lexical index.

Needs numpy (`pip install -e '.[semantic]'`) and an embedding model served by
Ollama, for example `ollama pull nomic-embed-text`. Without an embeddings file
or numpy, search falls back to the keyword index unchanged.
"""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from collections.abc import Sequence
from typing import Any

from sibling.chunk import Chunk
from sibling.config import SiblingConfig
from sibling.index import KIND_WEIGHT, Hit, LexicalIndex, allowed_packs, load_index

# Reciprocal-rank fusion constant: a rank-1 hit scores 1/(RRF_K+1) from each list.
RRF_K = 60
# How many candidates each side (keyword and semantic) contributes before fusion.
CANDIDATES = 50
# Chunks per embed request. Ollama batches internally; this bounds request size.
BATCH = 32
# Chunks per progress step when building embeddings.
PROGRESS_STEP = 1024


def embed_texts(cfg: SiblingConfig, texts: Sequence[str]) -> list[list[float]]:
    """Embed texts via Ollama's /api/embed endpoint."""
    url = cfg.embedding.endpoint.rstrip("/") + "/api/embed"
    vectors: list[list[float]] = []
    for start in range(0, len(texts), BATCH):
        batch = list(texts[start : start + BATCH])
        body = {"model": cfg.embedding.model, "input": batch}
        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                payload: dict[str, Any] = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise RuntimeError(
                f"Embedding request failed ({url}): {exc}. Is the Ollama container running?"
            ) from exc
        embeddings = payload.get("embeddings")
        if not embeddings or len(embeddings) != len(batch):
            raise RuntimeError(f"Unexpected embedding response: {str(payload)[:200]}")
        vectors.extend(embeddings)
    return vectors


def build_embeddings(cfg: SiblingConfig, chunks: Sequence[Chunk]) -> int:
    """Embed every chunk and write derived/embeddings.npz. Returns the chunk count."""
    import numpy as np

    vectors: list[list[float]] = []
    texts = [c.text for c in chunks]
    for start in range(0, len(texts), PROGRESS_STEP):
        vectors.extend(embed_texts(cfg, texts[start : start + PROGRESS_STEP]))
        print(f"  embedded {min(start + PROGRESS_STEP, len(texts))}/{len(texts)}", flush=True)

    matrix = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(matrix, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    matrix = matrix / norms
    cfg.derived_dir.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(
        cfg.embeddings_path,
        vectors=matrix,
        ids=np.array([c.id for c in chunks]),
        model=np.array(cfg.embedding.model),
    )
    return len(chunks)


class HybridIndex:
    """Keyword index plus embedding similarity, merged with reciprocal-rank fusion.

    Exposes the same search() signature as LexicalIndex so ask() can use either.
    """

    def __init__(
        self,
        cfg: SiblingConfig,
        lexical: LexicalIndex,
        vectors: Any,
        ids: list[str],
    ) -> None:
        import numpy as np

        self._cfg = cfg
        self.lexical = lexical
        self._vectors = vectors
        by_id = {c.id: c for c in lexical.chunks}
        # Row i of the matrix belongs to rows[i]; None if the chunk is no longer indexed.
        self._rows: list[Chunk | None] = [by_id.get(cid) for cid in ids]
        self._weights = np.array(
            [KIND_WEIGHT.get(c.kind, 1.0) if c else 0.0 for c in self._rows],
            dtype=np.float32,
        )

    @property
    def chunks(self) -> list[Chunk]:
        return self.lexical.chunks

    def search(
        self,
        query: str,
        top_k: int = 6,
        *,
        pack_ids: list[str] | None = None,
        include_root: bool = False,
    ) -> list[Hit]:
        import numpy as np

        keyword_hits = self.lexical.search(
            query, top_k=CANDIDATES, pack_ids=pack_ids, include_root=include_root
        )

        qvec = np.asarray(embed_texts(self._cfg, [query])[0], dtype=np.float32)
        qnorm = np.linalg.norm(qvec)
        if qnorm:
            qvec = qvec / qnorm
        sims = self._vectors @ qvec * self._weights

        allowed = allowed_packs(pack_ids, include_root)
        if allowed is not None:
            mask = np.array(
                [c is not None and c.pack_id in allowed for c in self._rows], dtype=bool
            )
            sims = np.where(mask, sims, -np.inf)
        order = np.argsort(-sims)[:CANDIDATES]
        semantic: list[Chunk] = [
            self._rows[i]  # type: ignore[misc]
            for i in order
            if np.isfinite(sims[i]) and sims[i] > 0 and self._rows[i] is not None
        ]

        fused: dict[str, float] = defaultdict(float)
        by_chunk_id: dict[str, Chunk] = {}
        for rank, hit in enumerate(keyword_hits):
            fused[hit.chunk.id] += 1.0 / (RRF_K + rank + 1)
            by_chunk_id[hit.chunk.id] = hit.chunk
        for rank, chunk in enumerate(semantic):
            fused[chunk.id] += 1.0 / (RRF_K + rank + 1)
            by_chunk_id[chunk.id] = chunk

        ranked = sorted(fused.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
        return [Hit(chunk=by_chunk_id[cid], score=score) for cid, score in ranked]


def load_search_index(cfg: SiblingConfig) -> LexicalIndex | HybridIndex:
    """Hybrid index when embeddings exist and match the current chunks; keyword index otherwise."""
    lexical = load_index(cfg)
    if not cfg.embeddings_path.is_file():
        return lexical
    try:
        import numpy as np
    except ImportError:
        print(
            "Embeddings found but numpy is not installed; using keyword search only. "
            "Install with: pip install -e '.[semantic]'",
            file=sys.stderr,
        )
        return lexical

    data = np.load(cfg.embeddings_path, allow_pickle=False)
    ids = [str(x) for x in data["ids"]]
    if set(ids) != {c.id for c in lexical.chunks}:
        print(
            "Embeddings are out of date for the current canon; using keyword search only. "
            "Run `sibling index --embed` to rebuild.",
            file=sys.stderr,
        )
        return lexical
    return HybridIndex(cfg, lexical, data["vectors"], ids)
