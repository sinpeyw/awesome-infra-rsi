# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry.

[English](#scope) · [简体中文](#scope-zh)

## Scope

Core Infra methods must optimize actual AI compute infrastructure and provide evidence of execution feedback, retained-state updates and subsequent reuse. Infra application claims for general methods are limited to their demonstrated applications.

General RSI papers may also be listed as explicitly labeled `related-method` references within an existing category. Their category is a mechanism-reading placement, not a claim of demonstrated Infra optimization. These entries require bilingual `category_note` and limitations identifying the actual experiments and missing Infra evidence; they must not be presented as Infra optimization methods or optimizer-training results.

Papers need primary sources. Projects without papers need public code, a technical article explaining the mechanism and experiments, and verifiable industry or community use or release records. Evaluation and analysis resources must directly study or support an Infra improvement loop.

Distinguish task-local program evolution, experience accumulation and improvements to optimizer capability. Feedback in ordinary search does not by itself establish recursive self-improvement. Local speedups do not establish cross-task learning, and evaluation resources need not learn themselves.

## Classification

Choose the primary category from the work's overall objective, distinctive contributions and main experiments. Cross-reference other demonstrated applications.

| Category | Target |
| --- | --- |
| Kernel Optimization | Individual kernels, fused kernels and kernel libraries |
| Compiler Optimization | Compilers, IRs, optimization passes and graph transformations |
| Inference Systems | Serving engines, runtimes, cache management and request scheduling |
| Training Systems | Training execution, parallel communication, memory management and joint configuration/code optimization |
| Resource Scheduling | Cluster job placement, scheduling and compute allocation |

Training workloads and weight updates do not determine the primary category. World models and cost models are guidance mechanisms, and parameter learning refers to training the Infra optimizer. See the [mechanism index](docs/mechanisms.en.md) for definitions.

| Work | Classification rationale |
| --- | --- |
| [ModelBlaster](docs/catalog.en.md#modelblaster) | **Kernel Optimization**: Cross-backend kernel optimization and experience transfer, extended to whole-model execution |
| [GEAK v4](docs/catalog.en.md#geak) | **Inference Systems**: Model-serving throughput is the objective, with a nested kernel optimizer |
| [CAKE](docs/catalog.en.md#cake-compiler) | **Compiler Optimization**: IR, compiler support and verification rules evolve with kernel requirements |
| [AReaL-TIK](docs/catalog.en.md#areal-tik) | **Kernel Optimization**: Optimizes rollout/update kernels, using its optimization IR to retain search evidence |
| [KernelZero](docs/catalog.en.md#kernelzero) | **Kernel Optimization**: Trains a kernel generator, with weight and curriculum updates as mechanisms |
| [AlphaEvolve](docs/catalog.en.md#alphaevolve) | **Kernel Optimization**: GEMM tiling and attention-code optimization are representative Infra applications, with scheduling cross-referenced |

## Metadata

Edit [data/resources.json](data/resources.json), using an existing entry as a template. Keep IDs stable when names or versions change.

| Fields | Requirements |
| --- | --- |
| `summary` | Concise Chinese and English README descriptions of the target, core mechanism and distinctive findings |
| `target`, `state`, `update`, `finding`, `limitation` | Bilingual annotations covering the Infra target, retained state, feedback loop, evidence and limits |
| `category`, `secondary_categories` | Choose the primary category by the work's core objective and contributions. Explain other demonstrated targets in `category_note` |
| `mechanisms`, `reuse` | Use the existing labels and source-supported reuse scope |
| `role` | `method`, `optimizer-training`, `evaluation` or `related-method`. Optimizer training requires `parameter-learning`; a related method requires a bilingual `category_note` and an explicit general-reference label |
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

<a id="scope-zh"></a>

## 中文收录与分类规则

核心 Infra 条目以 AI 计算基础设施为实际优化或评价对象，并有执行反馈、状态更新与后续复用证据。通用方法的 Infra 应用主张限于已经展示的应用，评测资源自身不必学习。

通用 RSI 论文也可在现有类别中以 `related-method` 明确标为“通用机制参考”。此时分类表示机制阅读方向，不表示已经验证对应的 Infra 优化。条目必须用双语 `category_note` 与限制说明实际实验及缺少的 Infra 证据，不能将其呈现为已验证的 Infra 优化方法或优化代理训练成果。

论文需有一手来源。无论文项目需提供公开代码、解释机制与实验的技术文章，以及可核查的行业或社区使用、发布记录。

主类依据工作的整体目标、代表性贡献与主要实验确定，其他已验证应用保留交叉引用。内核优化、编译优化、推理系统、训练系统与资源调度采用同一收录标准。

训练场景与权重更新不直接决定主类。例如 KernelZero 训练的是内核生成代理，归内核优化。GEAK v4 以整模型吞吐为目标，归推理系统。世界模型与成本模型属于模型引导机制。

任务内程序进化、经验积累和优化器能力提升分别记述，不能由局部加速推断跨任务学习或严格的递归自改进。论文、技术文章和代码仓库的结论按各自版本记录。

[机制定义](docs/mechanisms.md) · [数据字段](#metadata) · [生成与校验](#build-and-check)

Contributions are covered by the [MIT License](LICENSE).
