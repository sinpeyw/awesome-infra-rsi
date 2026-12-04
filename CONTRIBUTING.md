# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry. Eligibility and classification examples are in [Scope and Taxonomy](docs/taxonomy.en.md).

## Metadata

Edit [data/resources.json](data/resources.json), using an existing entry as a template. Keep IDs stable when names or versions change.

| Fields | Requirements |
| --- | --- |
| `summary` | One sentence for the README in Chinese and English |
| `target`, `state`, `update`, `finding`, `limitation` | Bilingual annotations covering the Infra target, retained state, feedback loop, evidence and limits |
| `category`, `secondary_categories` | Choose the primary category by the work's core objective and contributions. Explain other demonstrated targets in `category_note` |
| `mechanisms`, `reuse` | Use the existing labels and source-supported reuse scope |
| `role` | `method`, `optimizer-training` or `evaluation`. Optimizer training requires `parameter-learning` |
| `sources` | Primary URLs with specific section locators and reviewed versions |
| Paper metadata | Exact title, authors, first-submission month, arXiv ID and reviewed version. Pin `links.paper` to that version |
| `project_evidence` | Public code, a technical blog/report/case write-up, and verifiable use or release evidence. Link reports through `links.docs` |
| `code_status` | `public`, `not-linked` or `artifacts`. Record partial releases and missing agent implementations in `limitation` |
| Dates | `date_kind` identifies a paper, blog or release date. Use `date: null` when unconfirmed and explain exceptions in bilingual `date_note` |
| `reviewed_on`, `updated` | Actual source-review and catalog-update dates |
| `reproduced` | Set to `true` only with an independent local `reproduction_report` |

Keep paper, blog and repository experiments distinct. Preserve aliases and related-work links when names change.

## Build and Check

Python 3.10+, standard library only:

```bash
python scripts/catalog.py build
python scripts/catalog.py check
```

The generator updates both READMEs, catalogs, mechanism indexes and BibTeX. CI checks metadata, generated files and local links. Review source support and agreement between languages before submitting.

Optional external-link check:

```bash
python scripts/catalog.py links --timeout 10 --workers 4 --report .cache/link-report.json
```

Exit codes: `0` reachable, `1` HTTP 404/410 found, `2` unresolved responses. Inspect unresolved responses before changing links.

Contributions are covered by the [MIT License](LICENSE).
