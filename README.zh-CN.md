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

精选**直接面向 AI 计算基础设施自改进**的论文、项目与评测。以推理为主，训练与计算资源应用单列。

方法需由执行反馈更新保留状态，并在后续 Infra 优化中使用。[收录标准 →](docs/taxonomy.md)

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="Agent 优化 Infra，反馈更新保留状态，并用于下一轮优化。">
    </picture>
  </a>
</p>

<!-- BEGIN STATS -->
**15 项论文方法 · 3 个项目 · 3 项评测与集成工作** · 更新于 2026-12-04
<!-- END STATS -->

## 目录

- [论文](#papers)：[记忆与模型](#memory) · [内核进化](#evolution) · [推理系统](#systems) · [训练与资源](#training)
- [项目](#projects)
- [评测与集成](#evaluation)
- [贡献](#contributing)

**标签**标明更新状态与实际复用范围；**详注**提供原始来源、审阅版本和适用边界。

<!-- BEGIN CATALOG -->
<a id="papers"></a>
## 论文

同一分组内按首次提交月份从新到旧排列；链接固定到审阅版本。

<a id="memory"></a>
### 记忆、经验与世界模型

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[论文](https://arxiv.org/abs/2608.25570v1)] [[详注](docs/catalog.md#kope)]<br>
  `经验记忆` `检索策略` `跨任务` `跨硬件` — 把决策、执行结果与分支写入经验图，在固定上下文预算下检索注入，影响后续步骤和任务。

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10846v1)] [[项目](https://evokernel.zhuo.li/)] [[详注](docs/catalog.md#evokernel)]<br>
  `经验记忆` `检索策略` `跨任务` `任务内` — 为起草和提速阶段学习不同的记忆价值，反馈更新检索 Q 值，并在算子任务间共享经验。

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[论文](https://arxiv.org/abs/2603.10085v2)] [[代码](https://github.com/0satan0/KernelMem)] [[详注](docs/catalog.md#kernelclaw)]<br>
  `经验记忆` `任务内` — 在任务内写回修复和优化尝试及结果，下一轮规划读取轨迹，减少重复失败与低收益策略。

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.19128v2)] [[代码](https://github.com/caoshiyi/K-Search)] [[详注](docs/catalog.md#k-search)]<br>
  `世界模型` `搜索状态` `任务内` — 执行反馈共同更新世界模型与搜索，分离高层算法规划和底层实现，保留非单调优化路径。

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[论文](https://arxiv.org/abs/2602.14293v1)] [[代码](https://github.com/NVlabs/KernelBlaster)] [[详注](docs/catalog.md#kernelblaster)]<br>
  `经验记忆` `跨任务` `跨硬件` — 把性能状态、变换和结果写入 Persistent CUDA Knowledge Base，后续任务检索并更新优化策略。

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[论文](https://arxiv.org/abs/2512.23236v4)] [[博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[详注](docs/catalog.md#kernelevolve)]<br>
  `经验记忆` `搜索状态` `任务内` `跨会话` — 持久化搜索节点和诊断报告，按运行反馈组织后续上下文；官方技术报告还描述成功策略写回技能库。

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[论文](https://arxiv.org/abs/2511.15915v2)] [[代码](https://github.com/zhang677/AccelOpt)] [[项目](https://ppl.stanford.edu/accelopt.html)] [[详注](docs/catalog.md#accelopt)]<br>
  `经验记忆` `跨任务` — 从执行过的慢快算子对总结可复用策略，整理进优化记忆，指导后续任务。

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[论文](https://arxiv.org/abs/2502.02534v2)] [[代码](https://github.com/zhang677/PCL-lite)] [[博客](https://zhang677.github.io/blog_md/aspl.html)] [[详注](docs/catalog.md#aspl-agent)]<br>
  `经验记忆` `跨任务` — 从已解决任务筛选、去重和分层选择演示经验，用于下一轮未解决或新增的算子任务。

<a id="evolution"></a>
### 内核程序进化

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.19230v2)] [[产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[详注](docs/catalog.md#compoundingkernel)]<br>
  `代码进化` `搜索状态` `任务内` — 每个问题保留正确算子与谱系，控制器读取历史选择父代和探索方向，继续产生经外部检查的后代。

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.04998v1)] [[代码](https://github.com/OpenBMB/ForgeKernel)] [[详注](docs/catalog.md#forgekernel)]<br>
  `代码进化` `经验记忆` `跨运行` `跨任务` — 晋级经过验证的算子作为下一代参考，同时将独立验证的硬件机制积累为跨运行知识。

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[论文](https://arxiv.org/abs/2603.24517v2)] [[详注](docs/catalog.md#avo)]<br>
  `代码进化` `搜索状态` `任务内` — 代理读取实现谱系与执行反馈，进行实现变异、修复和验证；长程监督在搜索停滞时重定向探索。

<a id="systems"></a>
### 推理系统

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[论文](https://arxiv.org/abs/2610.04646v1)] [[项目](https://github.com/nehzux/SEIS)] [[产物](https://github.com/smth-fun/self-evolving-inference-system)] [[详注](docs/catalog.md#seis)]<br>
  `代码进化` `经验记忆` `跨会话` — 后续会话继承已验收的引擎代码、进度报告与评价结果；并行链可共享发现。

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[论文](https://arxiv.org/abs/2606.12563v2)] [[详注](docs/catalog.md#arbor)]<br>
  `经验记忆` `搜索状态` `任务内` — 每轮将验收与失败写回优化树和知识账本，搜索策略据累计证据重新排序并扩展目标。

<a id="training"></a>
### 训练与计算资源

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.11558v1)] [[代码](https://github.com/TokenRhythm/InfraRSI)] [[详注](docs/catalog.md#infrarsi)]<br>
  `经验记忆` `搜索状态` `任务内` `跨硬件` — 用执行时间、OOM 和验证结果修正先验及性能/内存模型，沉淀跨硬件经验指导后续搜索。

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[论文](https://arxiv.org/abs/2506.13131v1)] [[博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[详注](docs/catalog.md#alphaevolve)]<br>
  `代码进化` `计算栈应用` — 候选代码经自动评价进入程序库，再作为后续进化的父代；这里只收录论文中的基础设施应用。

<a id="projects"></a>
## 项目

提供公开实现与技术说明的算子或推理系统优化项目。

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *技术项目 · 博客 2026-09*. [[代码](https://github.com/AMD-AGI/Hyperloom)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[详注](docs/catalog.md#hyperloom)]<br>
  `经验记忆` `代码进化` `跨会话` — 会话读入已验证配方，结束时回写配置、补丁、测量和失败经验，供下一会话重放与继续改进。

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *技术项目 · 博客 2026-03*. [[代码](https://github.com/meta-pytorch/KernelAgent)] [[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[详注](docs/catalog.md#kernelagent)]<br>
  `经验记忆` `任务内` — 将硬件诊断、改动效果和失败原因写成跨轮共享反思，供后续优化代理调整方向。

- **GEAK v4**. *技术项目*. [[代码](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[详注](docs/catalog.md#geak)]<br>
  `经验记忆` `搜索状态` `任务内` `跨运行` — 独立验收后更新工作流记忆、洞察和经验卡片，后续轮次或运行再检索，并以实机结果裁定。

<a id="evaluation"></a>
## 评测与集成

直接评价 Infra 改进，或连接候选生成、验证与部署的环境。

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[论文](https://arxiv.org/abs/2611.24395v2)] [[项目](https://rsibench-infra.github.io/)] [[详注](docs/catalog.md#rsibench-infra)]<br>
  `闭环评价` — 让代理改动引擎、算子和指令层，以独立部署、质量约束和端到端计时评价基础设施改进。

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[论文](https://arxiv.org/abs/2607.20468v1)] [[代码](https://github.com/aisa-group/InferenceBench)] [[详注](docs/catalog.md#inferencebench)]<br>
  `闭环评价` — 给代理固定时间预算优化 Prefill、Decode、并发或综合目标，保留执行轨迹并检查质量与完整性。

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[论文](https://arxiv.org/abs/2601.00227v1)] [[代码](https://github.com/flashinfer-ai/flashinfer-bench)] [[详注](docs/catalog.md#flashinfer-bench)]<br>
  `闭环评价` — 统一工作负载、候选实现和评测记录，并将已选算子替换回推理引擎，连接生成、评价与部署。
<!-- END CATALOG -->

<a id="contributing"></a>
## 贡献

欢迎推荐符合主题的工作、修正事实或补充证据，可通过资源 issue 或按[贡献指南](CONTRIBUTING.md)提交。无论文的项目也可收录，需提供公开代码、技术博客和可核查的行业或社区可见度。

机制说明与来源定位：[中文](docs/catalog.md) · [English](docs/catalog.en.md)。原始文献：[BibTeX](references.bib)。

原创整理与脚本采用 [MIT 许可](LICENSE)，所链接工作保留各自的许可。
