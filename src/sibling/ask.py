from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass

from sibling.config import SiblingConfig
from sibling.index import Hit, LexicalIndex, load_index


@dataclass(frozen=True)
class AskResult:
    question: str
    hits: list[Hit]
    answer: str
    mode: str  # retrieve_only | ollama


def format_context(hits: list[Hit]) -> str:
    blocks: list[str] = []
    for i, hit in enumerate(hits, start=1):
        pack = hit.chunk.pack_id or "root"
        blocks.append(
            f"[{i}] ({hit.chunk.kind}) {hit.chunk.path}  pack={pack}  "
            f"score={hit.score:.3f}\n{hit.chunk.text}"
        )
    return "\n\n---\n\n".join(blocks)


def retrieve_only_answer(question: str, hits: list[Hit]) -> str:
    if not hits:
        return (
            "No matching canon passages found.\n\n"
            "Add or edit files under canon/, then run `sibling index`.\n"
            "For language manuals, try e.g. sibling ask --pack php/7 \"…\"."
        )
    lines = [
        "Generation is off — showing retrieved canon for grounding.",
        "",
        f"Question: {question}",
        "",
        "Retrieved passages:",
        "",
    ]
    for i, hit in enumerate(hits, start=1):
        preview = hit.chunk.text.strip().replace("\n", " ")
        if len(preview) > 280:
            preview = preview[:277] + "..."
        pack = hit.chunk.pack_id or "root"
        lines.append(
            f"{i}. [{hit.chunk.kind}] {hit.chunk.path} "
            f"(pack {pack}, score {hit.score:.3f})"
        )
        lines.append(f"   {preview}")
        lines.append("")
    lines.append(
        "Enable Ollama in runtime/sibling.yaml (generation.provider: ollama) to synthesize."
    )
    return "\n".join(lines)


def _ollama_chat(cfg: SiblingConfig, system: str, user: str) -> str:
    url = cfg.generation.endpoint.rstrip("/") + "/api/chat"
    body = {
        "model": cfg.generation.model,
        "stream": False,
        "options": {
            "temperature": cfg.generation.temperature,
            "num_predict": cfg.generation.max_tokens,
        },
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        raise RuntimeError(
            f"Ollama request failed ({cfg.generation.endpoint}): {exc}. "
            "Is Ollama running?"
        ) from exc
    message = payload.get("message") or {}
    content = message.get("content")
    if not content:
        raise RuntimeError(f"Unexpected Ollama response: {payload!r}")
    # deepseek-r1 and similar reasoning models prefix answers with <think>…</think>.
    text = re.sub(r"<think>.*?</think>", "", str(content), flags=re.DOTALL)
    return text.strip()


def ask(
    cfg: SiblingConfig,
    question: str,
    index: LexicalIndex | None = None,
    *,
    pack_ids: list[str] | None = None,
    include_root: bool = False,
) -> AskResult:
    if index is None:
        from sibling.embed import load_search_index

        index = load_search_index(cfg)
    hits = index.search(
        question,
        top_k=cfg.retrieval.top_k,
        pack_ids=pack_ids,
        include_root=include_root,
    )
    provider = cfg.generation.provider.strip().lower()

    if provider in {"", "off", "none", "retrieve"}:
        return AskResult(
            question=question,
            hits=hits,
            answer=retrieve_only_answer(question, hits),
            mode="retrieve_only",
        )

    if provider != "ollama":
        raise ValueError(
            f"Unsupported generation.provider '{cfg.generation.provider}'. Use 'off' or 'ollama'."
        )

    system = ""
    if cfg.system_prompt_path.is_file():
        system = cfg.system_prompt_path.read_text(encoding="utf-8").strip()
    context = format_context(hits) if hits else "(no canon passages retrieved)"
    user = (
        f"Question:\n{question}\n\n"
        f"Retrieved canon:\n{context}\n\n"
        "Respond as the professional digital sibling using only this canon. "
        "If canon is insufficient, say what is missing."
    )
    answer = _ollama_chat(cfg, system=system, user=user)
    return AskResult(question=question, hits=hits, answer=answer, mode="ollama")
