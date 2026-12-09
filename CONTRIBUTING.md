# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry.

[English](#scope) · [简体中文](#scope-zh)

## Scope

Our focus is **RSI for Infra**: AI improves its supporting infrastructure, then uses accumulated experience, revised optimization procedures or compute gains to pursue further improvements. We collect complete systems and work that directly develops or evaluates an important part of this process.

A work need not implement the whole loop or demonstrate growing recursive capability. It must meet three conditions:

1. **Actual Infra target.** It optimizes kernels, compilers, inference or training execution, or resource scheduling. General methods need a concrete Infra application or experiment.
2. **Direct loop contribution.** It develops or evaluates a specific part of iterative improvement, such as experience reuse, search control, training a multi-turn improver, verification, feedback, or activating accepted changes. This connection must be a main contribution or evaluated design, not merely a possible future use.
3. **Primary evidence.** Locate the relevant design, implementation or experiment in a paper, official technical article or author repository. Projects without papers need public code, a technical write-up and verifiable use or release records.

For example, multi-turn optimizer training can qualify as a component, and feedback attribution can qualify as evaluation. Training a one-shot generator or reporting static generation scores alone does not establish either connection. Ordinary AI-for-Infra methods and general RSI work without an actual Infra application remain outside scope.

RL, MCTS, a frozen base model, human review and negative results do not decide eligibility on their own. Describe what the work actually contributes. A faster kernel does not by itself show that the optimizer has learned to improve better.

### Descriptions

State the **Infra target, concrete mechanism and distinctive finding or experimental scope**. The catalog records retained state, feedback, later use and limitations. Identify fixed components, human approval and optional modes where relevant. Distinguish implemented mechanisms from proposed ones, and task speedups from improvements in the ability to produce further improvements.

## Classification

Choose the primary category from the work's overall objective, distinctive contribution and main experiments. Cross-reference other demonstrated applications.

| Category | Target |
| --- | --- |
| Inference Systems | Serving engines, runtimes, cache management and request scheduling |
| Kernel Optimization | Individual kernels, fused kernels and kernel libraries |
| Compiler Optimization | Compilers, IRs, optimization passes and graph transformations |
| Training Systems | Training execution, parallel communication, memory management and joint configuration/code optimization |
| Resource Scheduling | Cluster job placement, scheduling and compute allocation |

Benchmarks and analysis are grouped under **Benchmarks**, with their Infra target retained in the catalog. Training a kernel optimizer belongs to Kernel Optimization. Weight updates and world models describe mechanisms, not Infra categories. See the [mechanism index](docs/mechanisms.en.md).

The submission form asks for a **relevance explanation** covering the Infra target, the improvement step studied and its evidence. Choose one **main contribution**:

| Main contribution | Value | Main purpose |
| --- | --- | --- |
| Methods & Systems | `method` | Develop an optimization method or system design, including optimizer training |
| Platforms & Tools | `platform` | Provide reusable infrastructure for running, verifying or deploying iterative improvements |
| Evaluation / Analysis | `evaluation` | Benchmark or analyze improvement processes, feedback or verification |

Choose by the central contribution. Mechanism tags describe how the work operates. Optimizer training uses the **Parameter Learning** tag. Explain the specific role of a partial contribution in its mechanism and evidence notes.

### Agent Labels

Optionally label the work's own source-verified optimization workflow. Baseline agents alone do not establish its driver.

| Label | Driver |
| --- | --- |
| `External Agent` | An external coding-agent runtime such as Codex or Claude Code provides the agent loop. The work supplies tools, knowledge, constraints or orchestration |
| `Built-in Agent` | The work implements the agent loop and calls model APIs directly |

Use one label or omit it. Leave standalone components, training-only methods and workflows without a clear primary driver unlabelled. Labels do not imply a complete code release. An API key alone does not determine the label. Built-in agents still require a model backend and an execution environment.

## Metadata

Edit [data/resources.json](data/resources.json), using an existing entry as a template. Keep IDs stable when names or versions change.

| Fields | Requirements |
| --- | --- |
| `summary` | Concise bilingual descriptions of the target, mechanism and distinctive finding or scope |
| `target`, `state`, `update`, `finding`, `limitation` | Bilingual notes on the actual target, retained state, mechanism, evidence and limits |
| `category`, `secondary_categories` | Primary Infra target and other demonstrated applications, explained in `category_note` |
| `mechanisms`, `reuse` | Existing labels with source-supported reuse scope |
| `contribution` | One main contribution from the table above |
| `agent_driver` | Optional `external` or `builtin`, supported by a specific implementation or workflow locator in `sources` |
| `sources` | Primary URLs with specific section locators and reviewed versions |
| Paper metadata | Exact title, authors, first-submission month, arXiv ID and reviewed version. Pin `links.paper` to that version |
| `institutions` | One or two core affiliations in common short form, verified from the author block or an official author record. For projects, use the verified publishing team |
| `venue` | Optional `{name, year, url}` for confirmed acceptance or publication, rendered as a blue badge with bold `ICML ’26` text linking to the official source. Identify workshops explicitly and locate confirmation in `sources`. Review status does not qualify |
| `project_evidence` | Public code, a technical article or report, and verifiable use or release evidence |
| `code_status` | `public`, `not-linked` or `artifacts`. Note partial releases and missing agent implementations in `limitation` |
| Dates | `date_kind` identifies paper, blog or release dates. Use `date: null` when unconfirmed and explain exceptions in `date_note` |
| `reviewed_on`, `updated` | Actual source-review and catalog-update dates |
| `reproduced` | `true` only with an independent local `reproduction_report` |

Keep paper, blog and repository experiments distinct. Preserve aliases and related-work links when names change.

## Build and Check

Python 3.10+, standard library only:

```bash
python scripts/catalog.py build
python scripts/catalog.py check
```

The generator updates both READMEs, catalogs, mechanism indexes, BibTeX and venue badges. CI checks metadata, generated files and local links. Review source support and agreement between languages before submitting.

Optional external-link check:

```bash
python scripts/catalog.py links --timeout 10 --workers 4 --report .cache/link-report.json
```

Exit codes: `0` reachable, `1` HTTP 404/410 found, `2` unresolved responses. Inspect unresolved responses before changing links.

<a id="scope-zh"></a>

## 中文收录与分类规则

本仓库关注 **AI 基础设施递归自改进（RSI for Infra）**：用 AI 改进其所依赖的计算基础设施，再利用积累的经验、改进后的优化流程或计算收益继续推进后续改进。既收录完整系统，也收录直接研究其中重要环节的工作。

每项工作不必独立闭合整条链路，也不必已经证明递归能力增长，但须满足三个条件：

1. **有实际 Infra 对象。** 优化内核、编译器、推理与训练执行或资源调度。通用方法须有具体的 Infra 应用或实验。
2. **直接研究改进环节。** 例如经验复用、搜索控制、多轮优化代理训练、验证、反馈或改动启用。这一联系须是主要贡献或被检验的设计，仅有潜在用途不足以收录。
3. **有一手证据。** 能从论文、官方技术文章或作者仓库定位相关设计、实现或实验。无论文项目需有公开代码、技术说明及可核查的使用或发布记录。

例如，训练多轮改进策略可以作为关键环节，分析反馈如何影响下一步规划可以作为评测。仅训练一次性代码生成器，或只报告静态生成分数，还不足以说明直接关联。普通 AI for Infra 方法、没有实际 Infra 应用的通用 RSI 工作不收录。

RL、MCTS、固定基座模型、人工审核和负面结果都不单独决定收录。简介写清 **Infra 对象、具体机制和有价值的发现或实验范围**。详注说明保留状态、反馈、后续使用及限制。区分任务提速、机制已实现与改进能力增强，不由局部加速推断更强结论。

主类依据整体目标、特色贡献和主要实验确定。其他已验证应用保留交叉引用。评测与分析集中放在 **Benchmarks**，详注保留其 Infra 对象。训练内核优化代理归内核优化，权重更新和世界模型属于机制，不直接决定主类。

提交时填写一段 **主题关联说明**，写清 Infra 对象、所研究的改进环节和对应证据。再按工作的核心贡献选择：

| 主要贡献 | 主要目的 |
| --- | --- |
| 方法与系统 | 提出优化方法或系统设计，包括优化代理训练 |
| 平台与工具 | 提供可复用的迭代运行、验证或部署能力 |
| 评测与分析 | 评价或分析改进过程、反馈和验证机制 |

机制沿用已有标签。优化代理训练使用 **参数学习** 标签，局部工作在机制和证据中说明其具体作用。

可按工作自身有来源依据的优化流程添加一个 Agent 标签，对照组使用的 Agent 不作为标注依据：

| 标签 | 驱动方式 |
| --- | --- |
| `外部 Agent` | 由 Codex、Claude Code 等外部编码 Agent 运行时提供执行循环，工作提供工具、知识、约束或调度 |
| `内置 Agent` | 工作自行实现 Agent 执行循环，直接调用模型接口 |

选一个或留空。独立组件、仅研究训练的方法，以及归属不清或无法确定主次的混合流程不标注。标签不代表代码已完整公开。是否需要 API Key 不决定标签，内置 Agent 仍需模型后端和执行环境。字段使用 `agent_driver: external` 或 `agent_driver: builtin`，在 `sources` 中定位对应实现或流程。

每条列最核心的 1–2 个单位简称，项目使用经核实的发布团队名称。会议或期刊仅标注已确认录用或发表的结果，以蓝色徽章展示加粗的 `ICML ’26` 等文字，并链接到官方来源。Workshop 明确标出，投稿或在审状态不作为录用标注。

[机制定义](docs/mechanisms.md) · [数据字段](#metadata) · [生成与校验](#build-and-check)

Contributions are covered by the [MIT License](LICENSE).
