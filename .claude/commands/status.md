---
description: Show a summary of the pipeline — counts by status and the top strong matches awaiting action.
---

Summarize the current pipeline (the Notion database if the Notion MCP is
configured, otherwise `data/pipeline.md`).

Group openings by status and print:

```
Job-search pipeline — [DATE]
────────────────────────────────
Status          | Count
────────────────|──────
To score        | X
Strong match    | X
Medium match    | X
Skip            | X
Ready to send   | X
To fix          | X
Sent            | X
────────────────|──────
Total           | X

Top strong matches awaiting action
1. [Score/10] [Title] — [Company] — [Location]
2. ...

Ready to send (validation required)
1. [Title] — [Company]
   CV : [path]
   CL : [path]
```

Omit any empty row or section.
