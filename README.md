# Digital Sibling

**Automica Labs** construction kit for a **person / profession digital twin** — a local-first “digital sibling” grounded in editable canon, not an opaque fine-tune.

Clone it, ask the sample twin (**Alex Rivera**, fictional staff engineer), then replace the canon with your own.

## What you get

1. **Canon** – profile, principles, exemplars, playbooks (source of truth)
2. **Versioned language packs** – e.g. `canon/languages/php/5` and `php/7` (markdown + `pack.yaml`)
3. **Index** – rebuildable local lexical retrieval (`derived/`)
4. **Ask runtime** – retrieve passages; optionally synthesize via Ollama
5. **Intake** – profession questionnaire + language-pack intake
6. **Blank starter** – `sibling init blank --force` when you outgrow the sample

Design rule: **canon is the twin**. Weights are optional later; facts stay in markdown you can diff and pack.

Storage format: **markdown files** (plus YAML pack metadata and a rebuildable JSON index). No database and no fine-tuned weights in the core path.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
sibling status
sibling packs
sibling ask "Would Alex share a database across team boundaries?"
sibling ask --pack php/7 "Should we use class-name constructors?"
sibling ask --pack php/5 --pack php/7 "How did constructors change?" --show-hits
```

Core path needs no API key. Generation defaults to `off` (ranked canon passages). Without `--pack`, ask searches profession root only so language manuals stay scoped.

### Ollama synthesis (Docker)

Ollama runs in a container from [`docker-compose.yml`](docker-compose.yml), on host port `11435`:

```bash
docker compose up -d
docker compose exec ollama ollama pull deepseek-r1:14b
```

In `runtime/sibling.yaml`, set `generation.provider: ollama` (default is `"off"`, ranked passages only). The model is `deepseek-r1:14b` and the endpoint is `http://127.0.0.1:11435`.

Then re-run `sibling ask "…"`. `<think>…</think>` blocks from reasoning models are stripped from the answer.

## Build your own twin

1. Fill [`templates/intake.md`](templates/intake.md)
2. Optional: stage a LinkedIn export via [`imports/linkedin/README.md`](imports/linkedin/README.md)
3. Either edit the sample under `canon/` or run `sibling init blank --force` and start clean
4. Promote answers into `canon/profile.md`, `principles.md`, `exemplars/`, `playbooks/`
5. Tune `runtime/system.md` red lines and output shape
6. `sibling index` and grade with real questions

```bash
sibling pack   # what to copy to another machine
```

## Layout

```text
canon/                 # twin memory (sample = Alex Rivera)
canon/languages/       # versioned packs (sample php/5, php/7)
runtime/               # sibling.yaml + system.md
templates/intake.md    # questionnaire for a new twin
templates/language-pack-intake.md
templates/starter/     # blank canon scaffold
imports/linkedin/      # LinkedIn staging (dumps gitignored; README tracked)
docs/language-packs.md # pack format and CLI
derived/               # rebuildable index (gitignored)
src/sibling/           # kit code
tests/                 # offline pytest suite
```

## Language packs

See [`docs/language-packs.md`](docs/language-packs.md). Sample packs ship for **php/5** and **php/7** so version scoping is demoable immediately.

## Commands

| Command | Purpose |
|---------|---------|
| `sibling status` | Canon counts, packs, and index freshness |
| `sibling packs` | List versioned language packs |
| `sibling index` | Rebuild lexical index from canon |
| `sibling ask "…"` | Retrieve root profession canon |
| `sibling ask --pack php/7 "…"` | Retrieve a language pack (repeatable) |
| `sibling init blank --force` | Replace sample with blank starter |
| `sibling pack` | Portability checklist |

## Lab thesis

A usable profession twin is less “train a model on everything” and more **curate judgment artifacts**, retrieve them, and refuse when evidence is missing. This kit makes that loop obvious and portable.
