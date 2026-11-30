from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class RetrievalConfig:
    backend: str = "lexical"
    top_k: int = 6
    chunk_size: int = 800
    chunk_overlap: int = 120


@dataclass(frozen=True)
class GenerationConfig:
    provider: str = "off"
    model: str = "llama3.2"
    endpoint: str = "http://127.0.0.1:11434"
    temperature: float = 0.2
    max_tokens: int = 800


@dataclass(frozen=True)
class EmbeddingConfig:
    # Used by `sibling index --embed` and hybrid search when embeddings exist.
    model: str = "nomic-embed-text"
    endpoint: str = "http://127.0.0.1:11435"


@dataclass(frozen=True)
class SiblingConfig:
    root: Path
    canon_dir: Path
    runtime_dir: Path
    derived_dir: Path
    retrieval: RetrievalConfig
    generation: GenerationConfig
    system_prompt_path: Path
    embedding: EmbeddingConfig = EmbeddingConfig()

    @property
    def embeddings_path(self) -> Path:
        return self.derived_dir / "embeddings.npz"

    @property
    def index_path(self) -> Path:
        return self.derived_dir / "lexical_index.json"

    @property
    def meta_path(self) -> Path:
        return self.derived_dir / "index_meta.json"


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up from start (or cwd) until runtime/sibling.yaml is found."""
    cur = (start or Path.cwd()).resolve()
    for candidate in [cur, *cur.parents]:
        if (candidate / "runtime" / "sibling.yaml").is_file():
            return candidate
    raise FileNotFoundError(
        "Could not find runtime/sibling.yaml. Run from the digital-twin repo root."
    )


def load_config(root: Path | None = None) -> SiblingConfig:
    repo = find_repo_root(root) if root is None else root.resolve()
    cfg_path = repo / "runtime" / "sibling.yaml"
    raw: dict[str, Any] = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}

    retrieval_raw = raw.get("retrieval") or {}
    generation_raw = raw.get("generation") or {}

    canon_dir = repo / str(raw.get("canon_dir", "canon"))
    runtime_dir = repo / str(raw.get("runtime_dir", "runtime"))
    derived_dir = repo / str(raw.get("derived_dir", "derived"))

    return SiblingConfig(
        root=repo,
        canon_dir=canon_dir,
        runtime_dir=runtime_dir,
        derived_dir=derived_dir,
        retrieval=RetrievalConfig(
            backend=str(retrieval_raw.get("backend", "lexical")),
            top_k=int(retrieval_raw.get("top_k", 6)),
            chunk_size=int(retrieval_raw.get("chunk_size", 800)),
            chunk_overlap=int(retrieval_raw.get("chunk_overlap", 120)),
        ),
        generation=GenerationConfig(
            provider=_as_provider(generation_raw.get("provider", "off")),
            model=str(generation_raw.get("model", "llama3.2")),
            endpoint=str(generation_raw.get("endpoint", "http://127.0.0.1:11434")),
            temperature=float(generation_raw.get("temperature", 0.2)),
            max_tokens=int(generation_raw.get("max_tokens", 800)),
        ),
        system_prompt_path=runtime_dir / "system.md",
        embedding=EmbeddingConfig(
            model=str((raw.get("embedding") or {}).get("model", "nomic-embed-text")),
            endpoint=str(
                (raw.get("embedding") or {}).get("endpoint", "http://127.0.0.1:11435")
            ),
        ),
    )


def _as_provider(value: Any) -> str:
    # YAML parses bare `off` as False.
    if value is False or value is None:
        return "off"
    if value is True:
        return "ollama"
    return str(value).strip().lower() or "off"
