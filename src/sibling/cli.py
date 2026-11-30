from __future__ import annotations

import argparse
import sys

from sibling import __version__
from sibling.ask import ask
from sibling.canon import discover_canon
from sibling.config import load_config
from sibling.index import build_index, index_is_stale, save_index
from sibling.initkit import init_blank
from sibling.packs import discover_packs, resolve_pack_ids


def _cmd_status(_: argparse.Namespace) -> int:
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    packs = discover_packs(cfg.canon_dir)
    stale = index_is_stale(cfg, docs)
    by_kind: dict[str, int] = {}
    root_docs = [d for d in docs if d.pack_id is None]
    for d in root_docs:
        by_kind[d.kind] = by_kind.get(d.kind, 0) + 1

    print(f"digital-sibling {__version__}")
    print(f"root:     {cfg.root}")
    print(
        f"canon:    {cfg.canon_dir} ({len(docs)} docs, "
        f"{sum(len(d.text) for d in docs)} chars)"
    )
    print(f"  profession root: {len(root_docs)} docs")
    for kind, count in sorted(by_kind.items()):
        print(f"    - {kind}: {count}")
    print(f"  language packs: {len(packs)}")
    for pack in packs:
        n = sum(1 for d in docs if d.pack_id == pack.id)
        default = " (default)" if pack.default else ""
        print(f"    - {pack.id}: {pack.title} — {n} docs{default}")
    print(f"runtime:  {cfg.runtime_dir}")
    print(f"derived:  {cfg.derived_dir}")
    print(f"index:    {'missing' if not cfg.index_path.exists() else cfg.index_path}")
    print(f"stale:    {stale}")
    print(f"retrieve: {cfg.retrieval.backend} top_k={cfg.retrieval.top_k}")
    print(
        f"generate: {cfg.generation.provider}"
        + (f" ({cfg.generation.model})" if cfg.generation.provider != "off" else "")
    )
    return 0


def _cmd_packs(_: argparse.Namespace) -> int:
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    packs = discover_packs(cfg.canon_dir)
    if not packs:
        print("No language packs under canon/languages/<lang>/<version>/")
        print("See docs/language-packs.md")
        return 0
    for pack in packs:
        n = sum(1 for d in docs if d.pack_id == pack.id)
        default = " [default]" if pack.default else ""
        print(f"{pack.id}{default}")
        print(f"  title:    {pack.title}")
        print(f"  language: {pack.language}")
        print(f"  version:  {pack.version}")
        print(f"  docs:     {n}")
        if pack.sources:
            print(f"  sources:  {', '.join(pack.sources)}")
    return 0


def _cmd_index(ns: argparse.Namespace) -> int:
    cfg = load_config()
    index, docs, chunks = build_index(cfg)
    save_index(cfg, docs, chunks)
    packs = discover_packs(cfg.canon_dir)
    print(f"Indexed {len(docs)} canon docs → {len(chunks)} chunks")
    print(f"Packs: {len(packs)}" + (f" ({', '.join(p.id for p in packs)})" if packs else ""))
    print(f"Wrote {cfg.index_path.relative_to(cfg.root)}")
    print(f"Wrote {cfg.meta_path.relative_to(cfg.root)}")
    if getattr(ns, "embed", False):
        from sibling.embed import build_embeddings

        print(f"Embedding {len(chunks)} chunks with {cfg.embedding.model} via {cfg.embedding.endpoint} …")
        try:
            count = build_embeddings(cfg, chunks)
        except RuntimeError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(f"Wrote {cfg.embeddings_path.relative_to(cfg.root)} ({count} vectors)")
    _ = index
    return 0


def _cmd_ask(ns: argparse.Namespace) -> int:
    cfg = load_config()
    if not cfg.index_path.exists() or index_is_stale(cfg):
        print("Index missing or stale; rebuilding…", file=sys.stderr)
        index, docs, chunks = build_index(cfg)
        save_index(cfg, docs, chunks)
    else:
        index = None

    question = " ".join(ns.question).strip()
    if not question:
        print(
            'Provide a question, e.g. sibling ask --pack php/7 "How do constructors work?"',
            file=sys.stderr,
        )
        return 2

    packs = discover_packs(cfg.canon_dir)
    try:
        pack_ids = resolve_pack_ids(ns.pack, packs=packs)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    # Without --pack: root-only (safe default). With --pack: those packs.
    # --include-root adds profession canon alongside packs.
    include_root = bool(ns.include_root)
    if pack_ids is None and include_root:
        # Explicit "search everything"
        include_root = True
        pack_ids = None
        # search with pack_ids None + include_root True = all chunks
        result = ask(
            cfg,
            question,
            index=index,
            pack_ids=None,
            include_root=True,
        )
    elif pack_ids is None:
        result = ask(cfg, question, index=index, pack_ids=None, include_root=False)
    else:
        result = ask(
            cfg,
            question,
            index=index,
            pack_ids=pack_ids,
            include_root=include_root,
        )

    print(result.answer)
    if ns.show_hits and result.hits:
        print("\n--- hits ---")
        for i, hit in enumerate(result.hits, start=1):
            pack = hit.chunk.pack_id or "root"
            print(
                f"{i}. {hit.chunk.path} [{hit.chunk.kind}] "
                f"pack={pack} score={hit.score:.3f}"
            )
    return 0


def _cmd_pack(_: argparse.Namespace) -> int:
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    portable = [
        "canon/",
        "runtime/sibling.yaml",
        "runtime/system.md",
        "templates/",
        "pyproject.toml",
        "src/sibling/",
        "README.md",
        "docs/",
    ]
    ephemeral = ["derived/", ".venv/"]
    print("Portable kit + identity (copy these):")
    for p in portable:
        print(f"  ✓ {p}")
    print("\nEphemeral (rebuild on the other machine):")
    for p in ephemeral:
        print(f"  · {p}")
    print(f"\nCanon docs: {len(docs)}")
    print("On a new machine: pip install -e . && sibling index")
    print("Canon is the twin. There is no fine-tuned weight file in this kit.")
    return 0


def _cmd_init(ns: argparse.Namespace) -> int:
    cfg = load_config()
    if ns.target != "blank":
        print("Only `sibling init blank` is supported in this version.", file=sys.stderr)
        return 2
    try:
        written = init_blank(cfg, force=ns.force)
    except FileExistsError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print("Initialized blank canon from templates/starter/")
    for item in written:
        print(f"  · {item}")
    print("Next: fill templates/intake.md, promote answers into canon/, then sibling index")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sibling",
        description=(
            "Digital Sibling construction kit: local-first profession twin "
            "over editable canon (Automica Labs)."
        ),
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_status = sub.add_parser("status", help="Show canon, packs, and index status")
    p_status.set_defaults(func=_cmd_status)

    p_packs = sub.add_parser("packs", help="List versioned language packs")
    p_packs.set_defaults(func=_cmd_packs)

    p_index = sub.add_parser("index", help="Rebuild derived index from canon")
    p_index.add_argument(
        "--embed",
        action="store_true",
        help="Also embed chunks via Ollama for hybrid search (needs numpy and an embedding model)",
    )
    p_index.set_defaults(func=_cmd_index)

    p_ask = sub.add_parser("ask", help="Ask the sibling (retrieve + optional LLM)")
    p_ask.add_argument("question", nargs="+", help="Question text")
    p_ask.add_argument(
        "--pack",
        action="append",
        default=[],
        metavar="LANG/VER",
        help="Scope retrieval to a language pack (repeatable), e.g. php/7",
    )
    p_ask.add_argument(
        "--include-root",
        action="store_true",
        help="Include profession-root canon (and with no --pack, search all packs too)",
    )
    p_ask.add_argument(
        "--show-hits",
        action="store_true",
        help="Also print ranked canon hit paths",
    )
    p_ask.set_defaults(func=_cmd_ask)

    p_pack = sub.add_parser("pack", help="Explain what to copy to move the sibling")
    p_pack.set_defaults(func=_cmd_pack)

    p_init = sub.add_parser(
        "init",
        help="Replace sample canon with a blank starter (your own twin)",
    )
    p_init.add_argument(
        "target",
        choices=["blank"],
        help="blank = copy templates/starter into canon/",
    )
    p_init.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing canon files",
    )
    p_init.set_defaults(func=_cmd_init)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    ns = parser.parse_args(argv)
    try:
        return int(ns.func(ns))
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except (ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
