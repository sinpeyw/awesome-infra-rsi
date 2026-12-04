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

收录面向 **AI 基础设施递归自改进**的论文、项目与评测，涵盖内核优化、编译优化、推理系统、训练系统和资源调度。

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

<!-- BEGIN UPDATED -->
更新于 2026-12-04
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## 目录

- [论文与项目](#resources)
  - [内核优化](#kernels)
  - [编译优化](#compilers)
  - [推理系统](#inference)
  - [训练系统](#training)
  - [资源调度](#scheduling)
- [机制索引](docs/mechanisms.md)
  - [经验记忆](docs/mechanisms.md#memory)
  - [搜索进化](docs/mechanisms.md#search)
  - [模型引导](docs/mechanisms.md#model-guidance)
  - [Harness 进化](docs/mechanisms.md#harness)
  - [参数学习](docs/mechanisms.md#parameter-learning)
  - [评测反馈](docs/mechanisms.md#evaluation)
- [评测与分析](#evaluation)
- [分类与收录标准](docs/taxonomy.md)
- [贡献](#contributing)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

## 论文与项目

<a id="kernels"></a>

### 内核优化

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.19230v2)] [[产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[详注](docs/catalog.md#compoundingkernel)]<br>
  `搜索进化` — 保留正确实现与谱系，据此选择父代并继续探索。

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04998v1)] [[代码](https://github.com/OpenBMB/ForgeKernel)] [[详注](docs/catalog.md#forgekernel)]<br>
  `搜索进化` `经验记忆` — 从已验证算子继续进化，并积累经验证的硬件优化知识。

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.03517v1)] [[产物](https://github.com/Snowflake-AI-Research/flash-cuda)] [[详注](docs/catalog.md#kernelseek)]<br>
  `搜索进化` — 从实现谱系提出待验证的优化问题，驱动并行内核进化。

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04104v1)] [[代码](https://github.com/ucb-bar/ModelBlaster)] [[详注](docs/catalog.md#modelblaster)]<br>
  `经验记忆` — 积累并复用性能知识，指导跨后端内核与整模型优化。

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.18083v1)] [[代码](https://github.com/areal-project/AReaL-RSI)] [[详注](docs/catalog.md#areal-rsi-kernels)]<br>
  `Harness 进化` `经验记忆` — 在 GPU 算子实验中跨轮修订研究角色、知识与技能。

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.27588v1)] [[详注](docs/catalog.md#ascendevolve)]<br>
  `搜索进化` `经验记忆` — 结合硬件知识与执行经验，推进两阶段 NPU 算子进化。

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.31034v1)] [[项目](https://gitcode.com/cann/cannbot-skills)] [[产物](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[详注](docs/catalog.md#cannbot-cake)]<br>
  `经验记忆` `Harness 进化` — 将运行经验写入 CAKE Book，经 CI 与人工审阅更新路由和技能。

- **EAT — Evolving Agent Teams**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.36848v1)] [[代码](https://github.com/caoshiyi/EAT)] [[详注](docs/catalog.md#evolving-agent-teams)]<br>
  `Harness 进化` `经验记忆` — 根据算子优化结果调整团队分工，并向后续团队传递经验与实现。

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.38329v1)] [[产物](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[详注](docs/catalog.md#rngd-kernel-loop)]<br>
  `经验记忆` `搜索进化` — 从编译、微基准与文档核验积累新硬件知识，并保留有效搜索分支。

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.35140v1)] [[代码](https://github.com/areal-project/AReaL-TIK)] [[详注](docs/catalog.md#areal-tik)]<br>
  `搜索进化` — 复用实现谱系与验证证据，联合优化数值一致的 rollout 与更新算子。

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.33074v2)] [[代码](https://github.com/kcxain/KernelZero)] [[详注](docs/catalog.md#kernelzero)]<br>
  `参数学习` `优化代理训练` — 交替训练任务提议者与内核编码者，让课程随编码能力共同演进。

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.35568v1)] [[详注](docs/catalog.md#sage)]<br>
  `经验记忆` — 按经验采用情况与执行收益更新检索效用，维护有容量限制的技能记忆。

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.25570v1)] [[详注](docs/catalog.md#kope)]<br>
  `经验记忆` — 将执行经验组织为图，在上下文预算内检索后续优化所需的信息。

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. *arXiv · 2026-07*. [[论文](https://arxiv.org/abs/2607.26661v3)] [[详注](docs/catalog.md#agenticcann)]<br>
  `搜索进化` — 以编译、精度与性能反馈，驱动 Ascend C 算法和实现变异。

- **Atrex-Kernel-Agent (AKA) — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. *arXiv · 2026-07*. [[论文](https://arxiv.org/abs/2607.14541v1)] [[代码](https://github.com/alibaba/atrex-kernel-agent)] [[项目](https://github.com/alibaba/atrex-bench)] [[详注](docs/catalog.md#atrex-aka)]<br>
  `搜索进化` `经验记忆` — 积累诊断与验收记忆，停滞时保留基线并有选择地重启搜索。

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.16497v3)] [[代码](https://github.com/GAIR-NLP/daVinci-kernel)] [[详注](docs/catalog.md#davinci-kernel)]<br>
  `参数学习` `经验记忆` `优化代理训练` — 将验证轨迹转化为技能，同时训练技能选择、生成与总结代理。

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2607.20501v1)] [[详注](docs/catalog.md#mkevolve)]<br>
  `搜索进化` — 复用已验证子程序，通过束搜索探索拆分、重组与融合。

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *项目 · 2026-05*. [[代码](https://github.com/TongmingLAIC/AKO4X)] [[技术说明](https://tongminglaic.github.io/AKO/)] [[项目](https://github.com/TongmingLAIC/AKO4ALL)] [[详注](docs/catalog.md#ako4x)]<br>
  `搜索进化` `Harness 进化` — 跨轮继承已验收候选，并可选择启用 Harness 协同进化。

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.29734v2)] [[详注](docs/catalog.md#htam)]<br>
  `经验记忆` — 用执行反馈更新层级经验图，联合管理全局方向与局部策略。

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.30359v2)] [[详注](docs/catalog.md#kernel-foundry-experts)]<br>
  `搜索进化` `经验记忆` — 结合多岛进化与诊断经验检索，改进后续算子候选。

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.21331v1)] [[代码](https://github.com/RightNow-AI/autokernel)] [[详注](docs/catalog.md#autokernel)]<br>
  `搜索进化` — 按整模型热点分配优化预算，在验证与回退之间持续改进内核。

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[论文](https://arxiv.org/abs/2603.24517v2)] [[详注](docs/catalog.md#avo)]<br>
  `搜索进化` — 沿实现谱系变异与验证算子，在搜索停滞时调整探索方向。

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10846v1)] [[项目](https://evokernel.zhuo.li/)] [[详注](docs/catalog.md#evokernel)]<br>
  `经验记忆` — 按起草与提速阶段学习检索价值，在算子任务间复用经验。

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.28342v2)] [[产物](https://github.com/sgl-project/sglang/pull/20778)] [[详注](docs/catalog.md#kernel-smith)]<br>
  `搜索进化` — 以质量—多样性档案保存候选，用编译与性能反馈推进后续搜索。

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *项目 · 博客 2026-03*. [[代码](https://github.com/meta-pytorch/KernelAgent)] [[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[详注](docs/catalog.md#kernelagent)]<br>
  `经验记忆` — 共享硬件诊断与失败反思，指导后续算子优化。

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10085v2)] [[代码](https://github.com/0satan0/KernelMem)] [[详注](docs/catalog.md#kernelclaw)]<br>
  `经验记忆` — 从任务内修复与优化轨迹更新记忆，减少重复失败。

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.12440v2)] [[代码](https://github.com/isl-org/kernelfoundry)] [[详注](docs/catalog.md#kernelfoundry-isl)]<br>
  `搜索进化` `Harness 进化` — 联合演化 MAP-Elites 候选档案与生成代理的提示组件。

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.19128v2)] [[代码](https://github.com/caoshiyi/K-Search)] [[详注](docs/catalog.md#k-search)]<br>
  `模型引导` `搜索进化` — 根据执行反馈更新搜索优先级，协调算法规划与局部内核改写。

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.14293v1)] [[代码](https://github.com/NVlabs/KernelBlaster)] [[详注](docs/catalog.md#kernelblaster)]<br>
  `经验记忆` — 持续更新 CUDA 性能知识库，将优化经验迁移到后续任务与硬件。

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[论文](https://arxiv.org/abs/2512.23236v4)] [[博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[详注](docs/catalog.md#kernelevolve)]<br>
  `经验记忆` `搜索进化` — 保留搜索状态与诊断报告，结合技能积累推进异构算子优化。

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[论文](https://arxiv.org/abs/2511.15915v2)] [[代码](https://github.com/zhang677/AccelOpt)] [[项目](https://ppl.stanford.edu/accelopt.html)] [[详注](docs/catalog.md#accelopt)]<br>
  `经验记忆` — 从慢快算子对提炼优化策略，供后续任务检索复用。

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. *arXiv · 2025-10*. [[论文](https://arxiv.org/abs/2510.03760v1)] [[详注](docs/catalog.md#evoengineer)]<br>
  `搜索进化` — 用实测性能维护候选种群，分层选择分支继续变异。

- **AI CUDA Engineer — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. *arXiv · 2025-09*. [[论文](https://arxiv.org/abs/2509.14279v1)] [[博客](https://sakana.ai/ai-cuda-engineer/)] [[项目](https://github.com/SakanaAI/robust-kbench)] [[产物](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[详注](docs/catalog.md#ai-cuda-engineer)]<br>
  `搜索进化` — 从已评价档案选择与组合父代，继续搜索正确且更快的 CUDA 实现。

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *arXiv · 2025-09*. [[论文](https://arxiv.org/abs/2509.14265v1)] [[代码](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[详注](docs/catalog.md#eok)]<br>
  `搜索进化` — 从历史库优化提炼先验，共同演化优化思路与 RISC-V 算子代码。

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *ICLR 2026 (Oral) · 2025-07*. [[论文](https://arxiv.org/abs/2507.19457v2)] [[项目](https://github.com/gepa-ai/gepa)] [[产物](https://github.com/gepa-ai/gepa-artifact)] [[详注](docs/catalog.md#gepa-kernels)]<br>
  `Harness 进化` — 用内核编译与执行反馈，进化代码生成代理的提示。

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[论文](https://arxiv.org/abs/2506.13131v1)] [[博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[详注](docs/catalog.md#alphaevolve)]<br>
  `搜索进化` — 通过程序进化改进 GEMM 分块策略、Attention 代码与集群调度。

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. *项目 · 博客 2025-06*. [[代码](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[博客](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[项目](https://github.com/algorithmicsuperintelligence/openevolve)] [[详注](docs/catalog.md#openevolve-metal)]<br>
  `搜索进化` — 用数值与性能反馈维护候选档案，进化 Metal 注意力实现。

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[论文](https://arxiv.org/abs/2502.02534v2)] [[代码](https://github.com/zhang677/PCL-lite)] [[博客](https://zhang677.github.io/blog_md/aspl.html)] [[详注](docs/catalog.md#aspl-agent)]<br>
  `经验记忆` — 筛选已验证的算子实现作为示例，继续解决未完成与新增任务。

**相关应用：** [InfraRSI](docs/catalog.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.md#researchboost-agent) · [Hyperloom](docs/catalog.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.md#cake-compiler) · [Arbor](docs/catalog.md#arbor) · [GEAK v4](docs/catalog.md#geak) · [kern](docs/catalog.md#kern)

<a id="compilers"></a>

### 编译优化

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.12629v1)] [[产物](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[详注](docs/catalog.md#cake-compiler)]<br>
  `搜索进化` `Harness 进化` — 让 IR、编译支持与验证规则随内核需求和失败反馈共同演进。

<a id="systems"></a><a id="inference"></a>

### 推理系统

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *arXiv · 2026-12*. [[论文](https://arxiv.org/abs/2612.05815v1)] [[代码](https://github.com/open-agent-infra/RSInfer)] [[详注](docs/catalog.md#rsinfer)]<br>
  `搜索进化` `评测反馈` — 通过事务化更新、回退与冷启动复验，支持代理持续改进推理引擎。

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.04646v1)] [[项目](https://github.com/nehzux/SEIS)] [[产物](https://github.com/smth-fun/self-evolving-inference-system)] [[详注](docs/catalog.md#seis)]<br>
  `搜索进化` `经验记忆` — 跨会话继承已验收引擎与实验记录，持续优化完整推理系统。

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *项目 · 博客 2026-09*. [[代码](https://github.com/AMD-AGI/Hyperloom)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[详注](docs/catalog.md#hyperloom)]<br>
  `经验记忆` `搜索进化` — 跨会话复用并更新推理服务的配置、补丁与实验配方。

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.12563v2)] [[详注](docs/catalog.md#arbor)]<br>
  `经验记忆` `搜索进化` — 将系统优化结果写回搜索树与知识账本，比较不同搜索策略。

- **GEAK v4**. *项目*. [[代码](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[详注](docs/catalog.md#geak)]<br>
  `经验记忆` `搜索进化` — 按整模型实测结果优化服务热点，并复用验收后的工作流经验。

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *项目*. [[代码](https://github.com/InferMatrixLab/InferRSI)] [[技术说明](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[详注](docs/catalog.md#inferrsi)]<br>
  `经验记忆` `搜索进化` — 在固定质量协议下优化引擎，将审阅后的发现用于后续运行。

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *项目*. [[代码](https://github.com/pegainfer-project/kern)] [[技术说明](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[详注](docs/catalog.md#kern)]<br>
  `搜索进化` `Harness 进化` — 在真实服务负载下演进 Manifest 与算子，并修订优化流程。

**相关应用：** [ModelBlaster](docs/catalog.md#modelblaster)

<a id="training"></a>

### 训练系统

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.11558v1)] [[代码](https://github.com/TokenRhythm/InfraRSI)] [[详注](docs/catalog.md#infrarsi)]<br>
  `经验记忆` `搜索进化` `模型引导` — 联合搜索训练配置与代码，用在线性能模型和跨硬件经验指导迭代。

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. *项目 · 2026-10*. [[代码](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[博客](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[技术说明](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[详注](docs/catalog.md#researchboost-agent)]<br>
  `搜索进化` `评测反馈` — 从最佳训练实现继续剖析与优化，以冻结裁判筛选后续改进。

<a id="scheduling"></a>

### 资源调度

**相关应用：** [AlphaEvolve · Infra](docs/catalog.md#alphaevolve)

<a id="evaluation"></a>

## 评测与分析

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.24395v2)] [[项目](https://rsibench-infra.github.io/)] [[详注](docs/catalog.md#rsibench-infra)]<br>
  `评测反馈` — 通过独立部署与端到端验收，评价代理对训练和推理软件栈的改进。

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. *ICML 2026 · 2026-05*. [[论文](https://arxiv.org/abs/2605.26720v1)] [[代码](https://github.com/yuxuan-z19/cudanalyst)] [[详注](docs/catalog.md#cudanalyst)]<br>
  `评测反馈` — 控制工具反馈输入，分析其对内核优化规划的影响。

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2607.20468v1)] [[代码](https://github.com/aisa-group/InferenceBench)] [[详注](docs/catalog.md#inferencebench)]<br>
  `评测反馈` — 在固定预算与质量约束下，评价代理对实际推理服务的优化能力。

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[论文](https://arxiv.org/abs/2601.00227v1)] [[代码](https://github.com/flashinfer-ai/flashinfer-bench)] [[详注](docs/catalog.md#flashinfer-bench)]<br>
  `评测反馈` — 以真实服务轨迹连接内核生成、评测与引擎集成。
<!-- END CATALOG -->

<a id="contributing"></a>

## 贡献

欢迎补充或修正条目，提交方式见[贡献指南](CONTRIBUTING.md)。
