# Awesome Infra RSI · 资源详录

> 由 data/resources.json 生成。修改数据后运行 python scripts/catalog.py build。

[首页](../README.zh-CN.md) · [English](catalog.en.md) · [BibTeX](../references.bib)

**15 项论文方法 · 3 个项目 · 3 项评测与集成工作** · 更新于 2026-12-04

性能结论来自作者报告；本仓库独立复现 0 项。

每条记录实际更新的状态、复用范围、发现和限制。一手来源后附章节定位及审阅版本；这不代表全文审稿、代码审计或独立复现。

[记忆、经验与世界模型](#memory) · [内核程序进化](#evolution) · [推理系统](#systems) · [训练与计算资源](#training) · [评测与集成](#evaluation)

<a id="memory"></a>
## 记忆、经验与世界模型

<a id="kope"></a>
### KOPE

**Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**

2026-08 · 论文 · arXiv · arXiv v1
经验记忆 / 检索策略 · 跨任务 / 跨硬件

- **Infra 对象**: Ascend 等硬件上的算子优化
- **反馈与更新**: 把决策、执行结果与分支写入经验图，在固定上下文预算下检索注入，影响后续步骤和任务。
- **证据与发现**: 提供记忆与上下文管理消融，并分开分析跨硬件覆盖率和性能。
- **适用边界**: 源硬件经验可扩大覆盖却降低目标性能；需同时看固定交集计时与全任务成功率。未确认官方代码入口。
- **涉及平台**: Ascend 910C, K3 accelerator
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2608.25570v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2608.25570v1) — Experience Graph Memory; Experimental Setup; Ablations; Appendix A cross-hardware transfer

来源审阅: 2026-12-04.

<a id="evokernel"></a>
### EvoKernel

**Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**

2026-03 · 论文 · arXiv · arXiv v1
经验记忆 / 检索策略 · 跨任务 / 任务内

- **Infra 对象**: 以 Ascend C 为主的 NPU 算子合成
- **反馈与更新**: 为起草和提速阶段学习不同的记忆价值，反馈更新检索 Q 值，并在算子任务间共享经验。
- **证据与发现**: 包含检索策略和多任务记忆消融，并扩展到其他后端。
- **适用边界**: 生成正确性和相对初稿加速是不同指标；官方项目页已确认，未把同名 Triton 仓库当作论文实现。
- **涉及平台**: Ascend NPU, NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2603.10846v1) · [项目](https://evokernel.zhuo.li/)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2603.10846v1) — §3.2–3.5 value-driven memory and verification; §4.3–4.5 generalization and ablations

来源审阅: 2026-12-04.

<a id="kernelagent"></a>
### KernelAgent

**KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**

2026-03 · 项目 · PyTorch technical blog
经验记忆 · 任务内

- **Infra 对象**: 推理用 Triton 算子
- **反馈与更新**: 将硬件诊断、改动效果和失败原因写成跨轮共享反思，供后续优化代理调整方向。
- **证据与发现**: 官方博客报告 H100 上的 KernelBench L1 实验，并公开了优化工作流。
- **适用边界**: 跨轮反思是任务内学习；仓库支持范围与博客实际评估平台分别看待。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库
- **行业或社区可见度**: PyTorch 官方技术发布，提供 meta-pytorch 公开实现。 [依据](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)
- 月份为所列技术博客的日期，项目首次发布日未据此推断。

[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [代码](https://github.com/meta-pytorch/KernelAgent)

**来源定位**

- [2026-03-06](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) — Learn across rounds through shared memory; Orchestration; performance summary
- [checked 2026-12-04](https://github.com/meta-pytorch/KernelAgent/blob/main/README.md) — Hardware-guided optimization pipeline

来源审阅: 2026-12-04.

<a id="kernelclaw"></a>
### KernelClaw

**KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**

2026-03 · 论文 · arXiv · arXiv v2
经验记忆 · 任务内

- **Infra 对象**: GPU 算子优化与修复
- **反馈与更新**: 在任务内写回修复和优化尝试及结果，下一轮规划读取轨迹，减少重复失败与低收益策略。
- **证据与发现**: v2 给出双记忆设计、消融及审计后的评估；仓库名为 KernelMem。
- **适用边界**: 原名 KernelSkill；长期专家规则与动态短期轨迹要区分，不声称专家库自动跨任务学习。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库
- **别名 / 旧名**: KernelSkill, KernelMem

[论文](https://arxiv.org/abs/2603.10085v2) · [代码](https://github.com/0satan0/KernelMem)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2603.10085v2) — §4.3 Dual-Memory; §5.6 Ablation; Appendices H/Q/R

来源审阅: 2026-12-04.

<a id="k-search"></a>
### K-Search

**K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**

2026-02 · 论文 · arXiv · arXiv v2
世界模型 / 搜索状态 · 任务内

- **Infra 对象**: GQA、MLA、MoE 等复杂算子
- **反馈与更新**: 执行反馈共同更新世界模型与搜索，分离高层算法规划和底层实现，保留非单调优化路径。
- **证据与发现**: 评估包含 FlashInfer 复杂算子与 GPU Mode 任务，重点是结构性规划。
- **适用边界**: 当前证据以单问题搜索为主；没有因此证明跨任务持续学习或完整服务收益。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2602.19128v2) · [代码](https://github.com/caoshiyi/K-Search)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2602.19128v2) — Search via Co-Evolving World Model; experiments
- [checked 2026-12-04](https://github.com/caoshiyi/K-Search/blob/main/README.md) — Overview; multi-backend task system

来源审阅: 2026-12-04.

<a id="kernelblaster"></a>
### KernelBlaster

**KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**

2026-02 · 论文 · arXiv · arXiv v1
经验记忆 · 跨任务 / 跨硬件

- **Infra 对象**: 多代 GPU 上的 CUDA 优化
- **反馈与更新**: 把性能状态、变换和结果写入 Persistent CUDA Knowledge Base，后续任务检索并更新优化策略。
- **证据与发现**: 原文区分上下文中的策略学习与参数微调，并提供验证、剖析和复现组件。
- **适用边界**: 跨硬件主张仍受论文测试平台与知识库构建过程约束，不能据此假定任意 GPU 都可直接迁移。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2602.14293v1) · [代码](https://github.com/NVlabs/KernelBlaster)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2602.14293v1) — §3 Methodology: knowledge-base construction and policy evaluation; §4 Evaluation

来源审阅: 2026-12-04.

<a id="kernelevolve"></a>
### KernelEvolve

**KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**

2025-12 · 论文 · ISCA 2026 · arXiv v4
经验记忆 / 搜索状态 · 任务内 / 跨会话

- **Infra 对象**: 推荐模型的训练与推理算子
- **反馈与更新**: 持久化搜索节点和诊断报告，按运行反馈组织后续上下文；官方技术报告还描述成功策略写回技能库。
- **证据与发现**: 论文包含异构算子测试与生产推荐模型案例，官方博客解释跨会话技能积累。
- **适用边界**: 跨会话技能机制的出处是官方报告；未确认公开的完整 agent 实现，不把论文案例当作开源复现。
- **涉及平台**: NVIDIA GPU, AMD GPU, Meta MTIA
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2512.23236v4) · [博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)

**来源定位**

- [arXiv v4](https://arxiv.org/html/2512.23236v4) — §3.2.2 Context Memory Sub-Agent; §4–5 evaluation
- [2026-04-02](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/) — Retrieval-Augmented Knowledge Base

来源审阅: 2026-12-04.

<a id="accelopt"></a>
### AccelOpt

**AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**

2025-11 · 论文 · MLSys 2026 · arXiv v2
经验记忆 · 跨任务

- **Infra 对象**: AI 加速器算子
- **反馈与更新**: 从执行过的慢快算子对总结可复用策略，整理进优化记忆，指导后续任务。
- **证据与发现**: NKIBench 实验研究优化记忆的累计收益；公开仓库还包含 NVIDIA 路径。
- **适用边界**: 论文的 Trainium 实验与仓库后续 GPU 路径分别记录；不混用其性能结论。
- **涉及平台**: AWS Trainium, NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2511.15915v2) · [代码](https://github.com/zhang677/AccelOpt) · [项目](https://ppl.stanford.edu/accelopt.html)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2511.15915v2) — Optimization memory; NKIBench evaluation
- [checked 2026-12-04](https://github.com/zhang677/AccelOpt/blob/master/README.md) — Setup: AWS Trainium / NVIDIA GPU

来源审阅: 2026-12-04.

<a id="aspl-agent"></a>
### ASPL Agent (V1)

**Adaptive Self-improvement LLM Agentic System for ML Library Development**

2025-02 · 论文 · ICML 2025 · arXiv v2
经验记忆 · 跨任务

- **Infra 对象**: 架构专用机器学习算子库
- **反馈与更新**: 从已解决任务筛选、去重和分层选择演示经验，用于下一轮未解决或新增的算子任务。
- **证据与发现**: 原文给出经验选择算法及系统消融；主要指标是算子库生成的功能正确性。
- **适用边界**: 本条限定 2025 年 V1 工作；主要评价功能正确性，不能当作推理加速。公开代码只发布 BMM 基准子集，上下文学习不等于权重训练。
- **涉及平台**: Reconfigurable accelerator
- **实现入口**: 公开仓库
- **别名 / 旧名**: ASPL Agent, PCL-lite

[论文](https://arxiv.org/abs/2502.02534v2) · [出版页](https://proceedings.mlr.press/v267/zhang25at.html) · [代码](https://github.com/zhang677/PCL-lite) · [博客](https://zhang677.github.io/blog_md/aspl.html)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2502.02534v2) — §3 Adaptive self-improvement learning; §6 Experiments
- [checked 2026-12-04](https://github.com/zhang677/PCL-lite/blob/master/README.md) — Self-improvement agent experiment; Guide §3: only BMM tasks are public

来源审阅: 2026-12-04.

<a id="evolution"></a>
## 内核程序进化

<a id="compoundingkernel"></a>
### CompoundingKernel

**CompoundingKernel: Self-Improving from Zero to First**

2026-11 · 论文 · arXiv · arXiv v2
代码进化 / 搜索状态 · 任务内

- **Infra 对象**: GPU 算子实现
- **反馈与更新**: 每个问题保留正确算子与谱系，控制器读取历史选择父代和探索方向，继续产生经外部检查的后代。
- **证据与发现**: 论文研究可靠测量吞吐、搜索控制和档案复用。
- **适用边界**: 这支持问题内代码与搜索状态的累积改进；不据此声称模型权重学习、跨任务泛化或当前榜单名次。
- **涉及平台**: NVIDIA B200
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2611.19230v2) · [产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)

**来源定位**

- [arXiv v2](https://arxiv.org/abs/2611.19230v2) — Abstract: per-problem archive, lineage and controller

来源审阅: 2026-12-04.

<a id="forgekernel"></a>
### ForgeKernel

**ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**

2026-11 · 论文 · arXiv · arXiv v1
代码进化 / 经验记忆 · 跨运行 / 跨任务

- **Infra 对象**: Attention、MoE 等硬件算子
- **反馈与更新**: 晋级经过验证的算子作为下一代参考，同时将独立验证的硬件机制积累为跨运行知识。
- **证据与发现**: 原文区分运行内架构重规划与跨运行参考晋级，并给出多代实验。
- **适用边界**: 论文的多硬件结果与公开实现的支持范围分别记录；发布设计中自进化脚本当前限定 CuTe DSL 任务。
- **涉及平台**: NVIDIA GPU, Ascend NPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2611.04998v1) · [代码](https://github.com/OpenBMB/ForgeKernel)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2611.04998v1) — §3.4 Self-Evolution; §3.5 Knowledge Validation and Reuse; §4.3 experiments
- [checked 2026-12-04](https://github.com/OpenBMB/ForgeKernel/blob/main/docs/design/v1-launch.md) — §11 The self-evolution script

来源审阅: 2026-12-04.

<a id="avo"></a>
### AVO

**AVO: Agentic Variation Operators for Autonomous Evolutionary Search**

2026-03 · 论文 · NeurIPS 2026 · arXiv v2
代码进化 / 搜索状态 · 任务内

- **Infra 对象**: 高性能 Attention 等算子
- **反馈与更新**: 代理读取实现谱系与执行反馈，进行实现变异、修复和验证；长程监督在搜索停滞时重定向探索。
- **证据与发现**: v2 提供持续演化、同预算组件消融及跨谱系共享的初步实验。
- **适用边界**: 领域知识库在报告的演化运行中保持固定；不能表述为知识库已共同学习或长期跨任务经验积累。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2603.24517v2)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2603.24517v2) — §3.3 Continuous Evolution; Appendices E/F/G

来源审阅: 2026-12-04.

<a id="systems"></a>
## 推理系统

<a id="seis"></a>
### SEIS

**SEIS: Self-Evolving Inference Systems**

2026-10 · 论文 · arXiv · arXiv v1
代码进化 / 经验记忆 · 跨会话

- **Infra 对象**: 完整 mini-sglang 推理引擎
- **反馈与更新**: 后续会话继承已验收的引擎代码、进度报告与评价结果；并行链可共享发现。
- **证据与发现**: 对比独立尝试与继承式会话，并用数值和下游任务门槛检查整机优化。
- **适用边界**: Agent 固定；论文主要结果为 Qwen3-0.6B、H100、单请求。项目页链接的公开脚手架另报告 RTX PRO 6000 实验，不能直接当作论文的完整复现版本。
- **涉及平台**: NVIDIA H100 (paper), NVIDIA RTX PRO 6000 (linked scaffold)
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2610.04646v1) · [项目](https://github.com/nehzux/SEIS) · [产物](https://github.com/smth-fun/self-evolving-inference-system)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.04646v1) — §3.2–3.4 gates and session protocols; §5 inherited work; §6 evaluation limits
- [checked 2026-12-04](https://github.com/nehzux/SEIS/blob/main/README.md) — Engine code and reports pass between sessions
- [checked 2026-12-04](https://github.com/smth-fun/self-evolving-inference-system/blob/main/README.md) — How it works; Results; Reproducing — linked public scaffold

来源审阅: 2026-12-04.

<a id="hyperloom"></a>
### Hyperloom

**Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**

2026-09 · 项目 · ROCm technical blog
经验记忆 / 代码进化 · 跨会话

- **Infra 对象**: 推理服务的配置、框架与算子
- **反馈与更新**: 会话读入已验证配方，结束时回写配置、补丁、测量和失败经验，供下一会话重放与继续改进。
- **证据与发现**: 官方报告给出整机验收、配方库与跨工作点复测流程；仓库列出上游优化记录。
- **适用边界**: 按博客与项目审阅，性能属于作者报告。与 Arbor 相关，但不将二者的版本、功能和实验合并。
- **涉及平台**: AMD GPU
- **实现入口**: 公开仓库
- **相关工作**: [Arbor](#arbor) · [GEAK v4](#geak)
- **行业或社区可见度**: ROCm 官方技术发布及公开项目，提供上游集成记录。 [依据](https://github.com/AMD-AGI/Hyperloom)
- 月份为所列技术博客的日期，项目首次发布日未据此推断。

[代码](https://github.com/AMD-AGI/Hyperloom) · [博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)

**来源定位**

- [2026-09-21](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html) — How Hyperloom Works; Self-Evolving Experience for Cumulative Optimization
- [checked 2026-12-04](https://github.com/AMD-AGI/Hyperloom/blob/main/docs/conceptual/optimization-loop.md) — CLOSE; Feedback loops; artifacts

来源审阅: 2026-12-04.

<a id="arbor"></a>
### Arbor

**Arbor: How Search Policy Shapes Agent Behavior in System Optimization**

2026-06 · 论文 · arXiv · arXiv v2
经验记忆 / 搜索状态 · 任务内

- **Infra 对象**: 跨框架、配置与算子的系统优化
- **反馈与更新**: 每轮将验收与失败写回优化树和知识账本，搜索策略据累计证据重新排序并扩展目标。
- **证据与发现**: 在相同 agent、树、工具与评价层下比较搜索策略，区分框架修复与算子重写。
- **适用边界**: Arbor 是方法论文；Hyperloom 是相关项目。项目的 Recipe KB 与生产功能不自动当作该论文的实验或开源实现。
- **涉及平台**: AMD GPU
- **实现入口**: 未确认官方实现入口
- **相关工作**: [Hyperloom](#hyperloom)

[论文](https://arxiv.org/abs/2606.12563v2)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2606.12563v2) — §2.2 Optimization Tree and Knowledge Ledger; §2.3 validation; §4.2 policy comparison

来源审阅: 2026-12-04.

<a id="geak"></a>
### GEAK v4

**GEAK v4**

— · 项目 · AMD technical report
经验记忆 / 搜索状态 · 任务内 / 跨运行

- **Infra 对象**: GPU 算子和完整模型推理服务
- **反馈与更新**: 独立验收后更新工作流记忆、洞察和经验卡片，后续轮次或运行再检索，并以实机结果裁定。
- **证据与发现**: 官方文章区分算子与端到端工作流；公开 v4.0.0 标签可固定实现版本。
- **适用边界**: 跨运行学习来自官方描述，代码内的只读 perf_knowledge 不能被误当作自动更新的经验库；未核实 v4 首发日期。
- **涉及平台**: AMD GPU
- **实现入口**: 公开仓库
- **行业或社区可见度**: AMD 官方技术发布，并提供公开的 v4 实现标签。 [依据](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)

[代码](https://github.com/AMD-AGI/GEAK/tree/v4.0.0) · [博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)

**来源定位**

- [GEAK v4 report](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html) — Evolution; kernel workflow; evidence-gated learning loop
- [v4.0.0](https://github.com/AMD-AGI/GEAK/blob/v4.0.0/README.md) — Cross-round memory; repository layout

来源审阅: 2026-12-04.

<a id="training"></a>
## 训练与计算资源

<a id="infrarsi"></a>
### InfraRSI

**InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**

2026-11 · 论文 · arXiv · arXiv v1
经验记忆 / 搜索状态 · 任务内 / 跨硬件

- **Infra 对象**: 分布式训练执行、算子与启动配置
- **反馈与更新**: 用执行时间、OOM 和验证结果修正先验及性能/内存模型，沉淀跨硬件经验指导后续搜索。
- **证据与发现**: 联合搜索配置与代码，记录失败成本，并区分运行内先验修正和跨环境经验。
- **适用边界**: 原始实验是训练，不能把其收益写成推理服务结果；公开实现与论文实验需固定各自版本。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2611.11558v1) · [代码](https://github.com/TokenRhythm/InfraRSI)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2611.11558v1) — Five-stage workflow; online prior revision; cross-hardware experience bank

来源审阅: 2026-12-04.

<a id="alphaevolve"></a>
### AlphaEvolve · Infra

**AlphaEvolve: A coding agent for scientific and algorithmic discovery**

2025-06 · 论文 · arXiv · arXiv v1
代码进化 · 反哺 AI 计算栈

- **Infra 对象**: 数据中心调度、训练内核与编译后代码
- **反馈与更新**: 候选代码经自动评价进入程序库，再作为后续进化的父代；这里只收录论文中的基础设施应用。
- **证据与发现**: §3.3 描述已部署的调度和 Gemini 训练内核改进，形成 AI 改进支撑自身计算栈的具体案例。
- **适用边界**: 通用数学发现不属于本条范围；代码进化和部署案例不等于已证明优化器能力无界递归增长。
- **涉及平台**: Google TPU, Datacenter
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2506.13131v1) · [博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2506.13131v1) — §2.4–2.5 evaluation/evolution; §3.3 computing ecosystem

来源审阅: 2026-12-04.

<a id="evaluation"></a>
## 评测与集成

<a id="rsibench-infra"></a>
### RSIBench-Infra

**RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?**

2026-11 · 评测 · arXiv · arXiv v2
闭环评价 · 评价与集成

- **Infra 对象**: 生产规模训练与推理软件栈
- **反馈与更新**: 让代理改动引擎、算子和指令层，以独立部署、质量约束和端到端计时评价基础设施改进。
- **证据与发现**: 面向多模型、多模态和多加速器任务；评价对象与主题直接相交。
- **适用边界**: 任务级加速不自动证明跨任务学习；训练/推理子集与任务覆盖需分开报告。
- **涉及平台**: NVIDIA GPU, Ascend NPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2611.24395v2) · [项目](https://rsibench-infra.github.io/)

**来源定位**

- [arXiv v2](https://arxiv.org/abs/2611.24395v2) — Benchmark tasks; OCI submission protocol; independent evaluation

来源审阅: 2026-12-04.

<a id="inferencebench"></a>
### InferenceBench

**InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**

2026-05 · 评测 · arXiv · arXiv v1
闭环评价 · 评价与集成

- **Infra 对象**: 可运行的 LLM 推理服务
- **反馈与更新**: 给代理固定时间预算优化 Prefill、Decode、并发或综合目标，保留执行轨迹并检查质量与完整性。
- **证据与发现**: 对比同预算简单搜索与 agent，揭示方案探索、部署和系统化测量的差异。
- **适用边界**: 衡量开放式优化任务的表现，不独立证明持续学习；质量门槛与完整性检查仍是具体协议。
- **涉及平台**: NVIDIA H100
- **实现入口**: 公开仓库
- **日期备注**: First-submission date reported on the primary arXiv page: 2026-05-20.

[论文](https://arxiv.org/abs/2607.20468v1) · [代码](https://github.com/aisa-group/InferenceBench)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2607.20468v1) — §3.1–3.4 task, scenarios, quality/integrity gates; §4–5 results

来源审阅: 2026-12-04.

<a id="flashinfer-bench"></a>
### FlashInfer-Bench

**FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**

2026-01 · 评测 · arXiv · arXiv v1
闭环评价 · 评价与集成

- **Infra 对象**: 真实 Serving 轨迹上的算子与引擎集成
- **反馈与更新**: 统一工作负载、候选实现和评测记录，并将已选算子替换回推理引擎，连接生成、评价与部署。
- **证据与发现**: 直接为 AI 改进推理内核的闭环提供接口与真实工作负载，而非单独列举一个算子库。
- **适用边界**: 它是闭环评价与集成环境；是否形成持续学习，取决于接入代理和其经验更新协议。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2601.00227v1) · [代码](https://github.com/flashinfer-ai/flashinfer-bench)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2601.00227v1) — FlashInfer Trace; benchmarking; dynamic substitution / apply

来源审阅: 2026-12-04.
