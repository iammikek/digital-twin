# Versioned language packs

Language manuals and best practice live in **versioned packs** under canon. Storage stays markdown on disk — same format as the profession twin.

## Storage format

| What | Format |
|------|--------|
| Pack bodies | Markdown (`.md`) under `canon/languages/<lang>/<version>/` |
| Pack metadata | `pack.yaml` in that folder |
| Search cache | Rebuildable JSON in `derived/` |

Example pack id: `php/5`, `php/7`, `python/3.12`.

```text
canon/languages/php/7/
  pack.yaml
  profile.md
  principles.md
  exemplars/
  playbooks/
  manuals/          # your notes / permitted summaries only
```

## pack.yaml

```yaml
id: php/7
language: php
version: "7"
title: PHP 7 best practice
default: false
sources: []
```

- `default: true` — at most one default per language (informational for now; ask still requires `--pack` or uses profession root)
- Do not paste wholesale copyrighted manuals; keep notes and excerpts you are allowed to store

## CLI

```bash
sibling packs
sibling index
sibling ask --pack php/7 "Should we use class-name constructors?"
sibling ask --pack php/5 --pack php/7 "How did constructors change?"
sibling ask --pack php/7 --include-root "How would Alex review this PHP 7 PR?"
```

Without `--pack`, ask searches **profession root only** so language manuals do not leak into every answer.

## Adding a pack

1. Fill [`templates/language-pack-intake.md`](../templates/language-pack-intake.md)
2. Create `canon/languages/<lang>/<version>/` with `pack.yaml` + markdown
3. `sibling index`
4. Grade with real questions using `--pack`
