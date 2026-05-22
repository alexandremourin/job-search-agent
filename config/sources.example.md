# Sources (template — copy to sources.md)

## Search queries
Queries the Scout runs on web/Exa search. Be specific.
- "{{role}} {{city}} junior"
- "{{role}} hiring {{year}}"
- "{{sector}} {{role}} apply"

## Job boards
- https://www.linkedin.com/jobs/
- https://www.welcometothejungle.com/
- {{add your boards}}

## Target companies (career pages)
List companies whose career pages the Scout should monitor. These are public
examples — replace with your own targets.
- Example Strategy Co — https://example.com/careers
- {{company}} — {{careers url}}

> A machine-readable version can live in `config/portals.yml`:
> ```yaml
> - name: Example Strategy Co
>   url: https://example.com/careers
>   track: consulting
> ```
