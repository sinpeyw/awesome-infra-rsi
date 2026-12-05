# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry.

[English](#scope) · [简体中文](#scope-zh)

## Scope

Include works with a demonstrated AI infrastructure target and a direct connection to self-improvement. Methods must identify what changes in the optimizer and show how the revised state guides later optimization. Relevant evidence includes reusable experience or skill updates, evolving prompts or tools, feedback-calibrated guidance, and co-evolving optimizers and curricula.

Dedicated infrastructure for running these campaigns, benchmarks that evaluate them or retained-knowledge reuse, and documented deployment into AI's own compute stack are also in scope. Describe their role without claiming that the platform or benchmark learns by itself.

Fixed-recipe RL training, candidate-population search, static knowledge retrieval and ordinary code refinement do not qualify on their own. Raw attempt logs are not evidence of evolving optimizer knowledge. General RSI works without demonstrated Infra applications and generic kernel-generation benchmarks are outside scope.

Papers need primary sources. Projects without papers need public code, a technical article explaining the mechanism and experiments, and verifiable industry or community use or release records. Pin the evidence for the actual update and reuse, rather than relying on an RSI label. Distinguish bounded adaptation from cross-task learning or recursively growing optimizer capability.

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
| `role` | `method`, `optimizer-training` or `evaluation`. Optimizer training requires `parameter-learning` and must independently satisfy the RSI scope |
| `sources` | Primary URLs with specific section locators and reviewed versions |
| Paper metadata | Exact title, authors, first-submission month, arXiv ID and reviewed version. Pin `links.paper` to that version |
| `institutions` | One or two core affiliations in common short form, verified from the author block. For projects, use the official publishing team. Do not infer an institution from a repository owner's personal name |
| `venue` | Optional `{name, year, url}` for confirmed acceptance or publication. Use a short venue name and its edition year, rendered as `ICML ’26`. Identify workshops explicitly and locate the confirmation in `sources`. Submissions and review status do not qualify |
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

收录须有实际 AI 基础设施对象，并与自改进直接相关。方法类条目需说明优化器的什么状态发生了改变，以及改变后的状态如何指导后续优化。证据可以是可复用经验或技能的更新、提示词或工具的演化、引导模型的反馈校准，以及优化器与课程的共同演化。

专门支撑这类改进活动的基础设施、评价改进过程或保留知识复用的基准，以及已部署到 AI 自身计算栈中的算力反哺工作也可收录。需准确说明它们的角色，不能据此声称平台或基准自身具备学习能力。

固定配方的强化学习训练、候选种群搜索、静态知识检索和普通代码反复修正，本身都不足以收录。原始尝试记录不等于优化知识的演化。没有已验证 Infra 应用的通用 RSI 工作，以及通用内核生成基准，不在收录范围内。

论文需有一手来源。无论文项目需提供公开代码、解释机制与实验的技术文章，以及可核查的使用或发布记录。定位实际更新与复用的证据，不能只依据 RSI 名称判断。

主类依据工作的整体目标、代表性贡献与主要实验确定，其他已验证应用保留交叉引用。内核优化、编译优化、推理系统、训练系统与资源调度采用同一收录标准。

训练场景与权重更新不直接决定主类。例如 KernelZero 训练的是内核生成代理，归内核优化。GEAK v4 以整模型吞吐为目标，归推理系统。世界模型与成本模型属于模型引导机制。

有限范围的适应、跨任务学习和优化器能力的递归增长分别记述，不能由局部加速推断更强结论。论文、技术文章和代码仓库的结论按各自版本记录。

每条列最核心的 1–2 个作者单位简称，项目使用官方发布团队名称。会议或期刊仅标注已确认录用或发表的结果，采用 `ICML ’26` 等格式。Workshop 需明确标出，投稿或在审状态不作为录用标注。单位与录用信息均须能从一手来源核对。

[机制定义](docs/mechanisms.md) · [数据字段](#metadata) · [生成与校验](#build-and-check)

Contributions are covered by the [MIT License](LICENSE).
