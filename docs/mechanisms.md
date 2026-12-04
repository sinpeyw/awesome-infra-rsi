# 机制索引

> 由 data/resources.json 生成。修改数据后运行 python scripts/catalog.py build。

[首页](../README.zh-CN.md) · [详录](catalog.md) · [English](mechanisms.en.md) · [分类说明](taxonomy.md)

机制允许多标签；同一工作可出现在多个索引中，资源总数按唯一 ID 统计。表中区分主要与其他 Infra 对象，以及优化方法、优化代理训练和评测资源。

[经验记忆](#memory) · [搜索进化](#search) · [模型引导](#model-guidance) · [Harness 进化](#harness) · [参数学习](#parameter-learning) · [评测反馈](#evaluation)

<a id="memory"></a>

## 经验记忆

从执行结果提炼、筛选和更新经验、技能或检索策略，供后续优化使用。静态文档和未被复用的日志不算经验学习。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [ForgeKernel](catalog.md#forgekernel) | 内核优化 | 优化方法 |
| [ModelBlaster](catalog.md#modelblaster) | 内核优化；兼及：推理系统 | 优化方法 |
| [AReaL-RSI · Kernel scope](catalog.md#areal-rsi-kernels) | 内核优化 | 优化方法 |
| [AscendEvolve](catalog.md#ascendevolve) | 内核优化 | 优化方法 |
| [CANNBot-CAKE](catalog.md#cannbot-cake) | 内核优化 | 优化方法 |
| [EAT · Kernel scope](catalog.md#evolving-agent-teams) | 内核优化 | 优化方法 |
| [RNGD Kernel Loop](catalog.md#rngd-kernel-loop) | 内核优化 | 优化方法 |
| [SAGE](catalog.md#sage) | 内核优化 | 优化方法 |
| [KOPE](catalog.md#kope) | 内核优化 | 优化方法 |
| [Atrex-Kernel-Agent (AKA)](catalog.md#atrex-aka) | 内核优化 | 优化方法 |
| [daVinci-kernel](catalog.md#davinci-kernel) | 内核优化 | 优化代理训练 |
| [HTAM](catalog.md#htam) | 内核优化 | 优化方法 |
| [Kernel Foundry · Multi-expert](catalog.md#kernel-foundry-experts) | 内核优化 | 优化方法 |
| [EvoKernel](catalog.md#evokernel) | 内核优化 | 优化方法 |
| [KernelAgent](catalog.md#kernelagent) | 内核优化 | 优化方法 |
| [KernelClaw](catalog.md#kernelclaw) | 内核优化 | 优化方法 |
| [KernelBlaster](catalog.md#kernelblaster) | 内核优化 | 优化方法 |
| [KernelEvolve](catalog.md#kernelevolve) | 内核优化 | 优化方法 |
| [AccelOpt](catalog.md#accelopt) | 内核优化 | 优化方法 |
| [ASPL Agent (V1)](catalog.md#aspl-agent) | 内核优化 | 优化方法 |
| [SEIS](catalog.md#seis) | 推理系统 | 优化方法 |
| [Hyperloom](catalog.md#hyperloom) | 推理系统；兼及：内核优化 | 优化方法 |
| [Arbor](catalog.md#arbor) | 推理系统；兼及：内核优化 | 优化方法 |
| [GEAK v4](catalog.md#geak) | 推理系统；兼及：内核优化 | 优化方法 |
| [InferRSI](catalog.md#inferrsi) | 推理系统 | 优化方法 |
| [InfraRSI](catalog.md#infrarsi) | 训练系统；兼及：内核优化 | 优化方法 |

<a id="search"></a>

## 搜索进化

保留候选实现、谱系或搜索树，由实测反馈驱动后续选择、变异、组合或分支扩展。任务内程序进化不单独证明优化器能力递归增长。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [CompoundingKernel](catalog.md#compoundingkernel) | 内核优化 | 优化方法 |
| [ForgeKernel](catalog.md#forgekernel) | 内核优化 | 优化方法 |
| [KernelSeek](catalog.md#kernelseek) | 内核优化 | 优化方法 |
| [AscendEvolve](catalog.md#ascendevolve) | 内核优化 | 优化方法 |
| [RNGD Kernel Loop](catalog.md#rngd-kernel-loop) | 内核优化 | 优化方法 |
| [AReaL-TIK](catalog.md#areal-tik) | 内核优化 | 优化方法 |
| [AgenticCANN](catalog.md#agenticcann) | 内核优化 | 优化方法 |
| [Atrex-Kernel-Agent (AKA)](catalog.md#atrex-aka) | 内核优化 | 优化方法 |
| [MKEvolve](catalog.md#mkevolve) | 内核优化 | 优化方法 |
| [AKO4X](catalog.md#ako4x) | 内核优化 | 优化方法 |
| [Kernel Foundry · Multi-expert](catalog.md#kernel-foundry-experts) | 内核优化 | 优化方法 |
| [AutoKernel](catalog.md#autokernel) | 内核优化 | 优化方法 |
| [AVO](catalog.md#avo) | 内核优化 | 优化方法 |
| [Kernel-Smith](catalog.md#kernel-smith) | 内核优化 | 优化方法 |
| [KernelFoundry · ISL](catalog.md#kernelfoundry-isl) | 内核优化 | 优化方法 |
| [K-Search](catalog.md#k-search) | 内核优化 | 优化方法 |
| [KernelEvolve](catalog.md#kernelevolve) | 内核优化 | 优化方法 |
| [EvoEngineer](catalog.md#evoengineer) | 内核优化 | 优化方法 |
| [AI CUDA Engineer · Robust revision](catalog.md#ai-cuda-engineer) | 内核优化 | 优化方法 |
| [EoK](catalog.md#eok) | 内核优化 | 优化方法 |
| [OpenEvolve · Metal case](catalog.md#openevolve-metal) | 内核优化 | 优化方法 |
| [CAKE · Compiler–Agent](catalog.md#cake-compiler) | 编译优化；兼及：内核优化 | 优化方法 |
| [RSInfer](catalog.md#rsinfer) | 推理系统 | 优化方法 |
| [SEIS](catalog.md#seis) | 推理系统 | 优化方法 |
| [Hyperloom](catalog.md#hyperloom) | 推理系统；兼及：内核优化 | 优化方法 |
| [Arbor](catalog.md#arbor) | 推理系统；兼及：内核优化 | 优化方法 |
| [GEAK v4](catalog.md#geak) | 推理系统；兼及：内核优化 | 优化方法 |
| [InferRSI](catalog.md#inferrsi) | 推理系统 | 优化方法 |
| [kern](catalog.md#kern) | 推理系统；兼及：内核优化 | 优化方法 |
| [InfraRSI](catalog.md#infrarsi) | 训练系统；兼及：内核优化 | 优化方法 |
| [ResearchBoost-Agent](catalog.md#researchboost-agent) | 训练系统；兼及：内核优化 | 优化方法 |
| [AlphaEvolve · Infra](catalog.md#alphaevolve) | 资源调度；兼及：内核优化 / 训练系统 | 优化方法 |

<a id="model-guidance"></a>

## 模型引导

以实测反馈修正性能、内存或行动后果的预测及搜索优先级，再指导后续决策。世界模型和成本模型是具体实现，不是 Infra 主分类。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [K-Search](catalog.md#k-search) | 内核优化 | 优化方法 |
| [InfraRSI](catalog.md#infrarsi) | 训练系统；兼及：内核优化 | 优化方法 |

<a id="harness"></a>

## Harness 进化

反馈促使优化代理修改提示词、角色协作、工具或验证规则。固定的多代理流程和静态技能包不因此成为自改进 Harness。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [AReaL-RSI · Kernel scope](catalog.md#areal-rsi-kernels) | 内核优化 | 优化方法 |
| [CANNBot-CAKE](catalog.md#cannbot-cake) | 内核优化 | 优化方法 |
| [EAT · Kernel scope](catalog.md#evolving-agent-teams) | 内核优化 | 优化方法 |
| [AKO4X](catalog.md#ako4x) | 内核优化 | 优化方法 |
| [KernelFoundry · ISL](catalog.md#kernelfoundry-isl) | 内核优化 | 优化方法 |
| [GEPA · Kernel scope](catalog.md#gepa-kernels) | 内核优化 | 优化方法 |
| [CAKE · Compiler–Agent](catalog.md#cake-compiler) | 编译优化；兼及：内核优化 | 优化方法 |
| [kern](catalog.md#kern) | 推理系统；兼及：内核优化 | 优化方法 |

<a id="parameter-learning"></a>

## 参数学习

用执行反馈更新负责生成、选择或优化 Infra 的代理权重。这里的学习对象是优化代理，最终优化对象仍需是具体 Infra。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [KernelZero](catalog.md#kernelzero) | 内核优化 | 优化代理训练 |
| [daVinci-kernel](catalog.md#davinci-kernel) | 内核优化 | 优化代理训练 |

<a id="evaluation"></a>

## 评测反馈

闭环支撑：正确性与质量约束、可信测量、独立复验及晋升或回退。用于有实质评测贡献的方法与专门评测资源，不表示评测器自身会进化。

| 工作 | Infra 优化对象 | 资源角色 |
| --- | --- | --- |
| [CUDAnalyst](catalog.md#cudanalyst) | 内核优化 | 评测与分析 |
| [FlashInfer-Bench](catalog.md#flashinfer-bench) | 内核优化；兼及：推理系统 | 评测与分析 |
| [RSInfer](catalog.md#rsinfer) | 推理系统 | 优化方法 |
| [RSIBench-Infra](catalog.md#rsibench-infra) | 推理系统；兼及：训练系统 / 内核优化 | 评测与分析 |
| [InferenceBench](catalog.md#inferencebench) | 推理系统 | 评测与分析 |
| [ResearchBoost-Agent](catalog.md#researchboost-agent) | 训练系统；兼及：内核优化 | 优化方法 |
