# Contributing

欢迎推荐同时满足 **RSI 直接相关** 和 **Infra 是实际改进对象** 的工作，或修正已有条目。完整定义见[收录标准](docs/taxonomy.md)。

## Propose a resource

Use the resource issue form or edit [data/resources.json](data/resources.json). Provide:

- The original paper, official technical article or authors' repository, with a version and section locator.
- The actual Infra task and the feedback → retained-state update → subsequent-use mechanism.
- Reported reuse scope, implementation availability and material limits.
- For a project without a paper: public code, a technical blog, report or case write-up explaining the mechanism and experiments, and verifiable industry or community visibility.

A dedicated evaluation/integration entry must directly support the infrastructure-improvement loop. General resource lists and ordinary serving techniques do not qualify by possible applicability alone.

## Edit metadata

Keep stable IDs when titles or versions change. Copy a compatible existing entry to preserve the schema.

- `target`, `update`, `finding` and `limitation` need matching Chinese and English annotations.
- Use existing `mechanisms` and `reuse` labels. Distinguish within-task, cross-task, session, run and hardware reuse.
- Assign one topic category and retain the resource `kind`; the README presents papers and projects together within that category.
- `sources` records a primary URL, specific locator and reviewed version.
- Paper metadata includes the reviewed title, all authors, first-submission month, arXiv ID and version. Pin `links.paper` to that version.
- `project_evidence` supplies a `blog` or `writeup` URL, bilingual visibility explanation and evidence URL for projects. Link a `writeup` through `links.docs`; do not label a README or report as a blog.
- `code_status` is `public`, `not-linked` or `artifacts`. A project page or prototype is not automatically the paper's full implementation.
- Use `date_kind: "blog"` for article dates, `"release"` for an explicitly documented project release, or `date: null` when unconfirmed. Record actual `reviewed_on` and catalog `updated` dates.
- Keep `reproduced: false` unless a real independent local `reproduction_report` is available.

Do not infer performance, venue, code ownership or release dates. Record related resources and aliases without merging their experiments.

## Build and validate

Python 3.10+; standard library only:

```bash
python scripts/catalog.py build
python scripts/catalog.py check
```

Generated content: the `STATS` and `CATALOG` blocks in `README.md` and `README.zh-CN.md`, both `docs/catalog*.md` files, and `references.bib`. The default README is English; the Chinese mirror uses the same metadata.

CI checks metadata, generated content and local Markdown links/anchors offline. Source support and topical relevance still require human review.

Optional external-link check:

```bash
python scripts/catalog.py links --timeout 10 --workers 4 --report .cache/link-report.json
```

Exit codes: `0` all reachable; `1` HTTP 404/410 present; `2` unresolved network or other responses. Inspect unresolved results rather than labelling them broken.

## Review

Check that primary sources support the claims, both languages agree, implementation and version limits stay explicit, and stronger learning claims have their own evidence. Run generation and validation before submitting.

Original contributions are covered by the [MIT License](LICENSE). Linked material keeps its own license; write original annotations rather than copying abstracts.
