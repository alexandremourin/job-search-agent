---
description: Run the Adapter on one specific opening (URL or company/role) — prepare a CV + cover-letter package without going through Scout or Scorer.
---

Run the `adapter` sub-agent on this opening: $ARGUMENTS

## Behaviour
If `$ARGUMENTS` is a URL:
- Fetch the posting directly.
- Record it at status "Strong match" if it isn't in the pipeline yet (check
  `data/dedup-urls.txt` first).

If `$ARGUMENTS` is a company or role name:
- Find the matching opening in the pipeline (status "Strong match" / "Medium
  match"). If several match, ask the user to disambiguate.

## Then
The Adapter will: load `profile/profile.md`, research the company, tailor the CV
and write the cover letter, generate the package into `jobs/[slug]/`, and set the
status to "Ready to send".

Show the Adapter's report. Nothing is sent without explicit user validation.
