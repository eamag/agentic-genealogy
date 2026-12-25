# Format — the registry (`people.json`)

One file holds every known relative, who is whose parent or spouse (with the evidence for it), and
the open kinship questions. Everything else — the research log, the findings, the map, the exported
tree — points to a person by their `id`. This is the single source of truth.

Why one file: without it, a person ends up spread across tree cards, side cards, a people table, map
lists, photo lists, and journals — and who-is-whose-parent exists only as lines drawn by hand. A
relative named only in a letter gets lost. One file fixes all of that.

A runnable synthetic example is in [`../example/people.json`](../example/people.json).

## Top-level shape

```json
{
  "meta":       { "version": "1.0", "updated": "2026-12-25", "root": "demo-you" },
  "persons":    [ ... ],
  "relations":  [ ... ],
  "hypotheses": [ ... ],
  "dna_matches":[ ... ],
  "aliases":    [ ... ]
}
```

## A person

```json
{
  "id": "demo-great-grandmother",
  "name": {"surname": "Sokolova", "given": "Maria", "patronymic": "Ivanovna", "birth_surname": "", "aka": []},
  "sex": "F",
  "display": "Maria Ivanovna Sokolova",
  "role": "great-grandmother",
  "generation": -3,
  "lines": [1],
  "side": "ours",
  "kind": "person",
  "confidence": "probable",
  "living": false,
  "birth": {"year": null, "year_min": 1890, "year_max": 1900, "approx": true, "place": "verkhniy-log"},
  "death": {"year": 1961, "place": "verkhniy-log"},
  "places": ["verkhniy-log"],
  "sources": ["findings_demo.json#maria"],
  "note": ""
}
```

- `id` never changes. Logs, photos, map, and page cards all use it.
- `generation`: `0` is you, `-1` your parents, `-2` grandparents, `+1` your children.
- `confidence`: `documented` (a record exists), `probable` (family words or a strong match),
  `hypothesis` (a worked-out conclusion).
- `side`: `ours`; `shared` (relatives shared with the other side of an exchange); `partner`
  (their relatives, kept only for the link).
- `kind`: `person`; `family_group` (a family kept as one card); `placeholder` (a person with no
  name yet).
- **`living: true`** hides the name, dates, places, and note in every exported file.
- **`mask`**: on a living person named in others' notes, e.g.
  `{"words": ["Serge"], "as": "S."}` — each word a name stem of four letters or more.

## A relation

Three types. Every relation carries `evidence` and names a source.

| Type | Fields | Meaning |
|---|---|---|
| `parent` | `parent`, `child` | parent and child, one generation apart |
| `couple` | `a`, `b`, `union` | spouses, or parents of a common child |
| `kin` | `a`, `b`, `label`, `hypothesis` | relatives whose exact degree is unknown; must name its hypothesis |

```json
{"type": "parent", "parent": "demo-great-grandmother", "child": "demo-grandmother",
 "evidence": "document", "independence_group": "sokolov-1907-baptism",
 "source": "findings_demo.json#grandmother", "note": "1907 baptism names both parents"}
```

- `evidence`: `document` (the kinship is named in a record), `family` (named by the family, no
  record), `hypothesis` (worked out).
- `independence_group`: the origin of the information (see
  [docs/03](../docs/03-evidence-and-coverage.md)). Two relations in the same group do not confirm
  each other.

## A hypothesis (two versions never become two relations)

Competing versions live inside one hypothesis as `variants`, each with a status. A rejected variant
**stays in the file** with its reason, so nobody proposes it again.

```json
{
  "id": "hyp-grandmother-birth-year",
  "question": "Was the grandmother born in 1915 (papers) or ~1918 (family)?",
  "variants": [
    {"status": "open", "claim": "1915 per the certificate", "for": ["the certificate"], "against": ["family says younger"]},
    {"status": "open", "claim": "~1918 per family", "for": ["three relatives agree"], "against": ["no document"]}
  ],
  "would_settle": "the earliest document predating the certificate that carries an age and a parent's name"
}
```

## DNA matches

```json
{"id": "dna-demo-1", "cm": 45, "largest_segment": 18, "tree": "partial",
 "state": "letter sent", "note": "tree holds surname Sokolov near the right region"}
```

See [docs/04 — DNA](../docs/04-dna.md). A DNA-named link is `family`, not `record`.

## Rules for every session that touches the registry

1. Before writing about a person, find their `id` here. A new person gets a record **first**, then
   the id is used. Never invent an id inside a log line.
2. A new kinship fact is a **relation** with evidence and a source, not a sentence in a note.
3. A version that is not proven is a **hypothesis** with arguments on both sides and a way to check.
4. After a change: raise `meta.version`, add a line to a `CHANGELOG`, run your checker, rebuild the
   views.
5. Name a living person by role in notes, or give them a `mask`. Review exported text yourself.
6. Exports use **neutral numbers**, never internal ids. Keep the only crosswalk private.
