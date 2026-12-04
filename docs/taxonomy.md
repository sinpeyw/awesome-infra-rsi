# Scope and Inclusion Criteria / 收录标准

[English home](../README.md) · [中文首页](../README.zh-CN.md) · [Annotated catalog](catalog.en.md) · [资源详录](catalog.md)

## Two requirements / 两个必要条件

A method must be **directly related to self-improvement** and have **AI compute infrastructure as its actual optimization target**.

1. **Feedback → state update → subsequent use.** Execution or evaluation changes retained experience, a model, a policy or a program archive, and later optimization uses that change.
2. **A concrete Infra task.** The original work improves kernels, compiled code, runtimes, inference serving, training execution or compute resources.

每项方法需同时有明确的自改进机制与实际 Infra 任务。仅在引言提到 RSI、固定重试或声称“可以用于 Infra”不满足条件。普通 Serving 技术、静态技巧库、一次性代码生成和通用资源清单不独立收录。

## What the labels mean / 怎样理解标签

| Evidence / 证据 | Claim supported / 可支持的主张 |
| --- | --- |
| Experience, world-model or policy updates / 经验、模型或策略更新 | Feedback learning within the stated reuse scope / 对应范围内的反馈学习 |
| Model, skill or harness co-evolution / 模型、技能或 Harness 协同进化 | The task generator, weights or research procedures change / 任务生成器、权重或研究流程被更新 |
| Validated programs and lineage seed later generations / 已验证实现与谱系参与下一代 | Accumulated improvement of Infra programs and search / 程序与搜索的累积改进 |
| Changes deployed in the AI compute stack / 成果部署到 AI 计算栈 | AI-driven improvement of its compute environment / AI 改进其计算环境 |

Task-local evolution does not establish cross-task learning or recursive growth of the optimizer's own capabilities. SEIS evolves an engine with a fixed agent; this catalog limits AlphaEvolve to its infrastructure applications. See the individual annotations.

任务内、跨任务、跨会话、跨运行和跨硬件标签描述来源支持的复用范围，不代表能力排名。程序更快、优化器学到经验和模型权重更新分别看待。

## Eligible resources / 资源类型

- **Papers:** primary evidence for both the mechanism and the Infra task; exact title, first-submission month and reviewed version.
- **Projects:** public repository, a technical blog, report or case write-up explaining the mechanism and experiments, and verifiable industry or community visibility. No fixed star threshold; official technical releases, public integrations and documented use are possible evidence.
- **Evaluation and analysis:** directly studies Infra improvement or supplies the generation–validation–deployment loop. Its inclusion does not imply that the environment itself learns.

无论文项目满足相同主题条件。行业发布与社区可见度不能替代机制核对。评测工作单列，普通系统基准不因可能被 agent 使用而自动入选。

The README groups papers and projects together by topic, retaining their resource types and source labels. Evaluation and analysis remain separate.

首页按主题合并展示论文与项目，保留资源类型和来源标识；评测与分析单列。

## Versions and evidence / 版本与证据

The catalog records source locations, reviewed versions, implementation availability and limitations. Related resources keep separate evidence: Arbor and Hyperloom are not merged; GEAK v4 is reviewed on v4 sources; renamed works retain their aliases.

论文、博客和代码不自动共享实验结论。未确认官方实现时明确说明；项目页、原型脚手架或展示产物不自动标作完整代码。项目博客日期也不当作首次发布日。

Performance claims remain author-reported unless an independent reproduction report is linked. Source review is not a full code audit or reproduction. Submission details are in [CONTRIBUTING.md](../CONTRIBUTING.md).
