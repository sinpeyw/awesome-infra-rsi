# Contributing

欢迎推荐同时满足 **RSI 直接相关** 和 **Infra 是实际改进对象** 的工作，或修正已有条目。完整定义见[收录标准](docs/taxonomy.md)。

## Propose a resource

Use the resource issue form or edit [data/resources.json](data/resources.json). Provide:

- The original paper, official technical article or authors' repository, with a version and section locator.
- The actual Infra target, the updated state and the feedback → retained-state update → subsequent-use mechanism.
- A primary target category, supported mechanism tags and the resource role (method, optimizer training, or evaluation/analysis).
- Reported reuse scope, implementation availability and material limits.
- For a project without a paper: public code, a technical blog, report or case write-up explaining the mechanism and experiments, and verifiable industry or community visibility.

A dedicated evaluation/integration entry must directly support the infrastructure-improvement loop. General resource lists and ordinary serving techniques do not qualify by possible applicability alone.

## Edit metadata

Keep stable IDs when titles or versions change. Copy a compatible existing entry to preserve the schema.

- `target`, `state`, `update`, `finding` and `limitation` need matching Chinese and English annotations. `state` identifies what is retained or changed. It is distinct from the final Infra target. For evaluation resources it describes the recorded artifacts, not an assumed learning mechanism.
- Use existing `mechanisms` and `reuse` labels. Distinguish within-task, cross-task, session, run and hardware reuse.
- Assign one Infra target `category`: `kernels`, `compilers`, `inference`, `training` or `scheduling`. Classify training kernels under `kernels`. Using a compiler is not compiler optimization.
- Optional `secondary_categories` must identify demonstrated additional Infra targets, with a bilingual `category_note` explaining their scope. The main list uses cross-references and counts unique IDs.
- Keep `role` separate from resource `kind`: `method`, `optimizer-training` or `evaluation`. Training optimizer weights does not by itself belong under training systems. Benchmarks/studies retain an Infra category but use the `evaluation` role.
- Mechanism IDs are `memory`, `search`, `model-guidance`, `harness`, `parameter-learning` and `evaluation`. Use `evaluation` for substantive feedback/acceptance contributions, not every method that runs tests. Optimizer-training entries need `parameter-learning`.
- Papers and projects remain together within each Infra category. Evaluation and analysis resources appear separately, with their targets still recorded.
- `sources` records a primary URL, specific locator and reviewed version.
- Paper metadata includes the reviewed title, all authors, first-submission month, arXiv ID and version. Pin `links.paper` to that version.
- `project_evidence` supplies a `blog` or `writeup` URL, bilingual visibility explanation and evidence URL for projects. Link a `writeup` through `links.docs`. Do not label a README or report as a blog.
- `code_status` is `public`, `not-linked` or `artifacts`. A project page or prototype is not automatically the paper's full implementation.
- Use `date_kind: "blog"` for article dates, `"release"` for an explicitly documented project release, or `date: null` when unconfirmed. Record actual `reviewed_on` and catalog `updated` dates.
- Keep `reproduced: false` unless a real independent local `reproduction_report` is available.

Do not infer performance, venue, code ownership or release dates. Record related resources and aliases without merging their experiments.

## Build and validate

Requires Python 3.10+ and the standard library:

```bash
python scripts/catalog.py build
python scripts/catalog.py check
```

Generated content: the `STATS`, `CONTENTS` and `CATALOG` blocks in both READMEs, both `docs/catalog*.md` files, both `docs/mechanisms*.md` indexes, and `references.bib`. The default README is English. The Chinese mirror uses the same metadata. Keep the handwritten classification guide in `docs/taxonomy.md` aligned with the labels and schema.

CI checks metadata, generated content and local Markdown links/anchors offline. Source support and topical relevance still require human review.

Optional external-link check:

```bash
python scripts/catalog.py links --timeout 10 --workers 4 --report .cache/link-report.json
```

Exit code `0` means all links are reachable. Code `1` indicates HTTP 404/410 responses. Code `2` indicates unresolved network or other responses. Inspect unresolved results rather than labelling them broken.

## Review

Check that primary sources support the claims, both languages agree, implementation and version limits stay explicit, and stronger learning claims have their own evidence. Run generation and validation before submitting.

Original contributions are covered by the [MIT License](LICENSE). Linked material keeps its own license. Write original annotations rather than copying abstracts.
