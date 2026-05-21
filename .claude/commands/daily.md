---
description: Full morning pipeline — Scout → Scorer → Adapter → Reviewer in order. Each agent waits for the previous one.
---

Run the complete job-search pipeline in this order. Each stage waits for the
previous one and prints its report before continuing.

## Step 1 — Scout
Use the `scout` sub-agent to find new openings and add them at status
"To score". Wait for it and show its report.

## Step 2 — Scorer
Use the `scorer` sub-agent to score every opening at status "To score".
Wait for it and show its report.

## Step 3 — Adapter
Use the `adapter` sub-agent to prepare CV + cover-letter packages for every
opening at status "Strong match". Wait for it and show its report.

## Step 4 — Reviewer
Use the `reviewer` sub-agent to proofread every package at status
"Ready to send". Show its report and wait for explicit user validation before
anything is sent.

## Final summary
```
Daily pipeline done — [DATE]

Scout    : X new openings
Scorer   : Y strong | Z medium | W skip
Adapter  : N packages prepared
Reviewer : M OK (awaiting validation) | K to fix

Nothing sent. User validation required.
```
