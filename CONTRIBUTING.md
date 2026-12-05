# Contributing

Open a resource issue or submit a pull request to add a work or correct an entry.

[English](#scope) · [简体中文](#scope-zh)

## Scope

RSI is a feedback loop in which an AI system helps produce and validate persistent changes to itself or its supporting compute, then uses the changed system to pursue further improvements. Its recursive strength concerns whether inherited changes improve the ability or efficiency of further improvement. **RSI for Infra** studies this feedback with AI compute infrastructure as the actual optimization target. This collection covers directly studied mechanisms and dedicated platforms and benchmarks. Inclusion does not imply demonstrated, sustained growth in the ability to improve.

This is an editorial scope for the collection. Definitions in the literature vary. The distinction between self-modification, improved task performance and improved ability to make further improvements is supported by [Gödel Machines](https://arxiv.org/abs/cs/0309048), [The Last AI Built by Humans, §2.2](https://arxiv.org/html/2609.11873v1#S2.SS2) and [Waiting for Gödel, §2–3](https://arxiv.org/html/2612.06167v1#S2).

### Direct relationships

Record the relationship supported by the work's main contribution in `rsi_relation`.

| Relationship | Required connection |
| --- | --- |
| Optimizer Learning | Execution experience changes reusable knowledge, skills, retrieval or a learning curriculum, and the revised state guides later Infra optimization. Ordinary task history alone is insufficient |
| Improvement-Process Evolution | Feedback produces revisions to planning, search, prompts, tools, verification or coordination that are activated in later improvement rounds |
| Compute Feedback | AI-generated Infra changes are used in the training or operation of the AI behind the improvement loop. Deployment elsewhere in the same organization is insufficient |
| Loop Infrastructure | Dedicated support for editing, evaluating, promoting and inheriting changes, demonstrated in Infra campaigns. The platform need not learn itself |
| Loop Evaluation | Measures retained-knowledge reuse, changing improvers, complete tool-using Infra optimization campaigns, or their integration back into execution systems. A static kernel-generation score alone is insufficient |

Compute feedback needs a documented return path. For example, [AlphaEvolve](https://arxiv.org/html/2506.13131v1#S3.SS3) reports accelerating training of its underlying LLM. This supports a compute-feedback application, without establishing repeated, measured gains in the optimizer's own capability.

### Admission evidence

1. **Infra target.** Identify the kernel, compiler, runtime, training execution or scheduling component actually optimized or evaluated. Training an optimizer is a mechanism, not a Training Systems classification. Model-quality gains and generic agent tasks do not establish an Infra application.
2. **Return path.** Locate the execution feedback, retained change and later use. For methods, explain how this changes future optimization decisions or resources. For platforms and benchmarks, identify the supported or evaluated loop and its implementation or experiments.
3. **Primary evidence.** Pin the relevant paper sections or official implementation and technical report. Projects without papers need public code, a mechanism-and-experiment write-up and verifiable use or release records. Results may be negative or limited if the research question directly meets this scope.

RL, MCTS, a frozen base model and human approval are neither admission rules nor automatic exclusions. A fixed outer framework can contain an evolving improver. However, a stronger final checkpoint, a better candidate population, static retrieval or ordinary repair history does not establish this return path. General RSI papers without Infra experiments and generic kernel-generation benchmarks remain outside scope.

### Evidence and descriptions

Keep three claims separate: **task improvement**, **implemented inheritance**, and **improved ability to produce further improvements**. Kernel speedups establish the first. Versioned updates actually used later establish the second. Stronger evidence for the third compares old and updated improvers on common targets under matched resource budgets. Record held-out evaluation, fresh-session reuse and fixed-improver ablations when available. Cross-task transfer, complete autonomy, positive results and unbounded acceleration are not prerequisites for studying a bounded mechanism.

README descriptions state the **Infra target, actual update and reuse, and distinctive experimental finding or scope**. The catalog records what persists, who changes it, how it is accepted and when it is reused. Distinguish human-approved proposals, optional modes and implemented updates. Use terms such as experience reuse, prompt adaptation, process evolution or loop infrastructure when those are what the evidence demonstrates. Reserve claims of improved recursive capability for experiments that isolate it.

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
| `summary` | Concise bilingual descriptions of the Infra target, actual update and reuse, and distinctive finding or experimental scope |
| `target`, `state`, `update`, `finding`, `limitation` | Bilingual annotations covering the Infra target, retained state, feedback loop, evidence and limits |
| `category`, `secondary_categories` | Choose the primary category by the work's core objective and contributions. Explain other demonstrated targets in `category_note` |
| `mechanisms`, `reuse` | Use the existing labels and source-supported reuse scope |
| `role` | `method`, `optimizer-training`, `platform` or `evaluation`. Optimizer training requires `parameter-learning` and must independently satisfy the RSI scope |
| `rsi_relation` | `optimizer-learning`, `process-evolution`, `compute-feedback`, `platform` or `evaluation`. Choose the evidenced relationship from the main contribution and locate its update and reuse in `sources`. This field does not certify recursive capability growth |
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

RSI 指 AI 参与提出、验证并保留对自身或所依赖计算栈的改进，再由更新后的系统继续产生改进的反馈闭环。递归性关注这些继承改动是否进一步增强改进能力或提高改进效率。**RSI for Infra** 以 AI 计算基础设施为实际优化对象，研究这条反馈路径。本仓库收录直接研究相关机制的工作，以及专用平台和评测。收录不代表已经证明改进能力能够持续递归增长。

这是本仓库采用的操作口径。文献对 RSI 的定义并不完全统一。定义依据及“系统修改、任务收益、改进能力”之间的区别见[英文说明](#scope)中的一手文献。

### 直接关联方式

| 关联 | 收录所需的联系 |
| --- | --- |
| 优化器学习 | 执行经验更新可复用知识、技能、检索或学习课程，并用于后续 Infra 优化。只有任务历史记录不足以收录 |
| 改进流程演化 | 反馈推动规划、搜索、提示词、工具、验证或协作方式的修订，并在后续改进轮次中启用 |
| 计算栈反哺 | AI 产生的 Infra 改进用于改进闭环背后 AI 的训练或运行。仅在同一组织内部署还不够 |
| 闭环支撑 | 专门提供修改、评价、晋级与继承机制，并有 Infra 改进活动的实现或实验。平台自身不必学习 |
| 闭环评测 | 评价知识复用、改进器变化、完整工具交互式 Infra 优化活动，或优化结果回到执行系统的集成。只有静态内核生成分数不足以收录 |

计算栈反哺必须有具体返回路径。例如 AlphaEvolve 报告加速其底层 LLM 的训练，支持这一应用定位。它并未据此证明优化器自身的能力经过多代反馈持续提升。

### 收录证据

1. **实际 Infra 对象。** 指明被优化或评价的内核、编译器、运行时、训练执行或调度组件。训练优化代理是机制，不直接归入训练系统。模型质量提升或通用 Agent 任务不能代替 Infra 实验。
2. **可追溯的返回路径。** 定位执行反馈、保留改动及其后续使用。方法需说明它如何改变后续优化决策或资源条件。平台与评测需说明支撑或评价的闭环，以及相应实现或实验。
3. **一手证据。** 定位论文章节、官方实现与技术报告。无论文项目需有公开代码、解释机制和实验的文章，以及可核查的使用或发布记录。直接研究上述问题的负面或有限结果也可收录。

RL、MCTS、固定基座模型和人工验收都不单独决定收录。固定外层框架中也可以存在演化的改进器。但更强的最终模型、更快的候选种群、静态检索或普通修复历史，本身不足以证明返回路径。没有 Infra 实验的通用 RSI 工作，以及通用内核生成基准，不在收录范围内。

### 证据与描述

区分三种结论：**任务结果变好、继承机制已实现、产生后续改进的能力变强**。内核加速支持第一种结论。版本化修改被后续实际使用支持第二种结论。第三种结论需要更强的实验，例如在共同目标和相同资源预算下比较新旧改进器。记录已有的留出评价、全新会话复用和固定改进器消融。跨任务迁移、完全自主、正向结果和无限加速都不是研究有限机制的先决条件。

首页简介围绕**Infra 对象、实际更新与复用、特色发现或实验范围**展开。详注说明保留什么、由谁修改、如何验收及何时复用。人工批准、可选模式与实际启用分别记述。证据只支持经验复用、提示词自适应、流程演化或闭环支撑时，就使用这些具体表述。只有隔离检验改进能力的实验，才能支持更强的递归能力结论。

主类依据工作的整体目标、代表性贡献与主要实验确定，其他已验证应用保留交叉引用。内核优化、编译优化、推理系统、训练系统与资源调度采用同一收录标准。

训练场景与权重更新不直接决定主类。例如 KernelZero 训练的是内核生成代理，归内核优化。GEAK v4 以整模型吞吐为目标，归推理系统。世界模型与成本模型属于模型引导机制。

有限范围的适应、跨任务学习和优化器能力的递归增长分别记述，不能由局部加速推断更强结论。论文、技术文章和代码仓库的结论按各自版本记录。

每条列最核心的 1–2 个作者单位简称，项目使用官方发布团队名称。会议或期刊仅标注已确认录用或发表的结果，采用 `ICML ’26` 等格式。Workshop 需明确标出，投稿或在审状态不作为录用标注。单位与录用信息均须能从一手来源核对。

[机制定义](docs/mechanisms.md) · [数据字段](#metadata) · [生成与校验](#build-and-check)

Contributions are covered by the [MIT License](LICENSE).
