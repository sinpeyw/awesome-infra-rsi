# Taxonomy and Scope / 分类与收录标准

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Annotated catalog](catalog.en.md) · [资源详录](catalog.md) · [Mechanisms](mechanisms.en.md) · [机制索引](mechanisms.md)

## Two axes / 两个分类维度

**Group by the Infra optimization target; tag by the improvement mechanism.** The target is the infrastructure artifact actually improved and evaluated. The mechanism explains how feedback changes subsequent optimization. Paper, project and benchmark are resource formats, not optimization targets.

**主目录按 Infra 优化对象分类，机制用多标签表达。** 对象回答“改善哪一层基础设施”，机制回答“反馈怎样改变后续优化”。论文与项目在同一对象分类下展示；评测与分析资源单列，并记录其适用对象。

The actual updated state is a separate field: kernel code, a candidate archive, memory, prompts/harness, compiler rules or optimizer weights. It can differ from the final target. Training a kernel optimizer does not make its target a training system.

“优化对象”与“更新状态”分开记录。更新提示词、记忆或权重，都可能服务于内核优化；是否属于 Infra，取决于实际优化任务，不能仅凭被更新状态的名称判断。

## Infra targets / Infra 优化对象

| ID | 分类 / Category | 范围与边界 / Scope |
| --- | --- | --- |
| `kernels` | 内核优化 / Kernel Optimization | 单算子、融合算子与内核库，包括训练使用的算子。Individual/fused kernels and kernel libraries, including kernels used in training. |
| `compilers` | 编译优化 / Compiler Optimization | 编译器、IR、Pass、图变换和代码生成机制本身被改进；仅使用编译器不算。Changes to compilers, IRs, passes, graph transformations or code-generation mechanisms; compiler use alone does not qualify. |
| `inference` | 推理系统 / Inference Systems | 引擎、运行时、请求调度、缓存管理、执行路径与部署更新。Engines, runtimes, request scheduling, cache management, execution paths and deployment updates. |
| `training` | 训练系统 / Training Systems | 训练执行、并行通信、显存管理、配置与代码联合优化。Training execution, parallel communication, memory management and joint configuration/code optimization. |
| `scheduling` | 资源调度 / Resource Scheduling | 数据中心作业放置、调度与计算资源分配。Datacenter job placement, scheduling and compute allocation. |

Assign one primary category by the principal artifact changed and evaluated. Add `secondary_categories` for other demonstrated applications and explain them in `category_note`. The README uses cross-references, not duplicate full entries. Totals count unique resource IDs. Workload, accelerator and reuse scope remain attributes.

按主要被修改并验证的产物选择一个主类。跨对象工作可添加其他对象标签，并说明各应用范围；主目录只保留一份完整条目。硬件平台、训练／推理场景与复用范围不另作为主分类。

Examples / 边界示例：

- **[AReaL-TIK](https://arxiv.org/abs/2609.35140v1):** kernel optimization in an RL-training workload. Its optimization IR retains search lineage and evidence; the name alone does not establish compiler optimization. 训练场景中的耦合算子仍归内核；搜索与证据表示不自动等于编译器 IR。
- **[CAKE](https://arxiv.org/abs/2608.12629v1):** compiler optimization, with kernels as a co-optimized target. Failure feedback changes IR, compiler support and verification rules. 这里指 Compiler–Agent 工作，与 CANNBot-CAKE 分开。
- **[KernelZero](https://arxiv.org/abs/2609.33074v2):** kernel optimization, with an optimizer-training role and parameter-learning mechanism. Proposer/Coder weights are optimizer state, not the deployed model being served. 更新的是内核优化代理，而不是因为训练权重就归训练系统。
- **[AlphaEvolve](https://arxiv.org/abs/2506.13131v1):** indexed under resource scheduling, with kernel and training cross-references; only its infrastructure applications are included. 数学发现不纳入本条范围；不同应用的结果不混用。

## Mechanisms / 改进机制

Mechanisms are multi-label. Use a tag when primary evidence supports the mechanism as a substantive part of the work. Do not assign every method an evaluation tag simply because it runs tests. The generated [English](mechanisms.en.md) and [Chinese](mechanisms.md) indexes link tags back to their infrastructure targets and resource roles.

机制标签可多选，但需有来源依据。评测标签用于有实质评测贡献的方法及专门评测资源，不因方法做过测试就一律添加。

| ID | 标签 / Tag | 含义 / Meaning |
| --- | --- | --- |
| `memory` | 经验记忆 / Memory | 从执行反馈积累、筛选与复用经验、技能或检索策略。Execution-derived experience, skills and retrieval-policy updates used later. |
| `search` | 搜索进化 / Search & Evolution | 候选实现、谱系或搜索树保留下来，评价结果指导后续选择、变异、组合与分支扩展。Retained candidates, lineage or search trees guide later selection, mutation, combination and branching. |
| `model-guidance` | 模型引导 / Model Guidance | 根据实测修正性能／内存预测、行动后果预测或搜索优先级，再指导后续决策。Measured feedback revises predictions or search priorities used in subsequent decisions. |
| `harness` | Harness 进化 / Harness Evolution | 反馈改变提示词、角色协作、工具或验证规则。Feedback changes prompts, team coordination, tools or verification rules. |
| `parameter-learning` | 参数学习 / Parameter Learning | 执行反馈训练负责生成、选择或优化 Infra 的代理权重。Execution feedback trains the weights of an infrastructure optimizer. |
| `evaluation` | 评测反馈 / Evaluation Feedback | 闭环支撑：正确性、质量约束、可信计时、独立复验、晋升或回退。Loop support through correctness, quality gates, trusted timing, independent verification, promotion or rollback. |

World models and cost models belong to model guidance, not a separate Infra layer. Static documents, fixed multi-agent workflows and unused logs do not establish memory or harness evolution. Evaluation is essential support but does not imply the evaluator itself learns.

世界模型与成本模型是机制实现。静态文档、固定多代理流程与未被复用的日志，不能作为经验学习或 Harness 进化的证据；评测器也不必自身进化。

## Resource roles / 资源角色

| Role | 说明 / Meaning |
| --- | --- |
| `method` | 优化方法：执行 Infra 改进闭环。A method or system that carries out an infrastructure-improvement loop. |
| `optimizer-training` | 优化代理训练：学习产生 Infra 改进的模型或策略；仍按其 Infra 目标归类。Trains an optimizer; classified by its infrastructure target. |
| `evaluation` | 评测与分析：直接研究或支撑改进闭环，不表示资源本身是自学习优化器。Directly studies or supports the improvement loop; not necessarily a self-learning optimizer. |

For example, [FlashInfer-Bench](https://arxiv.org/abs/2601.00227v1) evaluates and integrates generated kernels; [CUDAnalyst](https://arxiv.org/abs/2605.26720v1) analyzes how controlled tool feedback affects planning. They retain infrastructure target labels but appear in the separate evaluation/analysis section.

## Inclusion evidence / 收录证据

A method needs both an actual AI-compute infrastructure task and an evidenced feedback → retained-state update → subsequent-use loop. Record what changed, how later rounds inherited it, what was evaluated and the demonstrated reuse scope. Merely mentioning RSI, generating code once, retrying a fixed prompt or claiming possible Infra applications is insufficient.

方法必须有实际 Infra 任务，以及有证据的“反馈 → 状态更新 → 后续使用”闭环。标签是描述工具，不是 RSI 资格证明。普通 autotuning 或搜索也可能满足部分条件；需核对其自改进主张与证据，不能因代码更快就宣称优化器能力递归增长。

Distinguish program improvement, optimizer-state learning and improvements deployed in the optimizer's compute environment. Task-local evolution does not establish cross-task learning or recursive growth of the optimizer. A fixed external agent can improve an engine without improving itself; RSInfer and SEIS retain that limitation in their annotations.

程序进化、优化器学习与计算栈反哺分别看待。任务内、跨任务、跨会话、跨运行及跨硬件标签只表示来源支持的复用范围，不代表能力排名。固定外部代理推动引擎进化，不自动证明代理自身变强。

Eligible formats / 可收录形式：

- **Papers:** primary evidence for the mechanism and Infra task; exact title, first-submission month and reviewed version. 论文需核对原题、首次提交月份与审阅版本。
- **Projects:** public code, a technical blog/report/case write-up explaining the mechanism and experiments, and verifiable industry or community visibility. No fixed star threshold. 无论文项目也可收录，但知名度不能替代机制证据。
- **Evaluation and analysis:** directly studies Infra improvement or supplies a demonstrated generation–validation–deployment loop. 普通系统基准不因可能被 Agent 使用而自动入选。

## Versions and claims / 版本与结论

Sources include specific locations and reviewed versions. Keep paper, blog and repository experiments separate. A project page, integration artifact or prototype is not automatically the full implementation. Blog dates are not inferred project release dates.

每条记录来源定位、审阅版本、实现可用性与限制。未确认官方实现时明确说明；论文、博客和代码不自动共享实验结论。Arbor 与 Hyperloom、两个 CAKE 工作等分别保留证据。

Performance claims are author-reported unless a linked independent reproduction report exists. Source review is not full peer review or code audit. Submission and generation instructions are in [CONTRIBUTING.md](../CONTRIBUTING.md).
