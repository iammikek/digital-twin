from __future__ import annotations

import argparse
import sys

from sibling import __version__
from sibling.ask import ask
from sibling.canon import discover_canon
from sibling.config import load_config
from sibling.index import build_index, index_is_stale, save_index
from sibling.initkit import init_blank


def _cmd_status(_: argparse.Namespace) -> int:
    cfg = load_config()
    docs = discover_canon(cfg.canon_dir)
    stale = index_is_stale(cfg, docs)
    by_kind: dict[str, int] = {}
    for d in docs:
        by_kind[d.kind] = by_kind.get(d.kind, 0) + 1

    print(f"digital-sibling {__version__}")
    print(f"root:     {cfg.root}")
    print(f"canon:    {cfg.canon_dir} ({len(docs)} docs, {sum(len(d.text) for d in docs)} chars)")
    for kind, count in sorted(by_kind.items()):
        print(f"  - {kind}: {count}")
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


def _cmd_index(_: argparse.Namespace) -> int:
    cfg = load_config()
    index, docs, chunks = build_index(cfg)
    save_index(cfg, docs, chunks)
    print(f"Indexed {len(docs)} canon docs → {len(chunks)} chunks")
    print(f"Wrote {cfg.index_path.relative_to(cfg.root)}")
    print(f"Wrote {cfg.meta_path.relative_to(cfg.root)}")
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
            'Provide a question, e.g. sibling ask "Would Alex share a database across teams?"',
            file=sys.stderr,
        )
        return 2

    result = ask(cfg, question, index=index)
    print(result.answer)
    if ns.show_hits and result.hits:
        print("\n--- hits ---")
        for i, hit in enumerate(result.hits, start=1):
            print(f"{i}. {hit.chunk.path} [{hit.chunk.kind}] score={hit.score:.3f}")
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

    p_status = sub.add_parser("status", help="Show canon and index status")
    p_status.set_defaults(func=_cmd_status)

    p_index = sub.add_parser("index", help="Rebuild derived index from canon")
    p_index.set_defaults(func=_cmd_index)

    p_ask = sub.add_parser("ask", help="Ask the sibling (retrieve + optional LLM)")
    p_ask.add_argument("question", nargs="+", help="Question text")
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
