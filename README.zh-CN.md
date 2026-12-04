<h1 align="center">Awesome Infra RSI</h1>

<p align="center"><strong>面向 AI 基础设施的递归自改进</strong></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="docs/catalog.md">资源详录</a> ·
  <a href="references.bib">BibTeX</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

精选**直接面向 AI 计算基础设施自改进**的论文、项目与评测。以推理为重点，覆盖内核优化、编译优化、推理系统、训练系统与资源调度。

方法需由执行反馈更新保留状态，并在后续 Infra 优化中使用。[收录标准 →](docs/taxonomy.md)

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-compact-dark.svg">
      <source media="(max-width: 640px)" srcset="assets/infra-rsi-map-compact.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="Agent 优化 Infra，反馈更新保留状态，并用于下一轮优化。">
    </picture>
  </a>
</p>

<!-- BEGIN STATS -->
**40 项论文方法 · 8 个项目 · 4 项评测与分析** · 更新于 2026-12-04
<!-- END STATS -->

<!-- BEGIN CONTENTS -->
## 目录

- [论文与项目](#resources)：[内核优化](#kernels) · [编译优化](#compilers) · [推理系统](#inference) · [训练系统](#training) · [资源调度](#scheduling)
- [评测与分析](#evaluation)
- [机制索引](docs/mechanisms.md)
- [贡献](#contributing)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>

**机制标签**（可多选）：[`经验记忆`](docs/mechanisms.md#memory) · [`搜索进化`](docs/mechanisms.md#search) · [`模型引导`](docs/mechanisms.md#model-guidance) · [`Harness 进化`](docs/mechanisms.md#harness) · [`参数学习`](docs/mechanisms.md#parameter-learning) · [`评测反馈`](docs/mechanisms.md#evaluation)

主目录按 Infra 优化对象分类；标签可跳转到机制索引。优化代理训练另作标识；实际更新状态、复用范围与来源见详注。[分类说明 →](docs/taxonomy.md)
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

## 论文与项目

按主要优化对象分组，组内按论文首次提交、项目发布或博客月份倒序。跨对象工作只完整收录一次；其余应用见交叉引用与详注。论文链接固定到审阅版本。

<a id="kernels"></a>

### 内核优化

单算子、融合算子及内核库的生成与优化；训练场景中的算子仍归此类。

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.19230v2)] [[产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[详注](docs/catalog.md#compoundingkernel)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 每个问题保留正确算子与谱系，控制器读取历史选择父代和探索方向，继续产生经外部检查的后代。

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04998v1)] [[代码](https://github.com/OpenBMB/ForgeKernel)] [[详注](docs/catalog.md#forgekernel)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`经验记忆`](docs/mechanisms.md#memory) — 晋级经过验证的算子作为下一代参考，同时将独立验证的硬件机制积累为跨运行知识。

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.03517v1)] [[产物](https://github.com/Snowflake-AI-Research/flash-cuda)] [[详注](docs/catalog.md#kernelseek)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 在进化变体中保留实现谱系与评测结果，策略代理据历史提出下一代待验证问题，驱动并行变异。

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04104v1)] [[代码](https://github.com/ucb-bar/ModelBlaster)] [[详注](docs/catalog.md#modelblaster)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 把性能状态、变换和结果积累到长期知识库，以 Actor–Critic 文本反馈指导后续算子和模型优化。

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.18083v1)] [[代码](https://github.com/areal-project/AReaL-RSI)] [[详注](docs/catalog.md#areal-rsi-kernels)]<br>
  [`Harness 进化`](docs/mechanisms.md#harness) [`经验记忆`](docs/mechanisms.md#memory) — 共享带来源和适用条件的经验，研究结束后审阅并修订角色、知识与技能，供后续研究轮次使用。

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.27588v1)] [[详注](docs/catalog.md#ascendevolve)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`经验记忆`](docs/mechanisms.md#memory) — 以版本核验的硬件知识解释运行结果，把候选和经验积累进两阶段进化搜索，指导后续变换。

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.31034v1)] [[项目](https://gitcode.com/cann/cannbot-skills)] [[产物](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[详注](docs/catalog.md#cannbot-cake)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`Harness 进化`](docs/mechanisms.md#harness) — CAKE Book 记录有版本和来源的运行经验；持续代理据 CI 证据提出路由、技能与修复更新，经人工审阅后用于后续运行。

- **EAT · Kernel scope — Evolving Agent Teams**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.36848v1)] [[代码](https://github.com/caoshiyi/EAT)] [[详注](docs/catalog.md#evolving-agent-teams)]<br>
  [`Harness 进化`](docs/mechanisms.md#harness) [`经验记忆`](docs/mechanisms.md#memory) — 监督代理依据成败重设团队角色、协作和知识组织；持久文件系统把发现与算子版本传给后续团队。

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.38329v1)] [[产物](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[详注](docs/catalog.md#rngd-kernel-loop)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 从文档核验、微基准与编译错误建立并修订目标知识库，保留 Design Tree 和已验收实现供后续代理使用。

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.35140v1)] [[代码](https://github.com/areal-project/AReaL-TIK)] [[详注](docs/catalog.md#areal-tik)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 以优化 IR 持久保存派生图、失败候选和验证证据，后续分支复用历史，并只晋级满足数值与时延约束的实现。

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.33074v2)] [[代码](https://github.com/kcxain/KernelZero)] [[详注](docs/catalog.md#kernelzero)]<br>
  [`参数学习`](docs/mechanisms.md#parameter-learning) `优化代理训练` — Proposer 持续生成贴近 Coder 能力边界的任务，两者由正确性和性能奖励交替更新，推动课程与模型协同进化。

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.35568v1)] [[详注](docs/catalog.md#sage)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 追踪经验是否被采用及其执行收益，更新检索效用，并将高价值规则整合进有容量限制的常驻记忆。

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.25570v1)] [[详注](docs/catalog.md#kope)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 把决策、执行结果与分支写入经验图，在固定上下文预算下检索注入，影响后续步骤和任务。

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. *arXiv · 2026-07*. [[论文](https://arxiv.org/abs/2607.26661v3)] [[详注](docs/catalog.md#agenticcann)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 按阶段在算法与实现变异之间调整探索，利用编译、精度与性能反馈更新候选种群。

- **Atrex-Kernel-Agent (AKA) — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. *arXiv · 2026-07*. [[论文](https://arxiv.org/abs/2607.14541v1)] [[代码](https://github.com/alibaba/atrex-kernel-agent)] [[项目](https://github.com/alibaba/atrex-bench)] [[详注](docs/catalog.md#atrex-aka)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`经验记忆`](docs/mechanisms.md#memory) — 记录性能诊断、已验收算子与迭代记忆；停滞时仅遮蔽部分记忆，保留基线和证据后重启搜索。

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.16497v3)] [[代码](https://github.com/GAIR-NLP/daVinci-kernel)] [[详注](docs/catalog.md#davinci-kernel)]<br>
  [`参数学习`](docs/mechanisms.md#parameter-learning) [`经验记忆`](docs/mechanisms.md#memory) `优化代理训练` — 将已验证轨迹总结为技能，反馈筛选后写入共享库，并联合训练技能选择、生成和总结代理。

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2607.20501v1)] [[详注](docs/catalog.md#mkevolve)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 在模块化搜索中保留已验证子程序和组合，以性能束搜索迭代拆分、融合及算子实现。

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *技术项目 · 2026-05*. [[代码](https://github.com/TongmingLAIC/AKO4X)] [[技术说明](https://tongminglaic.github.io/AKO/)] [[项目](https://github.com/TongmingLAIC/AKO4ALL)] [[详注](docs/catalog.md#ako4x)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`Harness 进化`](docs/mechanisms.md#harness) — 主代理从每轮验收档案选择下一轮起点；可选模式还据回顾证据审核并应用知识、模板和工具改进。

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.29734v2)] [[详注](docs/catalog.md#htam)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 将全局方向、局部策略和状态转移组织为层级记忆图，用执行反馈更新节点与边，指导后续动作。

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.30359v2)] [[详注](docs/catalog.md#kernel-foundry-experts)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`经验记忆`](docs/mechanisms.md#memory) — 多岛候选进化结合诊断反馈，将优化经验整理进库，检索后用于后续候选生成。

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.21331v1)] [[代码](https://github.com/RightNow-AI/autokernel)] [[详注](docs/catalog.md#autokernel)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 保留通过验证的实现与结果账本，以编辑—测量—保留或回退循环演进算子，并按模型耗时分配后续预算。

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[论文](https://arxiv.org/abs/2603.24517v2)] [[详注](docs/catalog.md#avo)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 代理读取实现谱系与执行反馈，进行实现变异、修复和验证；长程监督在搜索停滞时重定向探索。

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10846v1)] [[项目](https://evokernel.zhuo.li/)] [[详注](docs/catalog.md#evokernel)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 为起草和提速阶段学习不同的记忆价值，反馈更新检索 Q 值，并在算子任务间共享经验。

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.28342v2)] [[产物](https://github.com/sgl-project/sglang/pull/20778)] [[详注](docs/catalog.md#kernel-smith)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 从质量—多样性档案抽取父代与启发候选，把编译、数值、性能和错误日志反馈给下一代搜索。

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *技术项目 · 博客 2026-03*. [[代码](https://github.com/meta-pytorch/KernelAgent)] [[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[详注](docs/catalog.md#kernelagent)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 将硬件诊断、改动效果和失败原因写成跨轮共享反思，供后续优化代理调整方向。

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10085v2)] [[代码](https://github.com/0satan0/KernelMem)] [[详注](docs/catalog.md#kernelclaw)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 在任务内写回修复和优化尝试及结果，下一轮规划读取轨迹，减少重复失败与低收益策略。

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.12440v2)] [[代码](https://github.com/isl-org/kernelfoundry)] [[详注](docs/catalog.md#kernelfoundry-isl)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`Harness 进化`](docs/mechanisms.md#harness) — 保留 MAP-Elites 多样性档案指导变异，同时根据搜索轨迹修订提示组件，减少长程上下文退化。

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.19128v2)] [[代码](https://github.com/caoshiyi/K-Search)] [[详注](docs/catalog.md#k-search)]<br>
  [`模型引导`](docs/mechanisms.md#model-guidance) [`搜索进化`](docs/mechanisms.md#search) — 执行反馈更新搜索树、前沿行动与优先级，以模型引导规划和局部代码改写继续探索，保留非单调优化路径。

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.14293v1)] [[代码](https://github.com/NVlabs/KernelBlaster)] [[详注](docs/catalog.md#kernelblaster)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 把性能状态、变换和结果写入 Persistent CUDA Knowledge Base，后续任务检索并更新优化策略。

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[论文](https://arxiv.org/abs/2512.23236v4)] [[博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[详注](docs/catalog.md#kernelevolve)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 持久化搜索节点和诊断报告，按运行反馈组织后续上下文；官方技术报告还描述成功策略写回技能库。

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[论文](https://arxiv.org/abs/2511.15915v2)] [[代码](https://github.com/zhang677/AccelOpt)] [[项目](https://ppl.stanford.edu/accelopt.html)] [[详注](docs/catalog.md#accelopt)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 从执行过的慢快算子对总结可复用策略，整理进优化记忆，指导后续任务。

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. *arXiv · 2025-10*. [[论文](https://arxiv.org/abs/2510.03760v1)] [[详注](docs/catalog.md#evoengineer)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 以执行性能维护候选种群，并用分层遍历策略选择待变异实现，保留分支供后续搜索。

- **AI CUDA Engineer · Robust revision — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. *arXiv · 2025-09*. [[论文](https://arxiv.org/abs/2509.14279v1)] [[博客](https://sakana.ai/ai-cuda-engineer/)] [[项目](https://github.com/SakanaAI/robust-kbench)] [[产物](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[详注](docs/catalog.md#ai-cuda-engineer)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 从已评价算子档案采样父代与组合候选，将正确性和性能检查的结果写回进化搜索。

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *arXiv · 2025-09*. [[论文](https://arxiv.org/abs/2509.14265v1)] [[代码](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[详注](docs/catalog.md#eok)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 将历史库优化抽象为思路先验，以性能评价共同选择和变异优化思路及对应代码种群。

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *ICLR 2026 (Oral) · 2025-07*. [[论文](https://arxiv.org/abs/2507.19457v2)] [[项目](https://github.com/gepa-ai/gepa)] [[产物](https://github.com/gepa-ai/gepa-artifact)] [[详注](docs/catalog.md#gepa-kernels)]<br>
  [`Harness 进化`](docs/mechanisms.md#harness) — 反思编译、剖析和执行反馈，保留并组合高价值提示，更新算子生成代理后续使用的指令。

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. *技术项目 · 博客 2025-06*. [[代码](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[博客](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[项目](https://github.com/algorithmicsuperintelligence/openevolve)] [[详注](docs/catalog.md#openevolve-metal)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 以数值与性能评价维护候选档案和岛屿种群，抽取父代与参考实现继续变异 Metal 代码。

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[论文](https://arxiv.org/abs/2502.02534v2)] [[代码](https://github.com/zhang677/PCL-lite)] [[博客](https://zhang677.github.io/blog_md/aspl.html)] [[详注](docs/catalog.md#aspl-agent)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) — 从已解决任务筛选、去重和分层选择演示经验，用于下一轮未解决或新增的算子任务。

**其他分类中的相关应用：** [InfraRSI](docs/catalog.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.md#researchboost-agent) · [Hyperloom](docs/catalog.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.md#cake-compiler) · [Arbor](docs/catalog.md#arbor) · [AlphaEvolve · Infra](docs/catalog.md#alphaevolve) · [GEAK v4](docs/catalog.md#geak) · [kern](docs/catalog.md#kern)

<a id="compilers"></a>

### 编译优化

反馈驱动的编译器、IR、优化 Pass 与图变换改进；仅调用编译器不属于本类。

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.12629v1)] [[产物](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[详注](docs/catalog.md#cake-compiler)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`Harness 进化`](docs/mechanisms.md#harness) — 由新算子需求与失败报告驱动 IR、降级规则和静态检查更新，经算子集验证后用于下一类算子搜索。

<a id="systems"></a><a id="inference"></a>

### 推理系统

推理引擎与运行时的整体改进，包括请求调度、缓存管理、执行路径和部署更新。

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *arXiv · 2026-12*. [[论文](https://arxiv.org/abs/2612.05815v1)] [[代码](https://github.com/open-agent-infra/RSInfer)] [[详注](docs/catalog.md#rsinfer)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`评测反馈`](docs/mechanisms.md#evaluation) — 代理在事务化隔离单元上修改引擎，冷启动校验通过后晋级已标识的系统版本，作为后续优化基线。

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.04646v1)] [[项目](https://github.com/nehzux/SEIS)] [[产物](https://github.com/smth-fun/self-evolving-inference-system)] [[详注](docs/catalog.md#seis)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`经验记忆`](docs/mechanisms.md#memory) — 后续会话继承已验收的引擎代码、进度报告与评价结果；并行链可共享发现。

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *技术项目 · 博客 2026-09*. [[代码](https://github.com/AMD-AGI/Hyperloom)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[详注](docs/catalog.md#hyperloom)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 会话读入已验证配方，结束时回写配置、补丁、测量和失败经验，供下一会话重放与继续改进。

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.12563v2)] [[详注](docs/catalog.md#arbor)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 每轮将验收与失败写回优化树和知识账本，搜索策略据累计证据重新排序并扩展目标。

- **GEAK v4**. *技术项目*. [[代码](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[详注](docs/catalog.md#geak)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 独立验收后更新工作流记忆、洞察和经验卡片，后续轮次或运行再检索，并以实机结果裁定。

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *技术项目*. [[代码](https://github.com/InferMatrixLab/InferRSI)] [[技术说明](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[详注](docs/catalog.md#inferrsi)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) — 冻结质量与性能协议，以逐轮证据指导引擎改动；经审阅的发现写入知识库，供后续优化运行检索。

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *技术项目*. [[代码](https://github.com/pegainfer-project/kern)] [[技术说明](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[详注](docs/catalog.md#kern)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`Harness 进化`](docs/mechanisms.md#harness) — 将已验收的 Manifest 和算子用于下一轮服务，并据运行证据修订任务简报、性能归因与回归门槛。

**其他分类中的相关应用：** [ModelBlaster](docs/catalog.md#modelblaster)

<a id="training"></a>

### 训练系统

训练执行、并行通信、显存管理与配置／代码联合优化；训练优化代理的权重另按其 Infra 目标归类。

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.11558v1)] [[代码](https://github.com/TokenRhythm/InfraRSI)] [[详注](docs/catalog.md#infrarsi)]<br>
  [`经验记忆`](docs/mechanisms.md#memory) [`搜索进化`](docs/mechanisms.md#search) [`模型引导`](docs/mechanisms.md#model-guidance) — 用执行时间、OOM 和验证结果修正先验及性能/内存模型，沉淀跨硬件经验指导后续搜索。

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. *技术项目 · 2026-10*. [[代码](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[博客](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[技术说明](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[详注](docs/catalog.md#researchboost-agent)]<br>
  [`搜索进化`](docs/mechanisms.md#search) [`评测反馈`](docs/mechanisms.md#evaluation) — 从当前最佳实现继续剖析和修改热点，以冻结裁判筛选并保留候选，将成败、测量和日志用于后续优化。

**其他分类中的相关应用：** [AlphaEvolve · Infra](docs/catalog.md#alphaevolve)

<a id="scheduling"></a>

### 资源调度

数据中心作业调度、放置与计算资源分配；优化代理自身的搜索预算不等于集群资源调度。

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[论文](https://arxiv.org/abs/2506.13131v1)] [[博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[详注](docs/catalog.md#alphaevolve)]<br>
  [`搜索进化`](docs/mechanisms.md#search) — 候选代码经自动评价进入程序库，再作为后续进化的父代；这里只收录论文中的基础设施应用。

<a id="evaluation"></a>

## 评测与分析

直接研究或支撑 Infra 改进闭环的评测、诊断与集成资源；它们自身不一定会学习或进化。

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.24395v2)] [[项目](https://rsibench-infra.github.io/)] [[详注](docs/catalog.md#rsibench-infra)]<br>
  [`评测反馈`](docs/mechanisms.md#evaluation) — 让代理改动引擎、算子和指令层，以独立部署、质量约束和端到端计时评价基础设施改进。

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. *ICML 2026 · 2026-05*. [[论文](https://arxiv.org/abs/2605.26720v1)] [[代码](https://github.com/yuxuan-z19/cudanalyst)] [[详注](docs/catalog.md#cudanalyst)]<br>
  [`评测反馈`](docs/mechanisms.md#evaluation) — 冻结算子状态，对调试器、分析器和 profiler 反馈作受控干预，分析它们如何改变下一步计划。

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2607.20468v1)] [[代码](https://github.com/aisa-group/InferenceBench)] [[详注](docs/catalog.md#inferencebench)]<br>
  [`评测反馈`](docs/mechanisms.md#evaluation) — 给代理固定时间预算优化 Prefill、Decode、并发或综合目标，保留执行轨迹并检查质量与完整性。

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[论文](https://arxiv.org/abs/2601.00227v1)] [[代码](https://github.com/flashinfer-ai/flashinfer-bench)] [[详注](docs/catalog.md#flashinfer-bench)]<br>
  [`评测反馈`](docs/mechanisms.md#evaluation) — 统一工作负载、候选实现和评测记录，并将已选算子替换回推理引擎，连接生成、评价与部署。
<!-- END CATALOG -->

<a id="contributing"></a>

## 贡献

欢迎推荐符合主题的工作、修正事实或补充证据，可通过资源 issue 或按[贡献指南](CONTRIBUTING.md)提交。无论文的项目也可收录，需提供公开代码、技术博客和可核查的行业或社区可见度。

机制说明与来源定位：[中文](docs/catalog.md) · [English](docs/catalog.en.md)。原始文献：[BibTeX](references.bib)。

原创整理与脚本采用 [MIT 许可](LICENSE)，所链接工作保留各自的许可。
