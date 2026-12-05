<h1 align="center">RSI for Infra：精选论文、项目与评测</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-compact-dark.svg">
      <source media="(max-width: 640px)" srcset="assets/infra-rsi-map-compact.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="代理优化内核、编译器、推理系统、训练系统与资源调度。基准评测的反馈更新保留状态，供后续迭代复用。">
    </picture>
  </a>
</p>

本仓库汇总 **AI 基础设施递归自改进（RSI）** 相关论文、项目与评测基准，覆盖内核优化、编译优化、推理系统、训练系统和资源调度。关注经验驱动的优化器学习、改进流程演化、计算栈反哺，以及专用的闭环支撑系统。

<!-- BEGIN UPDATED -->
更新于 2026-12-05
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## 目录

- [内核优化](#kernels)
- [编译优化](#compilers)
- [推理系统](#inference)
- [训练系统](#training)
- [资源调度](#scheduling)
- [评测基准](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

<a id="kernels"></a>

## 内核优化

- **CompoundingKernel: Self-Improving from Zero to First**. *Amazon · arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.19230v2)] [[产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[详注](docs/catalog.md#compoundingkernel)]<br>
  `搜索进化` `经验记忆` `Harness 进化` — 在保留内核谱系的搜索外，设置由负责人和辅助代理修复 Harness 的慢速循环。修改经人工批准后在热重启时生效，沿用已有搜索状态。一次修复使每小时评测数量提高至原来的 3.6 倍。

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *Tsinghua / ModelBest · arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04998v1)] [[代码](https://github.com/OpenBMB/ForgeKernel)] [[详注](docs/catalog.md#forgekernel)]<br>
  `搜索进化` `经验记忆` — 将已验证的 Attention、MoE 算子晋级为后续代际的参考，同时独立核验并积累硬件优化知识。结合运行内架构重规划与跨运行参考复用，让实现和优化经验共同演进。

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *NVIDIA / UC Berkeley · arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04104v1)] [[代码](https://github.com/ucb-bar/ModelBlaster)] [[详注](docs/catalog.md#modelblaster)]<br>
  `经验记忆` — 通过 Actor–Critic 文本反馈，将性能状态、代码变换和实测结果写入长期知识库。经验被复用于内核、子图与整模型优化，并在 CUDA、OpenCL 和 RVV 后端研究跨目标迁移。

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *Ant Group / ZJU · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.18083v1)] [[代码](https://github.com/areal-project/AReaL-RSI)] [[详注](docs/catalog.md#areal-rsi-kernels)]<br>
  `Harness 进化` `经验记忆` — 由领导代理协调算子研究，条件化共享记忆保留发现的来源与适用范围。研究轮次之间依据证据审阅并修订角色、知识和技能，在七个 KernelBench 任务上比较并行协作方式。

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *SLAI · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.27588v1)] [[详注](docs/catalog.md#ascendevolve)]<br>
  `搜索进化` `经验记忆` — 将经版本核验的平台证据与任务内实测经验结合，用于 Ascend C 搜索。每次尝试记录硬件机制在具体上下文中的表现，供后续证据筛选、修复与重组使用，并在 53 个算子上开展评价。

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *Huawei · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.31034v1)] [[项目](https://gitcode.com/cann/cannbot-skills)] [[产物](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[详注](docs/catalog.md#cannbot-cake)]<br>
  `经验记忆` `Harness 进化` — 结合自适应 DSL 路由与分开的 Ascend 算子生成、进化模式。带版本的执行经验写入 CAKE Book，持续代理依据 CI 证据提出路由、技能和修复更新，经人工审阅后供后续运行复用。

- **EAT — Evolving Agent Teams**. *UC Berkeley · [NeurIPS ’26](https://neurips.cc/virtual/2026/poster/153181) · 2026-10*. [[论文](https://arxiv.org/abs/2610.36848v1)] [[代码](https://github.com/caoshiyi/EAT)] [[详注](docs/catalog.md#evolving-agent-teams)]<br>
  `Harness 进化` `经验记忆` — 监督代理诊断算子搜索的停滞原因，重组团队角色、协作方式与知识组织。持久化学习文档、进化历史和算子产物将此前发现传给新团队，支撑突破局部最优的后续探索。

- **Organon : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery**. *Huawei · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.33046v1)] [[代码](https://github.com/cheikh025/Organon)] [[详注](docs/catalog.md#organon)]<br>
  `经验记忆` `搜索进化` `Harness 进化` — 在内核搜索进行时修改代理自身的选择、变异、诊断和协作组件，热替换组件时保留候选种群、谱系与执行历史。四项 KernelBench 实验和修订轨迹展示这种任务内流程自改进。

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *Fluidstack · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.38329v1)] [[产物](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[详注](docs/catalog.md#rngd-kernel-loop)]<br>
  `经验记忆` `搜索进化` — 通过文档核验、微基准和编译错误建立 RNGD NPU 的 Rust DSL 知识。Design Tree 保留整算子设计分支与已验收改动，在持续 12 天的三个 Gemma 解码算子案例中，用反复实机比较指导优化。

- **Skill∞: Recursive Self-Improvement for Agent Skill Optimization**. *NUS / CityU · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.35434v1)] [[产物](https://github.com/taowangcheng/Skill-Infinity)] [[详注](docs/catalog.md#skill-infinity)]<br>
  `经验记忆` `Harness 进化` — 把内核优化过程写成可更新技能，并让同一代理用该过程改进任务技能与元技能。执行轨迹、独立评审和自主预算分配共同驱动修订，再将改进的元技能复用于后续优化。

- **Dream-RSI: Recursive Self-Improvement through Evolving Worlds**. *Google / UMD · arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.14858v2)] [[代码](https://github.com/google-research/dream-rsi)] [[详注](docs/catalog.md#dream-rsi)]<br>
  `经验记忆` `搜索进化` `Harness 进化` — 把内核搜索留下的发现树作为可复用回放环境，在低成本历史回放中改进分支、并行度和停止策略，再部署到真实搜索。四项 KernelBench 实验分别比较内核性能与搜索所需生成次数。

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *ICT CAS / UCAS · arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.33074v2)] [[代码](https://github.com/kcxain/KernelZero)] [[详注](docs/catalog.md#kernelzero)]<br>
  `参数学习` `优化代理训练` — 交替训练生成 Torch 模块的 Proposer 与生成 CUDA/Triton 算子的 Coder，依据编码者当前的薄弱环节提出新任务。正确性感知 GRPO 在正确性可靠后引入性能优化，形成随能力变化的训练课程。

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *Fudan / Huawei · arXiv · 2026-09*. [[论文](https://arxiv.org/abs/2609.35568v1)] [[详注](docs/catalog.md#sage)]<br>
  `经验记忆` — 按检索经验是否被实际采用及其执行收益分配记忆效用。将跨算子反复有效的规则抽象进有容量限制的常驻记忆，减少重复检索，为低样本 NPU 算子合成持续提供指导。

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *CityU / Huawei · arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.25570v1)] [[详注](docs/catalog.md#kope)]<br>
  `经验记忆` — 将决策、执行结果和分支经验组织成图，在固定上下文预算下检索，指导后续优化步骤与任务。跨硬件实验表明，经验迁移可能扩大任务覆盖，却降低目标平台上的性能。

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *SII / SJTU · arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.16497v3)] [[代码](https://github.com/GAIR-NLP/daVinci-kernel)] [[详注](docs/catalog.md#davinci-kernel)]<br>
  `参数学习` `经验记忆` `优化代理训练` — 联合训练共享骨干的技能选择、CUDA/Triton 生成和总结代理。成功轨迹只有在执行验证可重复提速后才转为可复用技能，使模型能力与动态优化技能库共同演进。

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *TLAIC · 项目 · 2026-05*. [[代码](https://github.com/TongmingLAIC/AKO4X)] [[技术说明](https://tongminglaic.github.io/AKO/)] [[项目](https://github.com/TongmingLAIC/AKO4ALL)] [[详注](docs/catalog.md#ako4x)]<br>
  `搜索进化` `Harness 进化` `支撑平台` — 为持续的单内核优化提供隔离轮次，新子代理读取累积档案。可选的证据门控模式允许代理提出知识、模板与工具修订，经主控审核后在后续轮次启用。

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *ZGC Academy / CAS · [EMNLP ’26](https://aclanthology.org/2026.emnlp-main.531/) · 2026-05*. [[论文](https://arxiv.org/abs/2605.29734v2)] [[详注](docs/catalog.md#htam)]<br>
  `经验记忆` — 用两层经验图连接全局优化方向、局部具体策略与算子状态转移。执行反馈更新图中的节点和边，结合当前状态与优化历史，从粗到细选择动作并指导 CUDA 代码改写。

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *CUHK / Huawei · arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.30359v2)] [[详注](docs/catalog.md#kernel-foundry-experts)]<br>
  `搜索进化` `经验记忆` — 将专家引导的检索、诊断与多岛算子进化结合。集中经验库保存可复用优化知识，供后续候选检索，并通过结构化执行反馈和作弊检查，引导搜索获得有效的内核级改进。

- **SkillEvolver: Skill Learning as a Meta-Skill**. *BJTU / Tsinghua · arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2605.10500v1)] [[代码](https://github.com/THU-AICosmos/skillevolver)] [[详注](docs/catalog.md#skillevolver)]<br>
  `经验记忆` `Harness 进化` — 让领域技能经历编写、部署和反馈修订，用真正使用技能的代理轨迹找出缺失知识与错误指导。新代理审计检查过拟合和技能未加载，内核实验以正确性加权速度衡量改进。

- **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants**. *CausalFlow / HKUST · [SOSP ’26](https://doi.org/10.1145/3830418.3843902) · 2026-04*. [[论文](https://arxiv.org/abs/2604.18616v2)] [[详注](docs/catalog.md#ave)]<br>
  `搜索进化` `Harness 进化` `经验记忆` `评测反馈` — 将数据流不变量与可更新的规划提示词结合。每轮根据实测结果生成文本批评并修改下一轮提示词，静态检查约束语义错误。消融实验检验提示词自适应对内核优化的贡献。

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *SJTU · [ICML ’26](https://proceedings.mlr.press/v306/zheng26h.html) · 2026-03*. [[论文](https://arxiv.org/abs/2603.10846v1)] [[项目](https://evokernel.zhuo.li/)] [[详注](docs/catalog.md#evokernel)]<br>
  `经验记忆` — 为冷启动起草和性能优化阶段分别学习记忆检索价值，用执行反馈更新 Q 值。经验在 Ascend C 算子任务间共享，使后续生成能够选择适合当前阶段的示例与策略。

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *Meta · 项目 · 博客 2026-03*. [[代码](https://github.com/meta-pytorch/KernelAgent)] [[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[详注](docs/catalog.md#kernelagent)]<br>
  `经验记忆` — 通过硬件剖析和多代理协作优化 Triton 算子，将改动效果、性能诊断与失败原因写成结构化反思。任务内跨轮共享这些记录，供后续代理调整优化方向。

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *Intel · [ICML ’26](https://proceedings.mlr.press/v306/wiedemann26a.html) · 2026-03*. [[论文](https://arxiv.org/abs/2603.12440v2)] [[代码](https://github.com/isl-org/kernelfoundry)] [[详注](docs/catalog.md#kernelfoundry-isl)]<br>
  `搜索进化` `Harness 进化` — 用算子行为维度构建 MAP-Elites 档案，从搜索轨迹协同演化生成提示，并按输入与硬件调节模板参数。在 Intel SYCL 和 NVIDIA CUDA 上评价，结合多样性保留与参数调优维持探索。

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *UC Berkeley · arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.19128v2)] [[代码](https://github.com/caoshiyi/K-Search)] [[详注](docs/catalog.md#k-search)]<br>
  `模型引导` `搜索进化` — 根据内核执行结果校准任务内的内在世界模型，修订后续规划使用的判断与前沿优先级。通过分离算法计划和局部实现，在复杂 GQA、MLA 与 MoE 内核上支持非单调的结构探索。

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *NVIDIA / UC Berkeley · arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.14293v1)] [[代码](https://github.com/NVlabs/KernelBlaster)] [[详注](docs/catalog.md#kernelblaster)]<br>
  `经验记忆` — 将 CUDA 性能状态、代码变换和实测结果积累到长期知识库，供后续任务检索。代理据此在上下文中调整优化策略，研究经验在不同算子与 GPU 代际之间的复用。

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *Meta · [ISCA ’26](https://ieeexplore.ieee.org/abstract/document/11617429) · 2025-12*. [[论文](https://arxiv.org/abs/2512.23236v4)] [[博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[详注](docs/catalog.md#kernelevolve)]<br>
  `经验记忆` `搜索进化` — 面向异构加速器上的推荐模型训练与推理算子，保留搜索节点和诊断报告指导后续探索。官方工作流将成功策略写回技能库，供后续会话复用，并在生产推荐模型中验证优化。

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *Stanford / AWS · [MLSys ’26](https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html) · 2025-11*. [[论文](https://arxiv.org/abs/2511.15915v2)] [[代码](https://github.com/zhang677/AccelOpt)] [[项目](https://ppl.stanford.edu/accelopt.html)] [[详注](docs/catalog.md#accelopt)]<br>
  `经验记忆` — 从实测的慢快算子对中提炼可复用优化策略，写入长期记忆，供后续任务检索并指导候选生成。以 AWS Trainium 上的 NKIBench 研究跨任务经验累积的作用。

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *CityU · arXiv · 2025-09*. [[论文](https://arxiv.org/abs/2509.14265v1)] [[代码](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[详注](docs/catalog.md#eok)]<br>
  `搜索进化` — 从算子库开发历史提炼可复用优化思路，再用性能反馈共同筛选、变异思路与 RISC-V 代码种群。结合检索到的 RISC-V 背景指导并行探索，面向参考实现稀缺的平台开展优化。

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *UC Berkeley / Stanford · [ICLR ’26](https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html) · 2025-07*. [[论文](https://arxiv.org/abs/2507.19457v2)] [[项目](https://github.com/gepa-ai/gepa)] [[产物](https://github.com/gepa-ai/gepa-artifact)] [[详注](docs/catalog.md#gepa-kernels)]<br>
  `Harness 进化` — 利用编译与执行反馈反思、选择并组合高价值提示，更新内核生成代理的指令。论文的内核实验面向 AMD NPU 向量利用率与 NVIDIA CUDA 性能开展提示搜索。

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *Google DeepMind · arXiv · 2025-06*. [[论文](https://arxiv.org/abs/2506.13131v1)] [[博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[详注](docs/catalog.md#alphaevolve)]<br>
  `搜索进化` — 将程序进化搜索用于 Gemini 训练内核、注意力 IR 与 Borg 调度。论文报告训练内核改进进入代理底层模型的训练计算栈，提供了计算栈反哺的实际应用与部署证据。

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *Stanford · [ICML ’25](https://proceedings.mlr.press/v267/zhang25at.html) · 2025-02*. [[论文](https://arxiv.org/abs/2502.02534v2)] [[代码](https://github.com/zhang677/PCL-lite)] [[博客](https://zhang677.github.io/blog_md/aspl.html)] [[详注](docs/catalog.md#aspl-agent)]<br>
  `经验记忆` — 面向架构专用机器学习算子库，用功能正确性筛选可复用实现，再去重、分层组织为示例。后续未解决或新增任务读取这些示例，逐轮积累成功经验。

**相关应用：** [HyperInfraRSI](docs/catalog.md#hyperinfrarsi) · [ARSI · Infra](docs/catalog.md#arsi-infra) · [InfraRSI](docs/catalog.md#infrarsi) · [Hyperloom](docs/catalog.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.md#cake-compiler) · [Arbor](docs/catalog.md#arbor) · [GEAK v4](docs/catalog.md#geak) · [kern](docs/catalog.md#kern)

<a id="compilers"></a>

## 编译优化

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *NVIDIA / CMU · arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.12629v1)] [[产物](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[详注](docs/catalog.md#cake-compiler)]<br>
  `搜索进化` `Harness 进化` — 协同演化 GPU 算子、有类型 IR、编译支持与静态验证规则。新算子移植暴露缺失抽象或编译失败，推动编译器改动，经算子集回归检查后再支撑后续内核搜索。

<a id="systems"></a><a id="inference"></a>

## 推理系统

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *HKUST / Alibaba · arXiv · 2026-12*. [[论文](https://arxiv.org/abs/2612.05815v1)] [[代码](https://github.com/open-agent-infra/RSInfer)] [[详注](docs/catalog.md#rsinfer)]<br>
  `搜索进化` `评测反馈` `支撑平台` — 分离可变服务逻辑与持久 GPU 状态，支撑代理反复修改运行中的推理栈。事务式多 Rank 更新、回滚与冷启动复验降低迭代开销，已接受的引擎版本用于后续优化活动。

- **ARSI: Infra Optimization**. *ARSI-LAB · 项目 · 2026-11*. [[代码](https://github.com/ARSI-LAB/ARSI)] [[技术说明](https://github.com/ARSI-LAB/ARSI/blob/25905ecc6af69b17549a7cf0f6956fc380d621fd/README.md#experiment-results)] [[详注](docs/catalog.md#arsi-infra)]<br>
  `经验记忆` `搜索进化` `Harness 进化` `支撑平台` — 以版本化 Memory 和 Reflection 支撑 vLLM 参数搜索与 Triton-Ascend 算子优化。运行证据可用于修订提案提示词与插件资源，由后续调用启用并复用。

- **SEIS: Self-Evolving Inference Systems**. *UChicago · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.04646v1)] [[项目](https://github.com/nehzux/SEIS)] [[产物](https://github.com/smth-fun/self-evolving-inference-system)] [[详注](docs/catalog.md#seis)]<br>
  `搜索进化` `经验记忆` `支撑平台` — 为整推理引擎优化提供数值与下游质量验收。新会话继承已接受的 mini-sglang 代码、进展报告与评价，并通过继承式会话和独立尝试的比较，检验继续已有工作的价值。

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *AMD · 项目 · 博客 2026-09*. [[代码](https://github.com/AMD-AGI/Hyperloom)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[详注](docs/catalog.md#hyperloom)]<br>
  `经验记忆` `搜索进化` — 跨会话重放已验证的 AMD 推理服务配方，回写配置、补丁、测量和失败经验。通过端到端验收与不同运行条件下的复测检查配方效果，供后续会话继续优化。

- **LLM4LLM: Bridging Kernel Benchmarks and Real Deployment via Closed-Loop Agentic Optimization**. *Xidian / ZGC Academy · [EMNLP ’26](https://aclanthology.org/2026.emnlp-main.859/) · 2026-08*. [[论文](https://arxiv.org/abs/2608.21836v1)] [[代码](https://github.com/hzeng2000/LLM4LLM)] [[详注](docs/catalog.md#llm4llm)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 从实际推理脚本提取带阶段约束的热点任务，通过经验摘要和上下文重启继续搜索。候选内核必须插回模型，检查真实路径是否触发，并以模型内正确性与端到端时延决定是否接受。

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *AMD · arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.12563v2)] [[详注](docs/catalog.md#arbor)]<br>
  `经验记忆` `搜索进化` — 将配置、框架和内核改动及其失败记录写入优化树与知识账本，据累计证据调整后续搜索顺序。固定代理、工具和评测条件，比较搜索策略如何影响探索路径与系统优化。

- **GEAK v4**. *AMD · 项目*. [[代码](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[详注](docs/catalog.md#geak)]<br>
  `经验记忆` `搜索进化` — 先剖析整模型服务并按端到端吞吐影响排序瓶颈，再调用内核优化。验收后的运行结果更新工作流记忆、洞察和经验卡片，供后续轮次与后续运行检索并继续改进。

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *InferMatrixLab · 项目*. [[代码](https://github.com/InferMatrixLab/InferRSI)] [[技术说明](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[详注](docs/catalog.md#inferrsi)]<br>
  `经验记忆` `搜索进化` `支撑平台` — 提供冻结质量与性能协议、知识审核晋级及全新进程复验的推理优化流程。代理在后续运行中复用已接受改动与带来源的经验，并通过知识库开启和关闭的配对流程研究其作用。

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *PegaInfer · 项目*. [[代码](https://github.com/pegainfer-project/kern)] [[技术说明](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[详注](docs/catalog.md#kern)]<br>
  `搜索进化` `Harness 进化` `支撑平台` — 以可验证的 Manifest 暴露推理执行与内核分派，支撑多轮代理式服务优化。已接受实现和实测结果通过修订后的优化简报与回归门槛进入后续轮次，并分别评价前向执行与端到端服务。

**相关应用：** [ModelBlaster](docs/catalog.md#modelblaster)

<a id="training"></a>

## 训练系统

- **HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training**. *PCL / Huawei · arXiv · 2026-12*. [[论文](https://arxiv.org/abs/2612.05885v1)] [[详注](docs/catalog.md#hyperinfrarsi)]<br>
  `经验记忆` `Harness 进化` `评测反馈` — 以固定工作量下的完整训练更新计时为准，先核对数值行为和实际执行路径，再保留代码或配置改进。跨任务积累版本化经验和可执行检查，用固定检查集对比库版本来验证复用价值。

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *InfraRSI Team · arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.11558v1)] [[代码](https://github.com/TokenRhythm/InfraRSI)] [[详注](docs/catalog.md#infrarsi)]<br>
  `经验记忆` `搜索进化` `模型引导` — 联合搜索分布式训练的配置、算子和通信方案，用运行时间、OOM 与验证反馈修正在线先验及时间、内存模型。在冻结的工作负载协议下，结合跨硬件经验库指导后续试验。

<a id="scheduling"></a>

## 资源调度

**相关应用：** [AlphaEvolve · Infra](docs/catalog.md#alphaevolve)

<a id="evaluation"></a>

## 评测基准

- **OpenRSI-AI-Infra-Bench**. *OpenRSI Foundation · 评测基准 · 2026-11*. [[代码](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench)] [[技术说明](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench/blob/main/docs/how-it-works.md)] [[项目](https://openrsi.foundation/OpenRSI-AI-Infra-Bench/)] [[详注](docs/catalog.md#openrsi-ai-infra-bench)]<br>
  `评测反馈` — 在八项 TTS/ASR 任务中评测固定模型权重下的 SGLang-Omni 吞吐优化。独立容器裁判按冻结基线检查质量、时延与流式连续性，代理复用已验证的运行时改动继续迭代。

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *ByteDance / Tsinghua AIR · arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.24395v2)] [[项目](https://rsibench-infra.github.io/)] [[详注](docs/catalog.md#rsibench-infra)]<br>
  `评测反馈` — 评测代理在训练与推理软件栈中对引擎、算子和指令层的改动。通过独立部署、质量约束及端到端计时，检验修改能否改善跨模型、跨加速器的生产规模工作负载。

- **MetaKernelBench: Measuring GPU Kernel Knowledge Transfer Beyond Code**. *Westlake / SJTU · arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.05014v1)] [[代码](https://github.com/YIGE24/MetaKernelBench)] [[项目](https://yige24.github.io/MetaKernelBench)] [[详注](docs/catalog.md#metakernelbench)]<br>
  `评测反馈` — 用同一问题的 CuTe DSL 与 TIRx 变体测量经验迁移，只传递自然语言技能并隐藏源实现。与相同预算的独立尝试配对比较，直接检验记忆和技能复用带来的收益与负迁移。

- **OpenRSI Index: Infra Optimization Tasks**. *OpenRSI Foundation · 评测基准 · 2026-09*. [[代码](https://github.com/OpenRSI-Foundation/OpenRSI-Index)] [[技术说明](https://github.com/OpenRSI-Foundation/OpenRSI-Index/blob/main/RSI-Harness/README.md)] [[详注](docs/catalog.md#openrsi-index-infra)]<br>
  `评测反馈` — 提供 GEMM、融合交叉熵和稀疏 Prefill 的可执行内核优化任务。RSI-Harness 组织候选提交、独立裁判反馈与逐轮日志，在任务规定的正确性、负载和计时约束下评价代理的持续优化。

- **AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel Optimization Agents**. *AMD · [NeurIPS ’26](https://neurips.cc/virtual/2026/poster/139376) · 2026-05*. [[论文](https://arxiv.org/abs/2605.16819v1)] [[代码](https://github.com/AMD-AGI/AgentKernelArena)] [[详注](docs/catalog.md#agentkernelarena)]<br>
  `评测反馈` — 在隔离工作区评价完整的工具交互式内核优化代理，允许编译、测试、剖析与连续改写。独立门控评分和未见输入配置检验优化结果能否在可见配置之外保持正确性与性能。

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *ELLIS Tübingen / MPI-IS · [ICML AIWILD Workshop ’26](https://jeybird248.github.io/) · 2026-05*. [[论文](https://arxiv.org/abs/2607.20468v1)] [[代码](https://github.com/aisa-group/InferenceBench)] [[详注](docs/catalog.md#inferencebench)]<br>
  `评测反馈` — 给代理固定时间预算，优化可运行 LLM 服务的 Prefill、Decode 和并发等目标，并检查质量与完整性。以同预算简单搜索为对照，分析方案探索、部署及系统化测量的差异。

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *UW / CMU · [MLSys ’26](https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html) · 2026-01*. [[论文](https://arxiv.org/abs/2601.00227v1)] [[代码](https://github.com/flashinfer-ai/flashinfer-bench)] [[详注](docs/catalog.md#flashinfer-bench)]<br>
  `评测反馈` — 以 Trace 格式统一工作负载、候选实现和评价记录，按真实服务轨迹检查生成内核的正确性与性能。动态替换机制将选定内核接回推理引擎，连接生成、评测和部署。
<!-- END CATALOG -->

<a id="contributing"></a>

## 资料与贡献

- [资源详录](docs/catalog.md)：实验依据、适用限制与来源定位。
- [机制索引](docs/mechanisms.md)：按改进机制查找工作。
- [BibTeX](references.bib)：论文引用条目。
- [收录规则与贡献](CONTRIBUTING.md#scope-zh)：收录标准、分类原则与提交方式。
