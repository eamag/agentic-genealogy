# Format — the research log

One shared log of every check anyone ran: finds, leads, empty results, and blocked sources alike.
It exists so that nothing is searched twice and nothing is lost, and so that every conclusion can be
traced to the check that produced it.

File: `research_log/log_<researcher-id>.jsonl` — one JSON object per line, UTF-8. A runnable example
is in [`../example/research_log/log_demo.jsonl`](../example/research_log/log_demo.jsonl).

Save as you go — rewrite the whole file every few checks — so a stopped agent loses nothing. But
**never rewrite the file from a stale in-memory copy** (see
[docs/02, failure 5](../docs/02-how-an-agent-misleads-you.md)).

## One entry

```json
{"date": "2026-12-11",
 "who": "line-1 researcher",
 "line": 1,
 "people": ["demo-grandmother"],
 "source": "a WWII loss database",
 "url": "https://example-archive.org/record/12345",
 "query": "Sokolov, born 1905-1915",
 "outcome": "nothing",
 "coverage": "first page of results, 20 of 134",
 "note": "Only a namesake from another region. Not ours."}
```

| Key | Value |
|---|---|
| `date` | the day of the check, `YYYY-MM-DD` |
| `who` | your researcher label |
| `line` | which family line (1-N); `0` for the whole family or for method |
| `people` | list of registry `id`s the check is about; empty when it is about a line in general |
| `source` | plain name of the source: the site, base, or book |
| `url` | the exact address read or searched; empty string when there is none |
| `query` | the words searched or the section read |
| `outcome` | exactly one of `found`, `lead`, `asked`, `nothing`, `blocked` — **no other word** |
| `coverage` | what you actually looked at (see [docs/03](../docs/03-evidence-and-coverage.md)) |
| `note` | one or two short sentences, plain words |
| `supersedes` | optional — when this check changes an earlier conclusion (see below) |

## The five outcome words, and only these five

`found`, `lead`, `asked`, `nothing`, `blocked`. A reply you received is `lead` or `found`; a letter
you sent is `asked`. Any sixth word breaks tools that read the log — keep to the five.

- `found` — a document about your person.
- `lead` — plausible, not proven.
- `asked` — a request or letter went out; no answer yet.
- `nothing` — the source was read to the stated coverage and your person is not there. Only valid
  when the source *could* have held them (see coverage-before-nothing in docs/03).
- `blocked` — the source needs something an agent may not do (sign-in, payment, CAPTCHA, a browser).
  Say exactly what it needs.

## `supersedes`

When a later check overturns an earlier conclusion, do not delete the old line. Add the new line with:

```json
"supersedes": {"date": "2026-12-14", "who": "line-1 researcher",
               "why": "the first negative only checked page 1; pages turn with a different parameter"}
```

## Coverage is required

Every entry says what was really read. "Found 4 matches" is not coverage. "First page of seven, 20 of
134" is. For scanned cases, name the frames you read and the frame to resume from — the seen-mark
belongs to the frame, not the case.
