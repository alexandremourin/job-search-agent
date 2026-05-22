# job-search-agent

**A multi-agent job-search pipeline that runs on Claude Code: it finds openings, scores them, tailors a CV + cover letter for the strong matches, and reviews each package — you validate everything before sending.**

> Template repo — fill the placeholders in `profile/` and `config/` with your own
> details. No personal data ships here.

### The problem

Applying well is slow and repetitive: trawl job boards, judge fit, tailor a CV and
a cover letter to each posting, keep track of it all — and never send something
sloppy or untrue. Doing it by hand doesn't scale; doing it with a single prompt
produces generic, ungrounded applications.

### What it does

Four specialized agents run as a pipeline, each with one job:

- **Scout** → finds new, relevant openings (web/Exa search + career portals),
  de-duplicated.
- **Scorer** → rates each opening 0-10 against your rubric and parses it into
  structured data.
- **Adapter** → tailors your CV (ATS keywords only, never fabricated) and writes a
  grounded cover letter, producing ATS-compatible DOCX/PDF.
- **Reviewer** → proofreads every package for grounding, consistency, and typos.

You stay in control: the agents **prepare**, you **validate**, nothing is ever
auto-submitted.

> _Screenshot placeholder — add a capture of the pipeline running in Claude Code._
> `assets/screenshot.png`

### Why it matters

Decomposing the work into specialized agents makes each application **tailored and
defensible** (every claim is sourced in your profile), while the pipeline handles
the volume. It's a practical demonstration of agent orchestration on Claude Code —
routing, sub-agents, slash commands, MCP tools, and human-in-the-loop validation.

---

## Architecture

```
/daily  ──>  Scout ──> Scorer ──> Adapter ──> Reviewer ──> (you validate) ──> send
             find      score      tailor       proofread
              │          │          │             │
        config/     scoring     profile/ +    grounding
        sources     rubric      company note   checks
```

- **Agents** live in `.claude/agents/` (Claude Code sub-agents).
- **Commands** live in `.claude/commands/` (`/daily`, `/scan`, `/adapt`, `/status`).
- **State** is a simple status flow: `To score → Strong/Medium/Skip → Ready to send → Sent`,
  stored in a Notion database (if the Notion MCP is set) or a local markdown file.
- **Optional MCP servers**: Notion (pipeline DB), Exa (search), Firecrawl (scrape).
  Each agent falls back gracefully when a server isn't configured.

The **CV / cover-letter generators** (`scripts/generate_cv.py`,
`scripts/generate_lm.py`) are plain Python (`python-docx`) and produce
ATS-compatible documents — usable on their own, no Claude needed.

---

## Run it yourself

### 1. The document generators (standalone, no key)
```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/generate_cv.py examples/cv_data.sample.json out_cv.docx
.venv/bin/python scripts/generate_lm.py examples/lm_data.sample.json out_cl.docx
```
This produces a clean ATS CV and cover letter from JSON — try it right away.

### 2. The full agent pipeline (in Claude Code)
1. Open this folder in [Claude Code](https://claude.com/claude-code).
2. Copy the templates and fill them in:
   ```bash
   cp profile/profile.example.md profile/profile.md
   cp config/scoring-criteria.example.md config/scoring-criteria.md
   cp config/sources.example.md config/sources.md
   ```
3. (Optional) Configure MCP servers — Notion, Exa, Firecrawl — for the richest
   experience. Without them, the agents fall back to web search and ask you to
   paste postings.
4. Run a command:
   - `/scan` — find new openings
   - `/daily` — the full Scout → Scorer → Adapter → Reviewer pipeline
   - `/adapt <url>` — prepare one application
   - `/status` — see the pipeline

Your filled-in `profile/`, `config/`, `data/`, and `jobs/` are git-ignored, so
your personal data never leaves your machine.

---

## License

[MIT](LICENSE) © 2026 Alexandre Mourin.

*An original Claude Code multi-agent system, shared as a template. Built and used
for a real job search — personal data removed.*
