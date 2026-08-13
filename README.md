# Digital Sibling

**Automica Labs** construction kit for a **person / profession digital twin** — a local-first “digital sibling” grounded in editable canon, not an opaque fine-tune.

Site page (when published): https://automica.io/digital-sibling.html

Clone it, ask the sample twin (**Alex Rivera**, fictional staff engineer), then replace the canon with your own.

## What you get

1. **Canon** – profile, principles, exemplars, playbooks (source of truth)
2. **Index** – rebuildable local lexical retrieval (`derived/`)
3. **Ask runtime** – retrieve passages; optionally synthesize via Ollama
4. **Intake** – questionnaire to capture someone else’s (or your) profession surface
5. **Blank starter** – `sibling init blank --force` when you outgrow the sample

Design rule: **canon is the twin**. Weights are optional later; facts stay in markdown you can diff and pack.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
sibling status
sibling ask "Would Alex share a database across team boundaries?"
sibling ask "How does Alex run a first-pass critique?" --show-hits
```

Core path needs no API key. Generation defaults to `off` (ranked canon passages).

### Optional Ollama synthesis

In `runtime/sibling.yaml`:

```yaml
generation:
  provider: ollama
  model: llama3.2
```

Then re-run `sibling ask "…"`.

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
runtime/               # sibling.yaml + system.md
templates/intake.md    # questionnaire for a new twin
templates/starter/     # blank canon scaffold
imports/linkedin/      # LinkedIn staging (dumps gitignored; README tracked)
derived/               # rebuildable index (gitignored)
src/sibling/           # kit code
tests/                 # offline pytest suite
```

## Commands

| Command | Purpose |
|---------|---------|
| `sibling status` | Canon counts and index freshness |
| `sibling index` | Rebuild lexical index from canon |
| `sibling ask "…"` | Retrieve (and optionally generate) |
| `sibling init blank --force` | Replace sample with blank starter |
| `sibling pack` | Portability checklist |

## Lab thesis

A usable profession twin is less “train a model on everything” and more **curate judgment artifacts**, retrieve them, and refuse when evidence is missing. This kit makes that loop obvious and portable.
