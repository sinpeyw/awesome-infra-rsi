# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry.

[English](#scope) · [简体中文](#scope-zh)

## Scope

Our focus is **RSI for Infra**: AI improves its supporting infrastructure, then uses accumulated experience, revised optimization procedures or compute gains to pursue further improvements. We collect complete systems and work that directly develops or evaluates an important part of this process.

A work need not implement the whole loop or demonstrate growing recursive capability. It must meet three conditions:

1. **Actual Infra target.** It optimizes kernels, compilers, inference or training execution, or resource scheduling. General methods need a concrete Infra application or experiment.
2. **Direct loop contribution.** It develops or evaluates a specific part of iterative improvement, such as experience reuse, search control, training a multi-turn improver, verification, feedback, or activating accepted changes. This connection must be a main contribution or evaluated design, not merely a possible future use.
3. **Primary evidence.** Locate the relevant design, implementation or experiment in a paper, official technical article or author repository. Projects without papers need public code, a technical write-up and verifiable use or release records.

### What belongs

Record the work's main connection in `rsi_relation`:

| Connection | What the evidence shows |
| --- | --- |
| Optimizer Learning | Experience updates knowledge, skills, predictions, parameters or a curriculum used in later optimization |
| Improvement-Process Evolution | Feedback revises prompts, search procedures, tools, verification or coordination used in later rounds |
| Compute Feedback | AI-generated Infra improvements feed back into the training or operation of the AI behind the loop |
| Loop Component | A concrete contribution to search, memory, feedback or training an iterative improver, without independently demonstrating a complete RSI system |
| Loop Infrastructure | A platform for repeated Infra edits, evaluation, acceptance, deployment or inheritance |
| Loop Evaluation | Measures iterative improvement, feedback quality, verification reliability, experience reuse or the integration of generated changes |

For example, multi-turn optimizer training can qualify as a component, and feedback attribution can qualify as evaluation. Training a one-shot generator or reporting static generation scores alone does not establish either connection. Ordinary AI-for-Infra methods and general RSI work without an actual Infra application remain outside scope.

RL, MCTS, a frozen base model, human review and negative results do not decide eligibility on their own. Describe what the work actually contributes. A faster kernel does not by itself show that the optimizer has learned to improve better.

### Descriptions

State the **Infra target, concrete mechanism and distinctive finding or experimental scope**. The catalog records retained state, feedback, later use and limitations. Identify fixed components, human approval and optional modes where relevant. Distinguish implemented mechanisms from proposed ones, and task speedups from improvements in the ability to produce further improvements.

## Classification

Choose the primary category from the work's overall objective, distinctive contribution and main experiments. Cross-reference other demonstrated applications.

| Category | Target |
| --- | --- |
| Kernel Optimization | Individual kernels, fused kernels and kernel libraries |
| Compiler Optimization | Compilers, IRs, optimization passes and graph transformations |
| Inference Systems | Serving engines, runtimes, cache management and request scheduling |
| Training Systems | Training execution, parallel communication, memory management and joint configuration/code optimization |
| Resource Scheduling | Cluster job placement, scheduling and compute allocation |

Benchmarks and analysis are grouped under **Benchmarks**, with their Infra target retained in the catalog. Training a kernel optimizer belongs to Kernel Optimization. Weight updates and world models describe mechanisms, not Infra categories. See the [mechanism index](docs/mechanisms.en.md).

## Metadata

Edit [data/resources.json](data/resources.json), using an existing entry as a template. Keep IDs stable when names or versions change.

| Fields | Requirements |
| --- | --- |
| `summary` | Concise bilingual descriptions of the target, mechanism and distinctive finding or scope |
| `target`, `state`, `update`, `finding`, `limitation` | Bilingual notes on the actual target, retained state, mechanism, evidence and limits |
| `category`, `secondary_categories` | Primary Infra target and other demonstrated applications, explained in `category_note` |
| `mechanisms`, `reuse` | Existing labels with source-supported reuse scope |
| `role` | `method`, `optimizer-training`, `platform` or `evaluation`. Optimizer training requires `parameter-learning` |
| `rsi_relation` | `optimizer-learning`, `process-evolution`, `compute-feedback`, `loop-component`, `platform` or `evaluation`, supported by `sources` |
| `sources` | Primary URLs with specific section locators and reviewed versions |
| Paper metadata | Exact title, authors, first-submission month, arXiv ID and reviewed version. Pin `links.paper` to that version |
| `institutions` | One or two core affiliations in common short form, verified from the author block or an official author record. For projects, use the verified publishing team |
| `venue` | Optional `{name, year, url}` for confirmed acceptance or publication, rendered as `ICML ’26`. Identify workshops explicitly and locate confirmation in `sources`. Review status does not qualify |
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

The generator updates both READMEs, catalogs, mechanism indexes and BibTeX. CI checks metadata, generated files and local links. Review source support and agreement between languages before submitting.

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

按主要贡献标明关联：**优化器学习、改进流程演化、计算栈反哺、关键环节、闭环支撑、闭环评测**。完整系统与局部机制分别描述，不能把关键环节包装成已经实现完整 RSI。

例如，训练多轮改进策略可以作为关键环节，分析反馈如何影响下一步规划可以作为评测。仅训练一次性代码生成器，或只报告静态生成分数，还不足以说明直接关联。普通 AI for Infra 方法、没有实际 Infra 应用的通用 RSI 工作不收录。

RL、MCTS、固定基座模型、人工审核和负面结果都不单独决定收录。简介写清 **Infra 对象、具体机制和有价值的发现或实验范围**。详注说明保留状态、反馈、后续使用及限制。区分任务提速、机制已实现与改进能力增强，不由局部加速推断更强结论。

主类依据整体目标、特色贡献和主要实验确定。其他已验证应用保留交叉引用。评测与分析集中放在 **Benchmarks**，详注保留其 Infra 对象。训练内核优化代理归内核优化，权重更新和世界模型属于机制，不直接决定主类。

每条列最核心的 1–2 个单位简称，项目使用经核实的发布团队名称。会议或期刊仅标注已确认录用或发表的结果，采用 `ICML ’26` 等格式。Workshop 明确标出，投稿或在审状态不作为录用标注。

[机制定义](docs/mechanisms.md) · [数据字段](#metadata) · [生成与校验](#build-and-check)

Contributions are covered by the [MIT License](LICENSE).
