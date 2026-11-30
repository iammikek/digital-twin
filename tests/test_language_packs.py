from __future__ import annotations

from sibling.ask import ask
from sibling.canon import discover_canon
from sibling.config import load_config
from sibling.index import build_index
from sibling.packs import discover_packs, pack_id_from_relative_path, resolve_pack_ids


def test_pack_id_from_path():
    assert pack_id_from_relative_path("languages/php/7/principles.md") == "php/7"
    assert pack_id_from_relative_path("languages/php/5/exemplars/x.md") == "php/5"
    assert pack_id_from_relative_path("profile.md") is None
    assert pack_id_from_relative_path("exemplars/foo.md") is None


def test_discover_sample_php_packs():
    cfg = load_config()
    packs = discover_packs(cfg.canon_dir)
    ids = {p.id for p in packs}
    assert "php/5" in ids
    assert "php/7" in ids
    php7 = next(p for p in packs if p.id == "php/7")
    assert php7.default is False
    assert php7.language == "php"
    assert php7.version == "7"
    php86 = next(p for p in packs if p.id == "php/8.6")
    assert php86.default is True
    assert php86.language == "php"
    assert php86.version == "8.6"


def test_canon_docs_carry_pack_id():
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    by_pack = {}
    for d in docs:
        by_pack.setdefault(d.pack_id, []).append(d.relative_path)
    assert None in by_pack
    assert any(p.startswith("profile") or p == "profile.md" for p in by_pack[None])
    assert "php/5" in by_pack
    assert "php/7" in by_pack
    assert all(p.startswith("languages/php/5/") for p in by_pack["php/5"])
    assert all(p.startswith("languages/php/7/") for p in by_pack["php/7"])


def test_php7_ask_excludes_php5_chunks():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search(
        "class-name constructors Widget",
        top_k=8,
        pack_ids=["php/7"],
    )
    assert hits
    assert all(h.chunk.pack_id == "php/7" for h in hits)
    assert not any("php/5" in h.chunk.path for h in hits)


def test_php5_ask_excludes_php7_chunks():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search(
        "class-name constructors Widget mysql",
        top_k=8,
        pack_ids=["php/5"],
    )
    assert hits
    assert all(h.chunk.pack_id == "php/5" for h in hits)
    assert not any("php/7" in h.chunk.path for h in hits)


def test_default_ask_is_root_only():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search("PHP constructors mysql each create_function", top_k=10)
    # Safe default: profession root only — no language pack leakage.
    assert all(h.chunk.pack_id is None for h in hits)


def test_multi_pack_compare():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search(
        "constructors",
        top_k=10,
        pack_ids=["php/5", "php/7"],
    )
    packs = {h.chunk.pack_id for h in hits}
    assert packs <= {"php/5", "php/7"}
    assert "php/5" in packs or "php/7" in packs


def test_resolve_pack_ids():
    cfg = load_config()
    packs = discover_packs(cfg.canon_dir)
    assert resolve_pack_ids(None, packs=packs) is None
    assert resolve_pack_ids([], packs=packs) is None
    assert resolve_pack_ids(["php/7"], packs=packs) == ["php/7"]
    assert resolve_pack_ids(["php/7", "php/5"], packs=packs) == ["php/7", "php/5"]
    try:
        resolve_pack_ids(["php/99"], packs=packs)
        assert False, "expected ValueError"
    except ValueError:
        pass


def test_ask_with_pack():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    result = ask(
        cfg,
        "Should we use class-name constructors?",
        index=index,
        pack_ids=["php/7"],
    )
    assert result.mode == "retrieve_only"
    assert result.hits
    assert all(h.chunk.pack_id == "php/7" for h in result.hits)


def test_ollama_strips_think_blocks(monkeypatch):
    import io
    import json as _json

    from sibling import ask as ask_mod

    body = {"message": {"content": "<think>private reasoning</think>\nUse `unknown` for input."}}

    class _Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    monkeypatch.setattr(
        ask_mod.urllib.request,
        "urlopen",
        lambda req, timeout=120: _Resp(_json.dumps(body).encode("utf-8")),
    )
    cfg = load_config()
    out = ask_mod._ollama_chat(cfg, "sys", "user")
    assert out == "Use `unknown` for input."


def test_authored_pack_files_outrank_manuals():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search("Should I store a derived value in state?", top_k=6, pack_ids=["react/19"])
    assert hits
    top_kinds = [h.chunk.kind for h in hits[:3]]
    assert "manuals" not in top_kinds
    assert any(h.chunk.path.endswith("principles.md") for h in hits[:3]) or any(
        "playbooks" in h.chunk.path for h in hits[:3]
    )


def test_title_match_outranks_mentions_in_manual():
    cfg = load_config()
    index, _, _ = build_index(cfg)
    hits = index.search("What does strlen return?", top_k=3, pack_ids=["php/8.6"])
    assert hits
    assert hits[0].chunk.path.endswith("reference/strings/functions/strlen.md")


def test_stopwords_do_not_drive_ranking():
    from sibling.index import STOPWORDS, tokenize

    assert "what" in STOPWORDS and "does" in STOPWORDS
    assert "strlen" not in STOPWORDS
    assert tokenize("What does strlen return?")  # tokenizer unchanged


def test_hybrid_index_fuses_semantic_and_respects_packs(monkeypatch):
    np = __import__("pytest").importorskip("numpy")
    from sibling import embed as em
    from sibling.chunk import Chunk
    from sibling.index import LexicalIndex

    chunks = [
        Chunk(id="a::0", path="a.md", kind="manuals", text="strlen returns the length of a string", start=0, end=10, pack_id="p"),
        Chunk(id="b::0", path="b.md", kind="manuals", text="pipe chains callables left to right", start=0, end=10, pack_id="p"),
        Chunk(id="c::0", path="c.md", kind="manuals", text="unrelated cooking recipe bread", start=0, end=10, pack_id="q"),
    ]
    lexical = LexicalIndex(chunks)
    vectors = np.array([[1, 0], [0, 1], [0.7, 0.7]], dtype=np.float32)
    ids = [c.id for c in chunks]
    cfg = load_config()
    # Query vector points at b.md; no keyword overlap with any chunk.
    monkeypatch.setattr(em, "embed_texts", lambda cfg, texts: [[0.0, 1.0]] * len(texts))
    index = em.HybridIndex(cfg, lexical, vectors, ids)

    hits = index.search("streamlined sequence wording", top_k=3, pack_ids=["p"])
    assert hits and hits[0].chunk.id == "b::0"
    assert all(h.chunk.pack_id == "p" for h in hits)
    # c.md is closest to the query vector but lives in another pack, so it must not appear.
    assert not any(h.chunk.id == "c::0" for h in index.search("bread", top_k=3, pack_ids=["p"]))
