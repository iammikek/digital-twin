# LinkedIn → canon

Use **your** LinkedIn export as raw material for a profession twin.  
Do **not** scrape LinkedIn; use the official data download and copy you control.

Raw dumps stay here. **Canon** is what the sibling retrieves — promote only what you’d stand behind at work.

## 1. Get a copy of your data

1. LinkedIn → **Settings & Privacy** → **Data privacy** → **Get a copy of your data**
2. Request at least: profile, positions/experience, education, skills  
   Optionally: posts / articles / shares if you want voice samples
3. Unzip the archive into this folder, e.g.:

```text
imports/linkedin/
  README.md          ← this file (tracked)
  2026-08-13/        ← your unzip (gitignored)
    Profile.csv
    Positions.csv
    ...
```

Or drop a single zip here and unzip locally. Everything except this README is gitignored.

## 2. What to keep vs skip

| Keep (candidates) | Skip |
|-------------------|------|
| Headline + About | Endorsement noise |
| Experience bullets that state mandate / outcomes | Other people’s comments |
| Posts or articles **you** wrote in your voice | Recruiter fluff you don’t mean |
| Recurring themes (“I own…”, “I push back on…”) | Secrets, client names, unreleased numbers |

LinkedIn is a résumé surface. The twin needs **judgment and voice**, not every job row.

## 3. Promote into canon

Map curated excerpts (rewrite into clean markdown; don’t paste CSV blobs):

| LinkedIn material | Canon target |
|-------------------|--------------|
| Headline, About, role/mandate | `canon/profile.md` |
| Themes from Experience (“how I decide / what I own”) | `canon/principles.md` |
| Strong posts, articles, or Experience stories in your voice | `canon/exemplars/*.md` (one file each) |
| Repeatable methods you describe often | `canon/playbooks/*.md` |

Checklist:

- [ ] Scrub employer secrets, customer names, private URLs
- [ ] Label each exemplar with why it sounds like you
- [ ] Fill gaps with [`templates/intake.md`](../../templates/intake.md) (LinkedIn alone is thin on red lines)
- [ ] Update `runtime/system.md` if the twin’s job surface changed
- [ ] Leave raw CSV/JSON **out** of `canon/` so it isn’t retrieved as junk

Optional: start clean before promoting:

```bash
sibling init blank --force
```

## 4. Index and grade

```bash
sibling index
sibling ask "How do I usually describe what I do?"
sibling ask "What kind of work do I say yes to?"
sibling ask "What do I push back on?"
```

For each answer: **like me / off / invented**.  
Off or invented → edit canon (don’t dump more LinkedIn noise).

## 5. Rules

- Official export + your own copy/paste only — no scraping, no credential sharing with agents
- Prefer 10 strong excerpts over the whole zip
- Canon is portable identity; this folder is a disposable staging area
