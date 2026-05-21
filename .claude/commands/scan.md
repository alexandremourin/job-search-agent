---
description: Run the Scout only — find new openings and add them to the pipeline at status "To score".
---

Use the `scout` sub-agent to find new, relevant openings.

The Scout will:
1. Load `data/dedup-urls.txt`, `config/sources.md`, and `config/portals.yml`.
2. Run web/Exa searches and fetch the target career portals.
3. De-duplicate against already-processed URLs.
4. Add new openings at status "To score".
5. Update `data/dedup-urls.txt`.

Show the Scout's full report at the end.
