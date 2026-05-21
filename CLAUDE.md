# Job Search Agent

A multi-agent job-search pipeline that runs on [Claude Code](https://claude.com/claude-code).
It **finds** relevant openings, **scores** them against your criteria, **adapts** a
tailored CV + cover letter for the strong matches, and **reviews** every package
before you send it. You validate everything; the agent never submits anything.

> This is a **template**. Fill the placeholders in `profile/` and `config/` with
> your own details. No personal data ships in this repo.

## Who you are (fill this in)
Edit `profile/profile.md` with your background, target roles, and constraints.
The agents read it as the single source of truth and never invent anything.

- Target roles: `{{e.g. junior strategy consulting / AI roles}}`
- Current role: `{{your current role}}`
- Location / mobility: `{{your constraints}}`

## Agents (`.claude/agents/`)
- `scout.md` — finds new openings (web search + career portals)
- `scorer.md` — rates and filters openings against your criteria
- `adapter.md` — tailors CV + cover letter for strong matches
- `reviewer.md` — proofreads each package before you validate

## Commands (`.claude/commands/`)
- `/daily` — full morning pipeline: Scout → Scorer → Adapter → Reviewer
- `/scan` — Scout only
- `/adapt [url]` — Adapter on one specific opening
- `/status` — pipeline summary (counts by status, top matches)

## Key files
- `profile/profile.md` — your full profile (single source of truth)
- `profile/cv_base.json` — your base CV as structured data
- `config/scoring-criteria.md` — the scoring rubric
- `config/sources.md` — job boards and target companies
- `data/pipeline.md` — inbox of URLs to process *(you create this locally)*
- `data/dedup-urls.txt` — already-processed URLs *(local)*

## Tooling (MCP, optional)
The pipeline is designed to use MCP servers when available, with graceful
fallbacks:
- **Notion** — a database of openings (set your own database id in `.env`/config)
- **Exa / web search** — semantic search for openings
- **Firecrawl** — extract job-posting content
- **Filesystem** — local file access

If an MCP server is not configured, the corresponding agent falls back to the
tools it has (e.g. plain web search) or asks you to paste the posting.

## Absolute rules
1. **Never** submit an application without your explicit validation.
2. **Never** invent experience, numbers, or skills not in `profile/`.
3. Always check an URL against `data/dedup-urls.txt` before adding it.
4. If an opening scores below the threshold → mark `Skip`, do not delete.
5. Keep every claim defensible in an interview — cite the profile, not fluff.
