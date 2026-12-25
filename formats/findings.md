# Format — findings

Where a researcher writes up what a pass actually established: the facts, each with a status and a
source; the places, with coordinates read from a source; the next steps; and the namesakes rejected
(so nobody checks them again).

File: `research_log/findings_<researcher-id>.json` — valid JSON. A runnable example is in
[`../example/findings_demo.json`](../example/findings_demo.json).

## Shape

```json
{
  "researcher": "line-1 researcher",
  "date": "2026-12-11",
  "summary": ["3 to 6 short sentences with the main results"],
  "people": {
    "demo-grandmother": {
      "facts": [
        {"text": "one or two short sentences", "certainty": "record",
         "source": "source name", "url": "https://..."}
      ],
      "photos": [
        {"file": "candidates/<id>/name.jpg", "caption": "who or what it shows",
         "page_url": "https://...", "rights": "who published it and under what terms"}
      ]
    },
    "line1": {"facts": [], "photos": []}
  },
  "places": [
    {"name": "Verkhniy Log", "lat": 0.0, "lon": 0.0,
     "text": "why the place matters", "url": "https://..."}
  ],
  "next_steps": [
    {"text": "what to do next", "who": "the archive or office to ask",
     "cost": "price when known", "url": "https://..."}
  ],
  "rejected": [
    {"text": "the namesake and why it is not ours", "url": "https://..."}
  ]
}
```

## Rules

- Keys under `people` are registry `id`s (see [registry.md](registry.md)); use `line1`...`lineN`
  for facts about a whole line.
- `certainty` is one of the five status words from
  [docs/03](../docs/03-evidence-and-coverage.md): `record`, `lead`, `context`, `family`, `conflict`.
- A **family story and a document never merge** into one fact. They are two facts, side by side,
  each with its own `certainty`.
- Give coordinates only when you read them from a source. "Somewhere in the region" is a region,
  not a point.
- `photos`: save only openly published images; record the page, the image address, who published it,
  and the stated rights. Keep watermarks.
- `rejected` is not optional bookkeeping — a logged rejected namesake is what stops the next pass
  from re-checking it.
