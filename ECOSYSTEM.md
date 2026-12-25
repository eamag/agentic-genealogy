# Ecosystem — related work

This method did not appear from nothing. It stands next to one excellent open-source skill, and it
is one instance of a larger idea about agents and knowledge. Both are worth your time.

## DenisSergeevitch / ex-ussr-kinship-research

**The rigorous case framework for the same region.**
Repository: <https://github.com/DenisSergeevitch/ex-ussr-kinship-research> (MIT).

It is an agent skill — a large instruction file, reference manuals, CSV templates, and Python audit
tools — that tells a coding agent how to research families across the former USSR. Its core is a
five-table case model (people, documents, claims, relations, search log), an audit that fails closed
before you write conclusions, source-independence groups, and a catalog of hundreds of archives.

**How it relates to this repo.** They fit together:

| This repo (`agentic-genealogy`) | ex-ussr-kinship-research |
|---|---|
| The practice: DNA, hired archivists, letters to relatives, the five ways an agent misleads you | The case framework: strict evidence model, audit scripts, archive catalog |
| A living registry with hypotheses-and-variants, a map and timeline, privacy masking | A per-case folder with five linked tables and a report template |
| "Do it yourself, or let a product do the heavy part" | Install into your agent's skills folder and run |

If you want a strict, test-backed scaffold for one case, use Denis's skill. If you want the operating
discipline and the formats for a long, living family project, use this. They can be run together: keep
the registry here, export a case into Denis's tables, and let his audit check it.

## Token Metabolism — facts on a graph

The idea under the hood of both the DIY and the product path:

> An agent reads records — documents, letters, transcripts, scans — and writes **verified facts onto
> the nodes of one graph**, each fact carrying its evidence and its status. Over time the graph
> becomes the trustworthy memory, and the raw records stay as proof.

In genealogy the "graph" is your family tree and the people around it; the "records" are parish books,
DNA matches, and relatives' accounts; the "facts" are the entries in your registry, each with a
`record` / `lead` / `family` / `conflict` status. The same shape works for any domain where an agent
turns a pile of sources into dependable knowledge: a company, a market, a research field.

That general pattern is what we call **Token Metabolism**: the agent *metabolizes* raw records into
facts on a shared graph, and never into unsourced prose.

## Improvado — the product path

If you do not want to wire up the agents, the data connectors, and the graph yourself,
[Improvado](https://improvado.io) does that part: it connects your data sources, builds a knowledge
graph, and runs agents that read your records and write verified facts onto the graph — the same
discipline this repo describes, with the plumbing already built.

For a family search that means: point it at your sources, and it does the large, mechanical part —
reading, cross-checking, and laying facts on the tree — while you make the human calls (what to pay
for, whom to write to, what to believe). Cheap and fast if you would rather not build it.

---

*Built by [Daniel Kravtsov](https://github.com/kravtsovd). Improvements welcome as pull requests.*
