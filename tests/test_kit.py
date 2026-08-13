from __future__ import annotations

from pathlib import Path

from sibling.ask import ask
from sibling.canon import discover_canon
from sibling.chunk import chunk_corpus
from sibling.config import load_config
from sibling.index import build_index, save_index
from sibling.initkit import init_blank


def test_sample_canon_loads():
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    paths = {d.relative_path for d in docs}
    assert "profile.md" in paths
    assert "principles.md" in paths
    assert any(p.startswith("exemplars/") for p in paths)
    assert any(p.startswith("playbooks/") for p in paths)
    assert any("Alex Rivera" in d.text for d in docs)


def test_retrieval_finds_shared_db_pushback():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search("Should we share a billing database across teams?", top_k=4)
    assert hits
    top_paths = [h.chunk.path for h in hits]
    assert any("shared-db" in p or "slack" in p for p in top_paths)


def test_retrieval_finds_critique_playbook():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search("How do you run a first-pass critique?", top_k=4)
    assert hits
    assert any("critique" in h.chunk.path for h in hits)


def test_ask_retrieve_only_mode():
    cfg = load_config()
    assert cfg.generation.provider == "off"
    index, docs, chunks = build_index(cfg)
    save_index(cfg, docs, chunks)
    result = ask(cfg, "How does Alex write an ADR?", index=index)
    assert result.mode == "retrieve_only"
    assert "Retrieved passages" in result.answer or "canon" in result.answer.lower()


def test_init_blank_requires_force(tmp_path: Path, monkeypatch):
    # Build a tiny fake kit root
    (tmp_path / "runtime").mkdir()
    (tmp_path / "runtime" / "sibling.yaml").write_text(
        "canon_dir: canon\nruntime_dir: runtime\nderived_dir: derived\n"
        "retrieval:\n  backend: lexical\n  top_k: 3\n  chunk_size: 400\n  chunk_overlap: 40\n"
        "generation:\n  provider: \"off\"\n",
        encoding="utf-8",
    )
    (tmp_path / "runtime" / "system.md").write_text("sample", encoding="utf-8")
    canon = tmp_path / "canon"
    canon.mkdir()
    (canon / "profile.md").write_text("sample persona", encoding="utf-8")

    starter = tmp_path / "templates" / "starter"
    (starter / "canon").mkdir(parents=True)
    (starter / "canon" / "profile.md").write_text("# blank\n", encoding="utf-8")
    (starter / "runtime").mkdir(parents=True)
    (starter / "runtime" / "system.md").write_text("# blank system\n", encoding="utf-8")

    monkeypatch.chdir(tmp_path)
    cfg = load_config(tmp_path)

    try:
        init_blank(cfg, force=False)
        assert False, "expected FileExistsError"
    except FileExistsError:
        pass

    written = init_blank(cfg, force=True)
    assert (tmp_path / "canon" / "profile.md").read_text(encoding="utf-8").startswith("# Identity") or "blank" in (
        tmp_path / "canon" / "profile.md"
    ).read_text(encoding="utf-8")
    assert any("canon" in w for w in written)


def test_chunking_produces_ids():
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    chunks = chunk_corpus(docs, chunk_size=200, overlap=40)
    assert chunks
    assert all("::" in c.id for c in chunks)
