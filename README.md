# Digital Sibling

Local-first framework for a **professional digital sibling**: an augmented work surface grounded in your approved canon—not a opaque fine-tune.

## Layout

```text
canon/           # source of truth (edit this)
  profile.md
  principles.md
  exemplars/
  playbooks/
runtime/         # how the sibling behaves
  sibling.yaml
  system.md
derived/         # rebuildable index (safe to delete)
src/sibling/     # framework code
```

**Canon is portable identity.** The index is a cache. Rebuild anytime with `sibling index`.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

sibling status
sibling index
sibling ask "How do I usually decide whether to ship?"
```

Without an LLM configured, `ask` returns retrieved canon passages (useful for grounding checks). With Ollama running and `runtime/sibling.yaml` pointed at a model, `ask` synthesizes an answer from those passages.

## Commands

| Command | Purpose |
|---------|---------|
| `sibling status` | Show canon counts and index freshness |
| `sibling index` | Chunk canon and rebuild the local lexical index |
| `sibling ask "..."` | Retrieve (and optionally generate) a sibling response |
| `sibling pack` | Print a portability summary of what to copy |

## Portability

Take with you: `canon/`, `runtime/`, and this repo. Leave behind: `derived/`. On a new machine, install and run `sibling index`.
