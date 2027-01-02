<h1 align="center">RSI for Infra：精选论文、项目与评测</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

<p align="center">
  <strong><a href="https://awesome-infra-rsi.cuddly-trout-8959.chatgpt.site/?lang=zh">浏览站点</a></strong> ·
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

本仓库汇总 **AI 基础设施递归自改进（RSI）** 相关论文、项目与评测基准，覆盖内核优化、编译优化、推理系统、训练系统和资源调度。既收录完整系统，也收录直接研究经验复用、改进流程演化、优化代理训练与可靠反馈等关键环节的工作，以及支撑迭代优化的平台和评测。

<!-- BEGIN UPDATED -->
更新于 2027-01-02
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## 目录

- [推理系统](#inference)
- [内核优化](#kernels)
- [编译优化](#compilers)
- [训练系统](#training)
- [资源调度](#scheduling)
- [评测基准](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

<a id="systems"></a><a id="inference"></a>

## 推理系统

- **Agentic Compression Optimizer (ACO) — Agentic Optimization for Hardware-Aware Large Language Model Compression**. UIUC / AMD · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.36110v1)] [[详注](docs/catalog.md#aco-compression)]<br>
  `内置 Agent` `搜索进化` `评测反馈` — 让 LLM 依据已测策略和 Pareto 前沿规划搜索方向，再由确定性解析器选择兼容的量化、低秩 KV 与稀疏注意力组合。MI350X 的主实验重放以穷举 GPU 成本的 19% 找回全部四个 Pareto 策略，并用同解析器对照分离规划器的贡献。 搜索采用 10% 相对准确率损失上限。

- **Anydev-Auto: A Self-Improving System for AI Inference, from Human-in-the-Loop to Fully Automatic**. Anydevice AI · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.10445v2)] [[博客](https://anydevice.ai/blogs/anydev-auto/)] [[产物](https://github.com/flashrt-project/FlashRT)] [[详注](docs/catalog.md#anydev-auto)]<br>
  `外部 Agent` `经验记忆` `Harness 进化` `评测反馈` — 在 FlashRT 上优化 Physical AI 推理部署。有状态 Verifier 保留测量与否决记录，跨运行的认知代理把指导缺口改写为 Harness 规则，经配对回放与人工批准后供后续优化复用。

- **Armil: Verifiable Recursive Self-Improvement of AI Infrastructure**. INTOSYN / Microsoft · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.11567v1)] [[产物](https://github.com/INTOSYN/aritheia)] [[详注](docs/catalog.md#armil)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 运行在自身推理栈上的优化器检索历史试验，提出内核与运行时改动。独立算子验证和自动晋级、回滚决定下一轮采用的执行栈，并用自身优化任务的推理回放测量反哺收益。

- **Assay: Agents Propose, Code Disposes Large Gate-Guarded Autonomous Optimization of LLM Inference Throughput**. Trinity College Dublin · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.31832v2)] [[详注](docs/catalog.md#assay)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 用确定性质量门控和配对 A/B 检验筛选代理提出的 vLLM 改动，保留可恢复的补丁栈和工作账本。自主循环前 7.9 小时确认增加 13.3% 吞吐。v2 将当前栈与默认配置的 2.71× 对照单列，明确其中还包含人工配置、并发调整和低精度权重。

- **Bi-Level RSI for LLM Serving — Bi-Level Recursive Self-Improvement for Low-Budget LLM Serving Configuration Auto-Tuning**. CatCattle · 项目 · 2026-12. [[代码](https://github.com/CatCattle/bi-level-rsi-llm-serving)] [[技术说明](https://github.com/CatCattle/bi-level-rsi-llm-serving/blob/46279b0254041e2ec874f4f4a91d914d3ccba7b3/report_latex/neurips_2024.tex)] [[详注](docs/catalog.md#bi-level-rsi-llm-serving)]<br>
  `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — 将低预算推理调优分成真机试验与优化器更新。内层评测服务参数，外层用失败及排序反馈修订知识和可执行排序器，回放后冻结版本。公开记录覆盖 Ascend 910C 与 A100，并单列开发流量和封存复验。

- **Edge-Inference-RSI**. KMnO4-zx · 项目 · 2026-12. [[代码](https://github.com/KMnO4-zx/Edge-Inference-RSI)] [[技术说明](https://github.com/KMnO4-zx/Edge-Inference-RSI/blob/74c1b1c39e9b4fb2918d5ae431730754cefbf314/README.md)] [[详注](docs/catalog.md#edge-inference-rsi)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 让 Mac 上的外部编码 Agent 根据板端反馈迭代优化 RDK X5 的 llama.cpp CPU 解码。限定源码改动范围，以质量门控和交错配对筛选候选，再独立终测留出请求。已公开基线校准与模拟演练，尚未证实优化候选的终测收益。 12 月 30 日源链接返回 404，原因未确认。

- **EvoServe: Evolving LLM Inference Serving Systems through Recursive Self-Improvement**. PKU / Kuaishou · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.27311v1)] [[详注](docs/catalog.md#evoserve-pku)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 由代理逐轮剖析并改进 SGLang 部署，研究者按阶段目标和质量约束审核改动。持久化实验技能把配置、实测结果和失败原因交给后续会话。两套部署分别报告单实例吞吐从 1.14 提升至 2.14 QPS 和饱和吞吐从 28.81 提升至 34.34 QPS。

- **FastRSI Technical Report: Fast, Non-Intrusive Recursive Self-Improvement on Production Inference Engines**. Alibaba · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.45300v1)] [[详注](docs/catalog.md#fastrsi)]<br>
  `搜索进化` `模型引导` `评测反馈` — 通过驻留权重上的完整引擎重建、调度器回放模型和独立冷进程认证，降低 SGLang 等引擎的迭代试验成本。八候选回放达到 2.26 倍试验速率，五组消融的认证在线吞吐比冷重启搜索高 11.7%–42.9%。

- **Fenjue & Sharinga: Dual-Loop Verifiable Recursive Self-Improvement for Extreme Single-Stream and Multi-Concurrency LLM Serving**. Baidu · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.50314v1)] [[详注](docs/catalog.md#fenjue-sharinga)]<br>
  `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — 以内层代码搜索和外层架构探索优化 SGLang 推理，用独立诊断、数值门控和交错计时筛选改动。除保留更快的内核与调度，代理还改进常驻评测设施、技能卡和失败账本，缩短后续搜索周转。外层设计仍需工程师参与。

- **FleetRSI: Scaling Recursive Self-Improvement for LLM Serving via Agent-GPU Disaggregation**. Xiaohongshu / SJTU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.16214v1)] [[详注](docs/catalog.md#fleetrsi)]<br>
  `搜索进化` `评测反馈` — 将无 GPU 的代理探索与有状态 GPU 执行池分离，按快照并行搜索服务引擎改动。候选在当前主干上重新验证后接纳，收益排序的推测验证与常驻引擎亲和调度提高有效试验吞吐。

- **GEAK v5**. AMD · 项目 · 2026-12. [[代码](https://github.com/AMD-AGI/GEAK)] [[博客](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[技术说明](https://github.com/AMD-AGI/GEAK/blob/db10da9d9e1539bc0114da4ce0419a4d03dbfe42/README.md)] [[详注](docs/catalog.md#geak)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — 用常驻规划代理优化 AMD 推理在多种并发下的吞吐与交互速度。代理根据剖析和模块实测重新分配 GPU 预算，协调服务配置与关键内核的搜索。v5 将规划技能与独立验收契约分开，支持在历史试验基础上修订优化方法。

- **Inference Optimization Agent**. yi-gua-ji · 项目 · 2026-12. [[代码](https://github.com/yi-gua-ji/inference-optimization-agent)] [[技术说明](https://github.com/yi-gua-ji/inference-optimization-agent/blob/b92103b95f666f5d8941ab260840fd19a11bc4f1/README.md)] [[详注](docs/catalog.md#inference-optimization-agent)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `评测反馈` — 为 vLLM 调度器改写提供内置代理、经验检索和分层验收，将候选源码身份绑定到实际服务进程。构建、正确性、微基准与端到端测试共同决定保留或拒绝。已发布两个真实补丁的否决记录，局部提速未被误报为服务收益。

- **kern-edge-skills: Resumable heterogeneous inference optimization**. PegaInfer · 项目 · 2026-12. [[代码](https://github.com/pegainfer-project/kern-edge-skills)] [[技术说明](https://github.com/pegainfer-project/kern-edge-skills/blob/4c8bd89db29ed5b6702c568d7c8326d621cd464f/kern-edge-optimize/SKILL.md)] [[详注](docs/catalog.md#kern-edge-skills)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 为异构边缘推理提供可恢复的两层优化控制器，先依据 GPU、PCIe、CPU、NVMe 实测瓶颈选择卸载拓扑或内核改动，再由外部代理执行搜索。持久队列、问题记录与数值/性能门禁支持后续轮次继续，但尚未确认公开优化收益。

- **LocalAIOptimizer (inferopt)**. rndaom · 项目 · 2026-12. [[代码](https://github.com/rndaom/LocalAIOptimizer)] [[技术说明](https://github.com/rndaom/LocalAIOptimizer/blob/0def1628f155f4d2556f2a3e20efd8d4adf818ff/README.md)] [[详注](docs/catalog.md#local-ai-optimizer)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — 把本地推理配置试验组织成实测、筛选和复用循环。编码代理用交错测量与质量门槛选择改动，按硬件和引擎检索历史经验，失败账本帮助减少重复尝试。项目也提供固定场景检查，供后续修订优化技能。

- **P102-3GPU Qwen4: A 35B model on three retired mining cards**. FarmerAndzej / Hampter02 · 项目 · 2026-12. [[代码](https://github.com/FarmerAndzej/p102-3gpu-qwen4)] [[技术说明](https://github.com/FarmerAndzej/p102-3gpu-qwen4/blob/fbaaf5b7d5e24b81aa9196e03df4b38333a820ca/README.md)] [[详注](docs/catalog.md#p102-multi-agent-inference)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 记录外部编码代理在三张 Pascal 卡上持续优化推理引擎的过程。设计者与 GPU 执行者通过信箱、配对测量和接班协议共享经验，保留有效补丁并撤回失效结论。公开 CUDA 补丁、实验摘要和失败记录，同时披露解码收益与预填充退化。

- **RecuRSInfer: Experience-Guided vLLM Scheduling on Ascend**. GML-Ascend · 项目 · 2026-12. [[代码](https://github.com/GML-Ascend/RecuRSInfer)] [[技术说明](https://github.com/GML-Ascend/RecuRSInfer/blob/3cd3eb0690609e6bc4962c39e25697b0a2f741d2/docs/EXPERIENCE.md)] [[详注](docs/catalog.md#recursinfer)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 用设备回放的吞吐、时延和正确性反馈调优 vLLM 合批与排队，高斯过程读取历史实测，独立请求比较候选和既有策略。新增启动期并行方案及 Qwen4 混合负载实验，区分预设调度锚点的收益与经验复用的贡献。

- **RedRSI-Serve: A Trustworthy, High-Efficiency, and Self-Evolving Multi-Agent RSI System for Production LLM Serving**. Xiaohongshu / PKU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.18163v2)] [[代码](https://github.com/redai-studio/RedRSI-Serve)] [[技术说明](https://github.com/redai-studio/RedRSI-Serve/blob/eafd577b723b805f5c689dfb97bda9e0fc1a62fd/docs/technical_report/README.md)] [[详注](docs/catalog.md#redrsi-serve)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `Harness 进化` — 将多代理推理优化与常驻引擎热更新结合。共享尝试谱系和验收反馈驱动阶段、护栏与角色调整，硬件限定经验可从运行轨迹提炼并复用。公开基础引擎热更新补丁与八组场景优化补丁。

- **RSI-infer (Ascend 910B4)**. Nin-zhihao · 项目 · 2026-12. [[代码](https://github.com/Nin-zhihao/RSI-infer)] [[技术说明](https://github.com/Nin-zhihao/RSI-infer/blob/27c336069ea9c51a7f7f36ce5b082d22d4026a8518c6a78698ccf0fada88bd89/README.md)] [[详注](docs/catalog.md#rsi-infer-910b4)]<br>
  `搜索进化` `评测反馈` — 为 Ascend 910B4 推理优化提供候选隔离、冻结合同和配对裁决，连接失败反馈与后续提案，并要求独立确认及人工评审。公开证据覆盖 SGLang W8A8 基线复验，未证明自动候选生成或多轮性能提升。

- **RSI-Infra: Multi-Agent Inference Optimization**. cuihangbin · 项目 · 2026-12. [[代码](https://github.com/cuihangbin/RSI-Infra)] [[技术说明](https://github.com/cuihangbin/RSI-Infra/blob/cd1b7e1c13c6602794e7468d386518dbd8304144/README.md)] [[详注](docs/catalog.md#rsi-infra-cui)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 为推理候选配置、代码与单节点 MoE 布局提供搜索和独立验收。历史结果可重排候选，外部实测在质量与 P99 门限下按 goodput 筛选，再以双顺序留出复查决定是否采纳。已公开规划与门控实现，新增布局收益仍待实测。

- **rsi-serve-rs**. awdemos · 项目 · 2026-12. [[代码](https://github.com/awdemos/rsi-serve-rs)] [[技术说明](https://github.com/awdemos/rsi-serve-rs/blob/467b202ed4b2c2f5ec5e181181aee60db650d493/docs/PORT_MAP.md#10-m5-rulings--wiring-2026-12-20)] [[详注](docs/catalog.md#rsi-serve-rs)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — RedRSI-Serve 的第三方 Rust 控制面移植，支持候选调度、事务切换、持久化状态和复验。新版加入真实引擎启动路径、外层审查与按硬件复用经验。公开材料包含离线流程及 GB10 探测。

- **RSInfer: Rethinking Inference Infrastructure When AI Agents Become the Systems Engineers**. HKUST / Alibaba · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.05815v3)] [[代码](https://github.com/open-agent-infra/RSInfer)] [[项目](https://rsinfer.ai/)] [[详注](docs/catalog.md#rsinfer)]<br>
  `搜索进化` `评测反馈` — 分离可变服务逻辑与持久 GPU 状态，以事务式多 Rank 更新、回退和冷启动复验支撑持续优化。最小核心框架与版本化模型、内核包支持隔离工作区，修改后的单元可导出为后续安装的包。

- **RSInferSkill**. shanhenianyuan · 项目 · 2026-12. [[代码](https://github.com/shanhenianyuan/RSInferSkill)] [[技术说明](https://github.com/shanhenianyuan/RSInferSkill/blob/325c3e78ea9ca1a23061e80a1a64355e8a8a0b9d/README.md)] [[详注](docs/catalog.md#rsinfer-skill)]<br>
  `经验记忆` `评测反馈` — 按硬件、模型、引擎和工作负载保存推理优化证据。成对测量推动配置版本启用或退役，已通过的记录可用于下一轮计划。公开浏览器实现把基准反馈复用落实为可检查的状态变化。

- **ShadowSched: Optimizing LLM Scheduling Continually with In-Production Shadow Simulation**. SJTU / Alibaba · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.14428v1)] [[详注](docs/catalog.md#shadowsched)]<br>
  `模型引导` `搜索进化` `评测反馈` — 通过逐模块生产误差反馈，引导编码代理迭代校准集群模拟器，并以模拟时延指导路由代码进化。离线轨迹搜索与在线影子验证连接策略开发和生产环境。初步代理策略在模拟中降低均值与 P95 TTFT，尚未上线。

- **Spark RSI**. single2339 · 项目 · 2026-12. [[代码](https://github.com/single2339/spark-rsi)] [[技术说明](https://github.com/single2339/spark-rsi/blob/27fc9bcab6089c61390cf8e13f81618dd111b326/README.zh-CN.md)] [[详注](docs/catalog.md#spark-rsi)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `评测反馈` — 用双机实测反馈驱动 TensorFold 的调度、参数和局部源码迭代。自有模型接口接收剖析与历史反馈，候选经质量检查后再独立对照。公开实验包含 888 个 token ID 一致、但解码变慢而拒绝晋升的案例。

- **ARSI: Infra Optimization**. ARSI-LAB · 项目 · 2026-11. [[代码](https://github.com/ARSI-LAB/ARSI)] [[技术说明](https://github.com/ARSI-LAB/ARSI/blob/25905ecc6af69b17549a7cf0f6956fc380d621fd/README.md#experiment-results)] [[详注](docs/catalog.md#arsi-infra)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` — 以项目级 Memory 和 Reflection 支撑 vLLM 参数搜索及 Ascend 算子优化。执行经验可供后续调用检索，Reflection 在授权范围内修订提示、插件和运行中的 Policy。运行时检查修订后激活新版本，并保留已完成工作与经验。

- **LMSysDojo: Building Scalable Analytical Agents for Optimizing LLM Serving Systems**. Google / Dartmouth · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2612.31405v2)] [[项目](https://lmsysdojo.github.io/)] [[详注](docs/catalog.md#lmsysdojo)]<br>
  `模型引导` `搜索进化` `参数学习` `评测反馈` — 在冻结的 vLLM、SGLang 环境中评价部署补丁。迭代 Gap Analysis 先修订可执行的瓶颈预测，再挑选实现，并用实测收益训练分析器。50 路分析在时间留出集达到专家改进幅度的 103.8%。

- **SEIS: Self-Evolving Inference Systems**. UChicago · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.04646v1)] [[项目](https://github.com/nehzux/SEIS)] [[产物](https://github.com/smth-fun/self-evolving-inference-system)] [[详注](docs/catalog.md#seis)]<br>
  `外部 Agent` `搜索进化` `经验记忆` — 为整推理引擎优化提供数值与下游质量验收。新会话继承已接受的 mini-sglang 代码、进展报告与评价，并通过继承式会话和独立尝试的比较，检验继续已有工作的价值。

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. AMD · 项目 · 博客 2026-09. [[代码](https://github.com/AMD-AGI/Hyperloom)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[详注](docs/catalog.md#hyperloom)]<br>
  `外部 Agent` `经验记忆` `搜索进化` — 在隔离分支并行搜索 AMD 推理服务配置与框架改动，用独立实测筛选并复验合并候选。经核验的配方可供后续会话复用。v1.3.0 支持独立基线修复、xDiT 和自定义框架。

- **LLM4LLM: Bridging Kernel Benchmarks and Real Deployment via Closed-Loop Agentic Optimization**. Xidian / ZGC Academy · <a href="https://aclanthology.org/2026.emnlp-main.859/"><img src="assets/venues/emnlp-2026.svg" alt="EMNLP ’26" height="20" align="absmiddle"></a> · 2026-08. [[论文](https://arxiv.org/abs/2608.21836v1)] [[代码](https://github.com/hzeng2000/LLM4LLM)] [[详注](docs/catalog.md#llm4llm)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `评测反馈` — 从实际推理脚本提取带阶段约束的热点任务，通过经验摘要和上下文重启继续搜索。候选内核必须插回模型，检查真实路径是否触发，并以模型内正确性与端到端时延决定是否接受。

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. AMD · arXiv · 2026-06. [[论文](https://arxiv.org/abs/2606.12563v2)] [[详注](docs/catalog.md#arbor)]<br>
  `经验记忆` `搜索进化` — 将配置、框架和内核改动及其失败记录写入优化树与知识账本，据累计证据调整后续搜索顺序。固定代理、工具和评测条件，比较搜索策略如何影响探索路径与系统优化。

- **Autopoiesis: A Self-Evolving System Paradigm for LLM Serving Under Runtime Dynamics**. HKUST / SJTU · arXiv · 2026-04. [[论文](https://arxiv.org/abs/2604.07144v1)] [[详注](docs/catalog.md#autopoiesis)]<br>
  `内置 Agent` `搜索进化` — 把服务策略作为可持续演化的代码，在异步控制平面依据最新运行轨迹改写调度与重调度函数。上一轮策略种群用于热启动，回放选出的改进通过热替换进入服务数据平面。

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. InferMatrixLab · 项目. [[代码](https://github.com/InferMatrixLab/InferRSI)] [[技术说明](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/benchmarks/benchmark-comparison.md)] [[详注](docs/catalog.md#inferrsi)]<br>
  `外部 Agent` `经验记忆` `搜索进化` — 以冻结的质量与性能协议组织推理优化，并复用经审阅的知识。通过准入的托管轮次可保留常驻服务与补丁栈，不适合热更新时回退冷启动。可选复合事务协调多个 vLLM-Omni 阶段的改动，终测仍独立冷启动验收。

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. PegaInfer · 项目. [[代码](https://github.com/pegainfer-project/kern)] [[技术说明](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[产物](https://github.com/xiaguan/kern-bench)] [[详注](docs/catalog.md#kern)]<br>
  `搜索进化` `Harness 进化` — 以可验证 Manifest 暴露推理执行与内核分派，支撑多轮代理优化。真实调用采样与 HTTP 精度门禁支持数值检查，已接受改动随修订简报和回归门槛进入后续轮次。公开限时试验区分搜索过程中的最佳成绩与独立终测结果。

**相关应用：** [Apple GPU Mutex for RSI](docs/catalog.md#apple-gpu-mutex-for-rsi) · [AutoTango](docs/catalog.md#autotango) · [NumericBridge](docs/catalog.md#numericbridge) · [RedRSI-RL](docs/catalog.md#redrsi-rl) · [RSI-Scale](docs/catalog.md#rsi-scale) · [ModelBlaster](docs/catalog.md#modelblaster)

<a id="kernels"></a>

## 内核优化

- **CUDA Performance Agent**. TejasBhat99 · 项目 · 2027-01. [[代码](https://github.com/TejasBhat99/CUDA-Performance-Agent)] [[技术说明](https://github.com/TejasBhat99/CUDA-Performance-Agent/blob/593f9e5332ab1a860ec68d78b4231baa406024284a3f56df87596948c9bdc830/README.md)] [[详注](docs/catalog.md#cuda-performance-agent)]<br>
  `内置 Agent` `搜索进化` `评测反馈` — 让本地代码模型根据 CUDA 编译、数值检查和设备计时反复改写内核，以配对复测决定保留或回退。公开提示、候选和拒收记录，12 项任务的一轮与三轮对照获得相同收益，展示迭代接口可运行但增加尝试未必改善结果。

- **Agent-written tapeless adjoints: a rule-constrained writer-reviewer procedure for hand-style reverse-mode automatic differentiation in C++ and CUDA**. Herts / RWTH Aachen · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.26419v1)] [[代码](https://github.com/greandrew/tad)] [[详注](docs/catalog.md#agent-written-tapeless-adjoints)]<br>
  `外部 Agent` `搜索进化` `评测反馈` `经验记忆` — 用写作者和独立审核者构造、验证并维护 C++ 与 CUDA 反向计算内核。伴随实现与依赖记录供后续改动复用，隐藏检查和故意修改正向代码的实验检验审核与维护流程。

- **Agentic kernels**. WarpRomo · 项目 · 2026-12. [[代码](https://github.com/WarpRomo/agentic-kernels)] [[技术说明](https://github.com/WarpRomo/agentic-kernels/blob/bd8a22ad143dfaf57342cbba0ae0060e3b6bbed1/README.md)] [[详注](docs/catalog.md#agentic-kernels)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 让外部编码 Agent 从最佳内核和经验继续优化，以参考检查、副本噪声对照和交错复测决定保留。新增跨芯片迁移与 PyTorch 调用记录，既展示算子收益，也报告较小的模型收益和较高的代理成本，经验本身的贡献仍待隔离。

- **AMD KernelForge: Long-Horizon GPU Kernel Optimization**. AMD · 项目 · 博客 2026-12. [[代码](https://github.com/AMD-AGI/Hyperloom/tree/e98ad3c675bd42e9618a471faa9be2be5f8c1c8d/src/kernelforge)] [[博客](https://rocm.blogs.amd.com/software-tools-optimization/kernelforge/README.html)] [[详注](docs/catalog.md#amd-kernelforge)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — Hyperloom 的长程内核优化组件，用独立评测保留正确且更快的实现，把候选、失败经验与剖析证据留给后续代理。AMD 在 GLM 5.2 的 21 个算子上各运行 48 小时，相对 AITER 的报告平均加速为 1.50×。

- **ARTISAN: Unlocking LLM Kernel Optimization on Hardware Agents Have Yet to Master**. UCLA / UW–Madison · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.36066v1)] [[详注](docs/catalog.md#artisan)]<br>
  `经验记忆` `Harness 进化` `评测反馈` — 从代理与专家内核的差距中学习诊断工具和优化指南，用新代理的独立优化结果检验并修订知识及检索规则。Trainium 2 上以 10 个练习内核构建知识库，在 40 个未见内核上全部通过验证，相对 NKIPy 加速 1.58×。

- **Ascend KernelForge**. zabr1314 · 项目 · 2026-12. [[代码](https://github.com/zabr1314/ascend-kernel-forge)] [[技术说明](https://github.com/zabr1314/ascend-kernel-forge/blob/d3935efd0f3f520576b3f5e7d1a24224fcdbe366/README.md)] [[详注](docs/catalog.md#ascend-kernel-forge)]<br>
  `搜索进化` `评测反馈` — 为多后端内核代理提供编译诊断、候选自修复与独立评测。可选内置循环继承最佳已验收代码，用失败反馈提出下一候选并保留轨迹。公开 C550 算子账本及 910C 预设候选的真实冷态评测，区分设备测量、模拟演示和自主循环收益。

- **Ascend Mega Kernel Orchestrator**. CANNBot Community · 项目 · 2026-12. [[代码](https://github.com/hicann/cannbot/tree/28911e3bc1c5efcd05f516ee79f7a694bcb946f2/plugins-community/ascend-mega-kernel-orchestrator)] [[技术说明](https://github.com/hicann/cannbot/blob/28911e3bc1c5efcd05f516ee79f7a694bcb946f2/plugins-community/ascend-mega-kernel-orchestrator/README.md)] [[详注](docs/catalog.md#ascend-mega-kernel-orchestrator)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 为昇腾融合算子组织从规格到独立复测的迭代开发。候选设计结合成本估算、流水计划和定向设备实验，并将实测差异交回设计者处理，最终固定版本核查精度与设备耗时。

- **Autonomous GPU Kernel Engineer**. Swanthana08 · 项目 · 2026-12. [[代码](https://github.com/Swanthana08/Autonomous-GPU-Kernel-Engineer)] [[技术说明](https://github.com/Swanthana08/Autonomous-GPU-Kernel-Engineer/blob/ade43878f0b96277dbe802fa957ad1bb40ecbd7c/gpu-kernel-agent/README.md)] [[详注](docs/catalog.md#autonomous-gpu-kernel-engineer)]<br>
  `内置 Agent` `搜索进化` `评测反馈` — 用编译、正确性和 GPU 计时反馈逐轮修改 Triton 内核。当前公开八轮 RMSNorm 报告的最佳候选为最快受测 PyTorch 基线的 1.131×，所附 TinyLlama 记录的 64 token 解码为 1.119×。Softmax 未超越基线，预填充结果受基线漂移影响。

- **CuVerFlo: An Agentic Harness for Generating Formally Verified Rust CUDA Kernels**. U. Dhaka / BUET · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.29125v1)] [[代码](https://github.com/meunaught/CuVerFlo)] [[详注](docs/catalog.md#cuverflo)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 用可反复调用的 Verus 验证器引导编码代理修订 Rust CUDA 内核和证明。冻结规格、PTX 检查及 GPU 参考对照共同把关。在五类 30 个 KernelBench 基础任务上，最佳代理在固定验证预算内全部通过。

- **Kanon: Infrastructure-Level Recursive Self-Improvement for LLM Accelerator Kernels**. InfynAI · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.41831v2)] [[产物](https://github.com/InfynAI-Research/KanonBench)] [[详注](docs/catalog.md#kanon)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 用流水瓶颈反馈、主机候选筛选和可迁移的调度知识库迭代优化 Ascend C 内核。屏蔽同算子知识检索的五轮消融中，知识复用使 910B2C 的 WHM 提高 10.5%，跨代迁移并重调优使 950PR 提高 20.2%。已公开内核与评测产物。

- **KDA: Kernel Design Agents**. NVIDIA / CMU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.38337v1)] [[代码](https://github.com/NVlabs/kda)] [[详注](docs/catalog.md#kda)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 将生产瓶颈转为带输入与数值契约的内核任务，由外部编码代理持续优化，共享 GPU 调度器和隔离裁判负责验收。Humanize 工作流连接任务提取、内核迭代与引擎回接。对照实验分别检验调度设施、Ralph Loop 与专家技能的贡献，B300 服务报告平均 TPOT 加速 1.13–1.42×。

- **KDA Proof Task**. draconitic-labs · 项目 · 2026-12. [[代码](https://github.com/draconitic-labs/kda-proof-task)] [[技术说明](https://github.com/draconitic-labs/kda-proof-task/blob/26da4e3ee2f5e6c894fed8316b7fd12be6c92084/README.md)] [[详注](docs/catalog.md#kda-proof-task)]<br>
  `搜索进化` `评测反馈` — 为 KDA 的 Q8_0 内核优化任务加入执行前 Lean 证明门控，将固定契约、证明诊断和数值计时接入同一裁判。对照提交展示数值测试可能漏掉的越界写，也明确内存安全证明不能替代数值正确性检查。

- **kernel-agent-rsi**. err0r4eve3 · 项目 · 2026-12. [[代码](https://github.com/err0r4eve3/kernel-agent-rsi)] [[技术说明](https://github.com/err0r4eve3/kernel-agent-rsi/blob/16012a71bde66c4bfa6ac21ff2502b2ce5dca237/README.md)] [[详注](docs/catalog.md#kernel-agent-rsi)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 为 GPU 内核代理提供冷态配对评测、独立终验和带来源的经验库。新版同步搜索与终验合同，并让首轮提示反映裁判实测要求。55 场真实模型留出对照显示输出 token 增加，首次提交收益尚无统计显著改善。

- **kernel-factory**. gan3sh500 · 项目 · 2026-12. [[代码](https://github.com/gan3sh500/kernel-factory)] [[技术说明](https://github.com/gan3sh500/kernel-factory/blob/f7e8456852baf12618c22ac5f4d56782ceee99c8/README.md)] [[详注](docs/catalog.md#kernel-factory)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `评测反馈` — 为外部编码 Agent 提供算子缺口发现、候选实现、三模式验证和冷态计时工具。Skill 要求在优化前读取经验、测试后记录新发现，让后续内核复用成功配置与失败教训。公开 L4 内核及模型栈测试，尚无记忆收益消融。

- **KernelFuser: Automating Kernel Fusion with LLM Agents**. Meta / Ohio State · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.21258v1)] [[产物](https://github.com/facebookresearch/ads_model_kernel_library)] [[详注](docs/catalog.md#kernelfuser)]<br>
  `经验记忆` `搜索进化` `模型引导` `评测反馈` — 由历史性能账本筛选融合计划，再让代理生成、测试与迭代调优正反向内核。梯度、参数更新及最强未融合基线共同决定准入，已验证实现可跨运行复用。实验同时报告生产训练收益与融合随形状失效的边界。

- **KernelGym-R1**. arman1o1 · 项目 · 2026-12. [[代码](https://github.com/arman1o1/kernelgym-r1)] [[技术说明](https://github.com/arman1o1/kernelgym-r1/blob/ff3125ae9492ae39fd6408ec31aa428658f8d0c5/README.md)] [[产物](https://huggingface.co/arman1o1/kernelgym-r1-qwen3-4b)] [[详注](docs/catalog.md#kernelgym-r1)]<br>
  `参数学习` `搜索进化` `评测反馈` — 以可调用验证、剖析和 IR 检查工具的多轮环境训练 Triton 优化策略，并比较速度奖励与仅正确性奖励。单 T4 的短程 Dr. GRPO 提高已见算子新形状的通过数，同时暴露冗余启动和量化服务不匹配问题，未带来未见算子的泛化收益。

- **KernelProof**. ahmadmustafaanis · 项目 · 2026-12. [[代码](https://github.com/ahmadmustafaanis/KernelProof)] [[技术说明](https://github.com/ahmadmustafaanis/KernelProof/blob/ff79fe7b18c0f78dec61ed258b26b6b9c01f2735/README.md)] [[详注](docs/catalog.md#kernelproof)]<br>
  `搜索进化` `评测反馈` — 将 Lean 检查器接入有界的模型生成与修复循环，把证明、拒绝或反例反馈给下一次候选。源码模型的精确核验与浮点样本测试分别报告，公开负对照展示容差测试可能漏掉的 RMSNorm 错误。

- **Lightspeed: Trustworthy Feedback for Agentic Improvement Loops, Tested on CUDA Kernel Optimization**. Trinity College Dublin · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.37458v1)] [[详注](docs/catalog.md#lightspeed)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 围绕可信验收组织 CUDA 内核搜索，保留父子谱系并组合独立评判的编辑。主协议使用固定时钟、float64 检查和 3σ 配对检验。另一个 14 任务批次暴露未配对择优、精度变化与设备状态泄漏，强调必须区分实际收益和测量假象。

- **MAGOS: An Autonomous Megakernel Agent for Jointly Optimizing Task Graphs, Operators, and Schedules**. AgiBot / ZJU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.36795v1)] [[代码](https://github.com/AgibotTech/MAGOS)] [[技术说明](https://github.com/AgibotTech/MAGOS/blob/c70fd0c233b01717e02690358f4885ceb590e986/README.md)] [[详注](docs/catalog.md#magos)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 沿设备轨迹追溯等待链，联合修改解码 Megakernel 的任务图、算子和队列调度，并以数值检查和配对重测保留候选。新论文覆盖三代 GPU 的 60 个配置，相对更快的调优 vLLM/SGLang 基线报告解码步加速 1.02–1.45×。

- **MEAKO — Bundle Within, Hand Off Across: Decision Ownership for LLM Kernel Optimization**. CMU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.23217v1)] [[详注](docs/catalog.md#meako)]<br>
  `经验记忆` `搜索进化` — 把内核搜索拆成方向专家与跨方向路由。专家利用私有错误经验、实现谱系和硬件剖析推进局部优化，路由器在搜索停滞时安排交接，避免细碎分工反复丢失优化上下文。

- **QiMeng-KernelAgent: Closing the Feedback-Action Loop for High-Performance Kernel Generation**. ISCAS / ICT CAS · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.18369v2)] [[详注](docs/catalog.md#qimeng-kernelagent)]<br>
  `搜索进化` `评测反馈` — 先用 PlanDSL 与解析性能反馈迭代执行结构，再冻结计划并搜索具体 CUDA 实现。对齐、数值检查和 NCU 分析共同指导后续修订，将结构决策与底层调优分开，减少缺乏方向的反复试错。

- **RSI-Kernel — Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization**. Meituan LongCat / Imperial · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.33075v1)] [[项目](https://tasselszcx.github.io/RSI-Kernel/)] [[详注](docs/catalog.md#rsi-kernel)]<br>
  `经验记忆` `搜索进化` `Harness 进化` `评测反馈` — 把已验收内核、机制证据和冻结搜索策略组织成双层循环。外层将轨迹提炼成条件规则，并在同一批新反馈下比较父策略继承与从根重写。留出 DepthwiseConv2D 上，继承提高 0.60 个基准分数点，总 token 减少 10%。

- **rsi-op-agent**. wangzhao-11a · 项目 · 2026-12. [[代码](https://github.com/wangzhao-11a/rsi-op-agent)] [[技术说明](https://github.com/wangzhao-11a/rsi-op-agent/blob/6f14e2fc5d21e24633e432325853c725487e1838/README.md)] [[详注](docs/catalog.md#rsi-op-agent)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 将多流 Roofline、带作用域的经验记忆和四道设备自检接入算子优化循环。诊断决定继续修复还是放弃当前假设，通过者交外层统计裁判独立终审，采纳结果再回流记忆。已公开实现，候选终测收益仍待记录。

- **VeriTile: Machine-Checked Verification of Triton Kernels with LLM Agents**. Princeton / ETH Zurich · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.23724v1)] [[代码](https://github.com/VeriInfra-Lab/VeriTile)] [[详注](docs/catalog.md#veritile)]<br>
  `搜索进化` `评测反馈` — 为代理生成或改写 Triton 内核提供机器可检查的验证环节。TileProver 根据 Lean 反馈搜索证明并复用引理与策略，区分实数正确性、带显式浮点规则的等价性及反例，避免把有限测试通过直接视为正确性证明。

- **CompoundingKernel: Self-Improving from Zero to First**. Amazon · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.19230v2)] [[产物](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[详注](docs/catalog.md#compoundingkernel)]<br>
  `外部 Agent` `搜索进化` `经验记忆` `Harness 进化` — 在保留内核谱系的搜索外，设置由负责人和辅助代理修复 Harness 的慢速循环。修改经人工批准后在热重启时生效，沿用已有搜索状态。一次修复使每小时评测数量提高至原来的 3.6 倍。

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. Tsinghua / ModelBest · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.04998v1)] [[代码](https://github.com/OpenBMB/ForgeKernel)] [[详注](docs/catalog.md#forgekernel)]<br>
  `外部 Agent` `搜索进化` `经验记忆` — 将已验证的 Attention、MoE 算子晋级为后续代际的参考，同时独立核验并积累硬件优化知识。结合运行内架构重规划与跨运行参考复用，让实现和优化经验共同演进。

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. Snowflake / CMU · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.03517v1)] [[产物](https://github.com/Snowflake-AI-Research/flash-cuda)] [[详注](docs/catalog.md#kernelseek)]<br>
  `外部 Agent` `搜索进化` — 在关键决策点用简短、可验证的优化问题引导编码代理。进化变体结合实现谱系和评测历史提出后续问题，驱动并行变异，并在 Hopper、Blackwell 的 FlashAttention 案例中研究其作用。

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. NVIDIA / UC Berkeley · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.04104v1)] [[代码](https://github.com/ucb-bar/ModelBlaster)] [[详注](docs/catalog.md#modelblaster)]<br>
  `内置 Agent` `经验记忆` — 通过 Actor–Critic 文本反馈，将性能状态、代码变换和实测结果写入长期知识库。经验被复用于内核、子图与整模型优化，并在 CUDA、OpenCL 和 RVV 后端研究跨目标迁移。

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. Ant Group / ZJU · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.18083v1)] [[代码](https://github.com/areal-project/AReaL-RSI)] [[详注](docs/catalog.md#areal-rsi-kernels)]<br>
  `外部 Agent` `Harness 进化` `经验记忆` — 由领导代理协调算子研究，条件化共享记忆保留发现的来源与适用范围。研究轮次之间依据证据审阅并修订角色、知识和技能，在七个 KernelBench 任务上比较并行协作方式。

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. SLAI · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.27588v1)] [[详注](docs/catalog.md#ascendevolve)]<br>
  `搜索进化` `经验记忆` — 将经版本核验的平台证据与任务内实测经验结合，用于 Ascend C 搜索。每次尝试记录硬件机制在具体上下文中的表现，供后续证据筛选、修复与重组使用，并在 53 个算子上开展评价。

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. Huawei · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.31034v1)] [[项目](https://gitcode.com/cann/cannbot-skills)] [[产物](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[详注](docs/catalog.md#cannbot-cake)]<br>
  `外部 Agent` `经验记忆` `Harness 进化` — 结合自适应 DSL 路由与分开的 Ascend 算子生成、进化模式。带版本的执行经验写入 CAKE Book，持续代理依据 CI 证据提出路由、技能和修复更新，经人工审阅后供后续运行复用。

- **EAT — Evolving Agent Teams**. UC Berkeley · <a href="https://neurips.cc/virtual/2026/poster/153181"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-10. [[论文](https://arxiv.org/abs/2610.36848v1)] [[代码](https://github.com/caoshiyi/EAT)] [[详注](docs/catalog.md#evolving-agent-teams)]<br>
  `外部 Agent` `Harness 进化` `经验记忆` — 监督代理诊断算子搜索的停滞原因，重组团队角色、协作方式与知识组织。持久化学习文档、进化历史和算子产物将此前发现传给新团队，支撑突破局部最优的后续探索。

- **Organon : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery**. Huawei · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.33046v1)] [[代码](https://github.com/cheikh025/Organon)] [[详注](docs/catalog.md#organon)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` — 在内核搜索进行时修改代理自身的选择、变异、诊断和协作组件，热替换组件时保留候选种群、谱系与执行历史。四项 KernelBench 实验和修订轨迹展示这种任务内流程自改进。

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. Fluidstack · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.38329v1)] [[产物](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[详注](docs/catalog.md#rngd-kernel-loop)]<br>
  `经验记忆` `搜索进化` — 通过文档核验、微基准和编译错误建立 RNGD NPU 的 Rust DSL 知识。Design Tree 保留整算子设计分支与已验收改动，在持续 12 天的三个 Gemma 解码算子案例中，用反复实机比较指导优化。

- **Skill∞: Recursive Self-Improvement for Agent Skill Optimization**. NUS / CityU · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.35434v1)] [[产物](https://github.com/taowangcheng/Skill-Infinity)] [[详注](docs/catalog.md#skill-infinity)]<br>
  `外部 Agent` `经验记忆` `Harness 进化` — 把内核优化过程写成可更新技能，并让同一代理用该过程改进任务技能与元技能。执行轨迹、独立评审和自主预算分配共同驱动修订，再将改进的元技能复用于后续优化。

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. HKUST / Ant Group · arXiv · 2026-09. [[论文](https://arxiv.org/abs/2609.35140v1)] [[代码](https://github.com/areal-project/AReaL-TIK)] [[详注](docs/catalog.md#areal-tik)]<br>
  `外部 Agent` `搜索进化` — 以优化 IR 关联实现、改动和验证证据，联合优化 RL 的 rollout 与更新算子。保留中间实现供后续分支复用，按位级一致性和时延要求晋级候选，并通过 PPO/GRPO 端到端训练验证。

- **Dream-RSI: Recursive Self-Improvement through Evolving Worlds**. Google / UMD · arXiv · 2026-09. [[论文](https://arxiv.org/abs/2609.14858v2)] [[代码](https://github.com/google-research/dream-rsi)] [[详注](docs/catalog.md#dream-rsi)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` — 把内核搜索留下的发现树作为可复用回放环境，在低成本历史回放中改进分支、并行度和停止策略，再部署到真实搜索。四项 KernelBench 实验分别比较内核性能与搜索所需生成次数。

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. ICT CAS / UCAS · arXiv · 2026-09. [[论文](https://arxiv.org/abs/2609.33074v2)] [[代码](https://github.com/kcxain/KernelZero)] [[详注](docs/catalog.md#kernelzero)]<br>
  `参数学习` — 交替训练生成 Torch 模块的 Proposer 与生成 CUDA/Triton 算子的 Coder，依据编码者当前的薄弱环节提出新任务。正确性感知 GRPO 在正确性可靠后引入性能优化，形成随能力变化的训练课程。

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. Fudan / Huawei · arXiv · 2026-09. [[论文](https://arxiv.org/abs/2609.35568v1)] [[详注](docs/catalog.md#sage)]<br>
  `外部 Agent` `经验记忆` — 按检索经验是否被实际采用及其执行收益分配记忆效用。将跨算子反复有效的规则抽象进有容量限制的常驻记忆，减少重复检索，为低样本 NPU 算子合成持续提供指导。

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. CityU / Huawei · arXiv · 2026-08. [[论文](https://arxiv.org/abs/2608.25570v1)] [[详注](docs/catalog.md#kope)]<br>
  `经验记忆` — 将决策、执行结果和分支经验组织成图，在固定上下文预算下检索，指导后续优化步骤与任务。跨硬件实验表明，经验迁移可能扩大任务覆盖，却降低目标平台上的性能。

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. CityU · arXiv · 2026-07. [[论文](https://arxiv.org/abs/2607.26661v3)] [[详注](docs/catalog.md#agenticcann)]<br>
  `内置 Agent` `搜索进化` — 以人工整理的六层知识体系建立可行的 Ascend C 实现，再随搜索阶段调整算法和实现变异方式。通过编译、精度与计时反馈筛选候选，衔接广泛探索和后续性能收敛。

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. SII / SJTU · arXiv · 2026-06. [[论文](https://arxiv.org/abs/2606.16497v3)] [[代码](https://github.com/GAIR-NLP/daVinci-kernel)] [[详注](docs/catalog.md#davinci-kernel)]<br>
  `参数学习` `经验记忆` — 联合训练共享骨干的技能选择、CUDA/Triton 生成和总结代理。成功轨迹只有在执行验证可重复提速后才转为可复用技能，使模型能力与动态优化技能库共同演进。

- **Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels**. UMich · arXiv · 2026-06. [[论文](https://arxiv.org/abs/2607.24762v1)] [[代码](https://github.com/TheJoshBrod/KernelForge)] [[详注](docs/catalog.md#kernel-forge)]<br>
  `内置 Agent` `搜索进化` — 从未经改写的 PyTorch 模型捕获算子形状、步长与真实输入，通过正确性门控的 MCTS 和父代谱系持续优化 CUDA 内核。按运行时签名分派已接受的替换实现，接回模型执行。

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. AWS / UBC · arXiv · 2026-06. [[论文](https://arxiv.org/abs/2607.20501v1)] [[详注](docs/catalog.md#mkevolve)]<br>
  `搜索进化` — 协同演化复杂 PyTorch 模块的拆分方式及各子模块内核。通过拆分、融合和性能束搜索复用独立验证的子程序，使组合实现可替换，并将正确性或性能变化追踪到具体子模块。

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. TLAIC · 项目 · 2026-05. [[代码](https://github.com/TongmingLAIC/AKO4X)] [[技术说明](https://tongminglaic.github.io/AKO/)] [[项目](https://github.com/TongmingLAIC/AKO4ALL)] [[详注](docs/catalog.md#ako4x)]<br>
  `外部 Agent` `搜索进化` `Harness 进化` — 为持续的单内核优化提供隔离轮次，新子代理读取累积档案。可选的证据门控模式允许代理提出知识、模板与工具修订，经主控审核后在后续轮次启用。

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. ZGC Academy / CAS · <a href="https://aclanthology.org/2026.emnlp-main.531/"><img src="assets/venues/emnlp-2026.svg" alt="EMNLP ’26" height="20" align="absmiddle"></a> · 2026-05. [[论文](https://arxiv.org/abs/2605.29734v2)] [[详注](docs/catalog.md#htam)]<br>
  `内置 Agent` `经验记忆` — 用两层经验图连接全局优化方向、局部具体策略与算子状态转移。执行反馈更新图中的节点和边，结合当前状态与优化历史，从粗到细选择动作并指导 CUDA 代码改写。

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. CUHK / Huawei · arXiv · 2026-05. [[论文](https://arxiv.org/abs/2605.30359v2)] [[详注](docs/catalog.md#kernel-foundry-experts)]<br>
  `搜索进化` `经验记忆` — 将专家引导的检索、诊断与多岛算子进化结合。集中经验库保存可复用优化知识，供后续候选检索，并通过结构化执行反馈和作弊检查，引导搜索获得有效的内核级改进。

- **SkillEvolver: Skill Learning as a Meta-Skill**. BJTU / Tsinghua · arXiv · 2026-05. [[论文](https://arxiv.org/abs/2605.10500v1)] [[代码](https://github.com/THU-AICosmos/skillevolver)] [[详注](docs/catalog.md#skillevolver)]<br>
  `外部 Agent` `经验记忆` `Harness 进化` — 让领域技能经历编写、部署和反馈修订，用真正使用技能的代理轨迹找出缺失知识与错误指导。新代理审计检查过拟合和技能未加载，内核实验以正确性加权速度衡量改进。

- **AdaExplore: Failure-Driven Adaptation and Diversity-Preserving Search for Efficient Kernel Generation**. CMU / UW · <a href="https://cmu-l3.github.io/colm-2026/"><img src="assets/venues/colm-lla-workshop-2026.svg" alt="COLM LLA Workshop ’26" height="20" align="absmiddle"></a> · 2026-04. [[论文](https://arxiv.org/abs/2604.16625v3)] [[代码](https://github.com/StigLidu/AdaExplore)] [[项目](https://stiglidu.github.io/AdaExplore/)] [[详注](docs/catalog.md#adaexplore)]<br>
  `内置 Agent` `经验记忆` `搜索进化` — 将合成任务中的编译、运行失败提炼为跨任务规则记忆，再用树搜索交替执行局部修改和结构重生成。通过记忆与搜索消融、跨 GPU 迁移检验经验复用如何改善 Triton 内核优化。

- **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants**. CausalFlow / HKUST · <a href="https://doi.org/10.1145/3830418.3843902"><img src="assets/venues/sosp-2026.svg" alt="SOSP ’26" height="20" align="absmiddle"></a> · 2026-04. [[论文](https://arxiv.org/abs/2604.18616v2)] [[详注](docs/catalog.md#ave)]<br>
  `外部 Agent` `搜索进化` `Harness 进化` `经验记忆` `评测反馈` — 将数据流不变量与可更新的规划提示词结合。每轮根据实测结果生成文本批评并修改下一轮提示词，静态检查约束语义错误。消融实验检验提示词自适应对内核优化的贡献。

- **CuTeGen: An LLM-Based Agentic Framework for Generation and Optimization of High-Performance GPU Kernels using CuTe**. U of T / Standard Kernel · arXiv · 2026-04. [[论文](https://arxiv.org/abs/2604.01489v2)] [[代码](https://github.com/taratt/cutegen)] [[详注](docs/catalog.md#cutegen)]<br>
  `内置 Agent` `搜索进化` `评测反馈` — 围绕 CuTe 内核建立生成、验证和修补流程，在结构优化之后再引入 profiling 反馈。通过 209 项 KernelBench 任务及反馈时机消融，研究表示方式和性能诊断如何影响迭代内核优化。

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. RightNow AI · arXiv · 2026-03. [[论文](https://arxiv.org/abs/2603.21331v1)] [[代码](https://github.com/RightNow-AI/autokernel)] [[详注](docs/catalog.md#autokernel)]<br>
  `外部 Agent` `搜索进化` — 剖析整模型热点，按耗时贡献安排优化预算，在测量、保留或回退循环中演进 Triton/CUDA 实现。五阶段正确性检查覆盖形状、数值稳定性、确定性和边界情况，通过后才记录候选加速。

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. NVIDIA · <a href="https://nips.cc/virtual/2026/poster/153311"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-03. [[论文](https://arxiv.org/abs/2603.24517v2)] [[详注](docs/catalog.md#avo)]<br>
  `搜索进化` — 读取实现谱系与执行反馈，持续进行高性能算子的变异、修复和验证。长程监督在搜索停滞时重定向探索，并初步研究跨谱系共享，让有价值的实现启发其他分支。

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. SJTU · <a href="https://proceedings.mlr.press/v306/zheng26h.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-03. [[论文](https://arxiv.org/abs/2603.10846v1)] [[项目](https://evokernel.zhuo.li/)] [[详注](docs/catalog.md#evokernel)]<br>
  `经验记忆` — 为冷启动起草和性能优化阶段分别学习记忆检索价值，用执行反馈更新 Q 值。经验在 Ascend C 算子任务间共享，使后续生成能够选择适合当前阶段的示例与策略。

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. Shanghai AI Lab / Fudan · arXiv · 2026-03. [[论文](https://arxiv.org/abs/2603.28342v2)] [[产物](https://github.com/sgl-project/sglang/pull/20778)] [[详注](docs/catalog.md#kernel-smith)]<br>
  `内置 Agent` `搜索进化` `参数学习` — 将质量—多样性算子搜索与编译、正确性及性能反馈结合。另以高收益且保持正确性的改动构建 SFT/RL 训练信号，增强进化循环中的局部改写，并分别评测 NVIDIA Triton 与 MetaX Maca 后端。

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. Meta · 项目 · 博客 2026-03. [[代码](https://github.com/meta-pytorch/KernelAgent)] [[博客](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[详注](docs/catalog.md#kernelagent)]<br>
  `内置 Agent` `经验记忆` — 通过硬件剖析和多代理协作优化 Triton 算子，将改动效果、性能诊断与失败原因写成结构化反思。任务内跨轮共享这些记录，供后续代理调整优化方向。

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. Beihang / Zhejiang Lab · arXiv · 2026-03. [[论文](https://arxiv.org/abs/2603.10085v3)] [[代码](https://github.com/0satan0/KernelMem)] [[详注](docs/catalog.md#kernelclaw)]<br>
  `内置 Agent` `经验记忆` — 将静态专家知识与动态的修复、优化及失败记忆结合。规划代理跨轮读取任务内轨迹，减少重复失败和低收益尝试，协调 GPU 算子的正确性修复与性能调优。

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. Intel · <a href="https://proceedings.mlr.press/v306/wiedemann26a.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-03. [[论文](https://arxiv.org/abs/2603.12440v2)] [[代码](https://github.com/intel/kernelfoundry)] [[详注](docs/catalog.md#kernelfoundry-isl)]<br>
  `搜索进化` `Harness 进化` — 用算子行为维度构建 MAP-Elites 档案，从搜索轨迹协同演化生成提示，并按输入与硬件调节模板参数。在 Intel SYCL 和 NVIDIA CUDA 上评价，结合多样性保留与参数调优维持探索。

- **CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation**. ByteDance / Tsinghua AIR · arXiv · 2026-02. [[论文](https://arxiv.org/abs/2602.24286v1)] [[项目](https://cuda-agent.github.io/)] [[产物](https://github.com/BytedTsinghua-SIA/CUDA-Agent)] [[详注](docs/catalog.md#cuda-agent)]<br>
  `参数学习` `搜索进化` — 在技能引导的编译、验证与剖析环境中训练多轮 CUDA 优化代理。分阶段代理式 RL 通过反复工具交互学习改进策略，执行奖励分别检验相对 eager 与 torch.compile 的有效收益。

- **Dr. Kernel: Reinforcement Learning Done Right for Triton Kernel Generations**. HKUST / TikTok · arXiv · 2026-02. [[论文](https://arxiv.org/abs/2602.05885v2)] [[代码](https://github.com/hkust-nlp/KernelGYM)] [[详注](docs/catalog.md#dr-kernel)]<br>
  `参数学习` `评测反馈` — 在 KernelGYM 中训练多轮 Triton 优化策略，用 TRLOO 处理逐轮奖励归因，并以瓶颈剖析奖励和拒绝采样抑制低影响优化。消融实验分别检查裁判可靠性、训练稳定性和串行改进能力。

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. UC Berkeley · arXiv · 2026-02. [[论文](https://arxiv.org/abs/2602.19128v2)] [[代码](https://github.com/caoshiyi/K-Search)] [[详注](docs/catalog.md#k-search)]<br>
  `内置 Agent` `模型引导` `搜索进化` — 根据内核执行结果校准任务内的内在世界模型，修订后续规划使用的判断与前沿优先级。通过分离算法计划和局部实现，在复杂 GQA、MLA 与 MoE 内核上支持非单调的结构探索。

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. NVIDIA / UC Berkeley · arXiv · 2026-02. [[论文](https://arxiv.org/abs/2602.14293v1)] [[代码](https://github.com/NVlabs/KernelBlaster)] [[详注](docs/catalog.md#kernelblaster)]<br>
  `内置 Agent` `经验记忆` — 将 CUDA 性能状态、代码变换和实测结果积累到长期知识库，供后续任务检索。代理据此在上下文中调整优化策略，研究经验在不同算子与 GPU 代际之间的复用。

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. Meta · <a href="https://ieeexplore.ieee.org/abstract/document/11617429"><img src="assets/venues/isca-2026.svg" alt="ISCA ’26" height="20" align="absmiddle"></a> · 2025-12. [[论文](https://arxiv.org/abs/2512.23236v4)] [[博客](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[详注](docs/catalog.md#kernelevolve)]<br>
  `经验记忆` `搜索进化` — 保留内核搜索节点与诊断报告，指导异构加速器上的后续优化。官方技术报告另描述将成功策略提炼为技能供后续会话复用，论文则评价算子及生产推荐工作负载。

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. Stanford / AWS · <a href="https://proceedings.mlsys.org/paper_files/paper/2026/hash/0f8426558905746fc38da5e335700aec-Abstract-Conference.html"><img src="assets/venues/mlsys-2026.svg" alt="MLSys ’26" height="20" align="absmiddle"></a> · 2025-11. [[论文](https://arxiv.org/abs/2511.15915v2)] [[代码](https://github.com/zhang677/AccelOpt)] [[项目](https://ppl.stanford.edu/accelopt.html)] [[详注](docs/catalog.md#accelopt)]<br>
  `内置 Agent` `经验记忆` — 从实测的慢快算子对中提炼可复用优化策略，写入长期记忆，供后续任务检索并指导候选生成。以 AWS Trainium 上的 NKIBench 研究跨任务经验累积的作用。

- **CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization**. UMN · arXiv · 2025-10. [[论文](https://arxiv.org/abs/2511.01884v2)] [[代码](https://github.com/OptimAI-Lab/CudaForge)] [[详注](docs/catalog.md#cudaforge)]<br>
  `内置 Agent` `搜索进化` `评测反馈` — 用 Coder 与 Judge 分离内核生成和性能诊断，先检查正确性，再将 Nsight Compute 指标归纳成一个主要瓶颈。后续轮次仅携带上一版代码和最新反馈，选择最快的正确候选。

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. CityU · arXiv · 2025-10. [[论文](https://arxiv.org/abs/2510.03760v2)] [[项目](https://github.com/pgg3/EvoEngineer)] [[详注](docs/catalog.md#evoengineer)]<br>
  `搜索进化` — 从预置 C++/CUDA 实现出发，按实测性能维护候选种群，通过分层遍历选择变异分支。在 91 个深度学习算子上控制每任务搜索预算，比较正确性、加速与 token 成本。

- **ReGraphT — From Large to Small: Transferring CUDA Optimization Expertise via Reasoning Graph**. ICT CAS · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/c4e40d310af1be55f2c0f32cb16a9a16-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-10. [[论文](https://arxiv.org/abs/2510.19873v1)] [[代码](https://github.com/blacknickwield/ReGraphT)] [[详注](docs/catalog.md#regrapht)]<br>
  `经验记忆` `搜索进化` — 把大模型的 CUDA 优化轨迹组织为可复用推理图，帮助小模型选择多步优化策略。MCGS 用逐步编译、正确性和性能回报引导图搜索，在 CUDAEval 与 ParEval 上检验策略迁移。

- **STARK: Strategic Team of Agents for Refining Kernels**. Meta / Duke · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/229608737599da1f292d4cf5a18c99f0-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-10. [[论文](https://arxiv.org/abs/2510.16996v1)] [[详注](docs/catalog.md#stark)]<br>
  `内置 Agent` `经验记忆` `搜索进化` — 用规划、编码、调试代理共同维护内核搜索树，将优化指令锚定到具体代码位置，并为各角色选择相关历史。探索策略限制根节点重复扩展、剪除失败分支，利用执行反馈选择后续候选。

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. CityU · arXiv · 2025-09. [[论文](https://arxiv.org/abs/2509.14265v1)] [[代码](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[详注](docs/catalog.md#eok)]<br>
  `内置 Agent` `搜索进化` — 从算子库开发历史提炼可复用优化思路，再用性能反馈共同筛选、变异思路与 RISC-V 代码种群。结合检索到的 RISC-V 背景指导并行探索，面向参考实现稀缺的平台开展优化。

- **CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning**. Ornith · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/c94bbbef466ab1b2cfa100e41413b3a8-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[论文](https://arxiv.org/abs/2507.14111v13)] [[产物](https://github.com/ornith-ai/CUDA-L1)] [[详注](docs/catalog.md#cuda-l1)]<br>
  `经验记忆` `参数学习` — 将自生成且通过验证的代码用于对比式 RL，执行得分同时更新策略和后续提示的样例库。模型比较有效与无效变体形成优化假设，再生成并测试新实现，结果采用修订后的计时协议。

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. UC Berkeley / Stanford · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/0e9e708b6f48e14fd0ac29e167413f76-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[论文](https://arxiv.org/abs/2507.19457v2)] [[项目](https://github.com/gepa-ai/gepa)] [[产物](https://github.com/gepa-ai/gepa-artifact)] [[详注](docs/catalog.md#gepa-kernels)]<br>
  `Harness 进化` — 利用编译与执行反馈反思、选择并组合高价值提示，更新内核生成代理的指令。论文的内核实验面向 AMD NPU 向量利用率与 NVIDIA CUDA 性能开展提示搜索。

- **Kevin: Multi-Turn RL for Generating CUDA Kernels**. Stanford / Cognition · <a href="https://proceedings.iclr.cc/paper_files/paper/2026/hash/86ba836d4c5dd859d795a172911745e2-Abstract-Conference.html"><img src="assets/venues/iclr-2026.svg" alt="ICLR ’26" height="20" align="absmiddle"></a> · 2025-07. [[论文](https://arxiv.org/abs/2507.11948v1)] [[博客](https://cognition.com/blog/kevin-32b)] [[产物](https://huggingface.co/cognition-ai/Kevin-32B)] [[详注](docs/catalog.md#kevin)]<br>
  `参数学习` `搜索进化` — 将多轮内核改写训练为可复用策略，每轮保留候选代码、推理摘要和执行反馈，用后续收益为早期尝试分配奖励。对比实验检查这种训练能否提升串行自修正能力，而不只增加独立采样。

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. Google DeepMind · arXiv · 2025-06. [[论文](https://arxiv.org/abs/2506.13131v1)] [[博客](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[详注](docs/catalog.md#alphaevolve)]<br>
  `内置 Agent` `搜索进化` — 将程序进化搜索用于 Gemini 训练内核、注意力 IR 与 Borg 调度。论文报告训练内核改进进入代理底层模型的训练计算栈，提供了计算栈反哺的实际应用与部署证据。

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. OpenEvolve · 项目 · 博客 2025-06. [[代码](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[博客](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[项目](https://github.com/algorithmicsuperintelligence/openevolve)] [[详注](docs/catalog.md#openevolve-metal)]<br>
  `内置 Agent` `搜索进化` — 通过候选档案和岛屿种群演化 Metal 注意力算子，用数值与性能反馈选择父代。修正评测后，文档记录的 25 轮示例中，最佳内核仍比 MLX 基线慢 3.2%。

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. Stanford · <a href="https://proceedings.mlr.press/v267/zhang25at.html"><img src="assets/venues/icml-2025.svg" alt="ICML ’25" height="20" align="absmiddle"></a> · 2025-02. [[论文](https://arxiv.org/abs/2502.02534v2)] [[代码](https://github.com/zhang677/PCL-lite)] [[博客](https://zhang677.github.io/blog_md/aspl.html)] [[详注](docs/catalog.md#aspl-agent)]<br>
  `内置 Agent` `经验记忆` — 面向架构专用机器学习算子库，用功能正确性筛选可复用实现，再去重、分层组织为示例。后续未解决或新增任务读取这些示例，逐轮积累成功经验。

**相关应用：** [Anydev-Auto](docs/catalog.md#anydev-auto) · [Armil](docs/catalog.md#armil) · [AutoTango](docs/catalog.md#autotango) · [GEAK v5](docs/catalog.md#geak) · [GPU Speedrun](docs/catalog.md#gpu-speedrun) · [HyperInfraRSI](docs/catalog.md#hyperinfrarsi) · [P102-3GPU Qwen4](docs/catalog.md#p102-multi-agent-inference) · [RSI-Infra](docs/catalog.md#rsi-infra-cui) · [Spark RSI](docs/catalog.md#spark-rsi) · [ARSI · Infra](docs/catalog.md#arsi-infra) · [InfraRSI](docs/catalog.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.md#researchboost-agent) · [Hyperloom](docs/catalog.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.md#cake-compiler) · [Arbor](docs/catalog.md#arbor) · [kern](docs/catalog.md#kern)

<a id="compilers"></a>

## 编译优化

- **AGEN-Compiler: An Agent-Assisted Meta-Compiler for Neural Network Accelerators**. Stanford / NVIDIA Research · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.29913v1)] [[详注](docs/catalog.md#agen-compiler)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 让编码代理构建可复用的加速器编译器组件，再由共享分析核心为新工作负载搜索映射。Gemmini 上 ResNet-18 平均比逐项生成代码快 1.40×。Trainium2 实验展示经专家指导后对新形状和模型的复用。

- **Agentic Compute Proofs**. WarpRomo · 项目 · 2026-12. [[代码](https://github.com/WarpRomo/agentic-compute-proofs)] [[技术说明](https://github.com/WarpRomo/agentic-compute-proofs/blob/6d4673173b8560fefffcce3d21fd60a8467e16d6/README.md)] [[详注](docs/catalog.md#agentic-compute-proofs)]<br>
  `搜索进化` `评测反馈` — 结合数值反例搜索、Lean 证明修改和独立检查，为编译优化提供反馈。新版已有优化 Agent 主动提问并据答修改的案例，但两条模拟反例未在真实 NPU 复现。数学保证、真机验证与反馈收益分别记录。

- **KCert: A Verified Optimizing Compiler for GPU Kernels**. UT Austin · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.18795v1)] [[详注](docs/catalog.md#kcert)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 让代理搜索经 Rocq 证明的 MLIR Pass 组合，以分层验证淘汰无效序列，再实测保留高性能候选。搜索暴露缺失优化时，可先验证收益、证明新变换并扩充跨任务 Pass 库，将可复用的正确性保证带入后续搜索。

- **SNLIR: Can Repair Dependencies Guide Schedule Search in LLM-Assisted GPU Programming?** Youngstown State / Penn State · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.48983v1)] [[详注](docs/catalog.md#snlir)]<br>
  `搜索进化` `模型引导` `评测反馈` — 用结构化中间表示跟踪 GPU 调度决策与产物依赖，在执行反馈后局部修复，并研究如何据此选择下一次搜索。对照表明，减少重生成范围不一定改善优化结果，修复所需的依赖信息与分配设备评测预算所需的证据应分别检验。

- **Conjugate Compilation: Self-Improving Agentic Co-Compilation for Speculative Decoding**. UCSD / MIT · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.25012v1)] [[详注](docs/catalog.md#conjugate-compilation)]<br>
  `搜索进化` `评测反馈` — 围绕 Draft 与 Target 的共同执行搜索跨模型编译计划，用 MCTS 保留计划与奖励，并把编译诊断、局部内核门控和完整轮次配对计时反馈给后续提案，避免仅按孤立内核收益选计划。

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. NVIDIA / CMU · arXiv · 2026-08. [[论文](https://arxiv.org/abs/2608.12629v1)] [[产物](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[详注](docs/catalog.md#cake-compiler)]<br>
  `搜索进化` `Harness 进化` — 协同演化 GPU 算子、有类型 IR、编译支持与静态验证规则。新算子移植暴露缺失抽象或编译失败，推动编译器改动，经算子集回归检查后再支撑后续内核搜索。

- **QiMeng-NeuComBack: Self-Evolving Translation from IR to Assembly Code**. ICT CAS · <a href="https://proceedings.neurips.cc/paper_files/paper/2025/hash/f7b1906009df59a3a5b186c3b87f89ab-Abstract-Conference.html"><img src="assets/venues/neurips-2025.svg" alt="NeurIPS ’25" height="20" align="absmiddle"></a> · 2025-11. [[论文](https://arxiv.org/abs/2511.01183v1)] [[代码](https://github.com/QiMeng-IPRC/QiMeng-NeuComBack)] [[详注](docs/catalog.md#qimeng-neucomback)]<br>
  `内置 Agent` `Harness 进化` — 从 LLVM IR 到汇编的自调试轨迹中提炼规则，逐批修订编译提示，再用选定提示指导代码生成和迭代优化。通过留出程序、跨数据集迁移及两种指令集实验检验提示演化对神经编译的作用。

- **REASONING COMPILER: LLM-Guided Optimizations for Efficient Model Serving**. UCSD · <a href="https://nips.cc/virtual/2025/poster/120162"><img src="assets/venues/neurips-2025.svg" alt="NeurIPS ’25" height="20" align="absmiddle"></a> · 2025-06. [[论文](https://arxiv.org/abs/2506.01374v5)] [[代码](https://github.com/Anna-Bele/REASONING_COMPILER)] [[详注](docs/catalog.md#reasoning-compiler)]<br>
  `内置 Agent` `搜索进化` — 让 LLM 根据程序及祖先变换记录提出 TVM 调度，用成本模型引导的 MCTS 复用搜索前缀。选中候选进入实际编译测量，结果保留在调优状态和数据库中，用于后续搜索与停止判断。

<a id="training"></a>

## 训练系统

- **AutoTango**. zhouhuaman · 项目 · 2026-12. [[代码](https://github.com/zhouhuaman/AutoTango)] [[技术说明](https://github.com/zhouhuaman/AutoTango/blob/eb68715f69656320f26746e2f2d066db56129762/README.md)] [[详注](docs/catalog.md#autotango)]<br>
  `经验记忆` `搜索进化` `模型引导` `评测反馈` — 以统一 IR、分层验证和带证据等级的经验库组织 Ascend 训练执行优化，并扩展到 Serving 与在线 RL。候选先经仿真和可选执行拦截，真机回执另行校准。公开多代搜索与报告，但部分原始实测回执尚未公开。

- **ENIGMA: Equivalent but Non-Isomorphic Computational Graphs for Model Training Acceleration -- LLM-Guided Optimization of Step Time, Peak Memory, and Numerical Error**. NYIT · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.38482v1)] [[详注](docs/catalog.md#enigma-training)]<br>
  `搜索进化` `评测反馈` — 以完整训练状态转移为约束，指导 LLM 搜索等价但结构不同的更新图，跨前向、反向和优化器重排依赖、布局与张量生命周期。候选按完整状态误差、显存和训练步耗时筛选。单张 RTX A6000 上六类模型的 83 次计时对照中，相对编译基线中位数加速 1.408×。

- **GPU Speedrun: Automated GPU Experiment Loops for Coding Agents**. bangzhehuang · 项目 · 2026-12. [[代码](https://github.com/bangzhehuang/gpu-speedrun)] [[技术说明](https://github.com/bangzhehuang/gpu-speedrun/blob/b14186b8beb6b5ad12de6b9955d2fa311d59e443/README.md)] [[产物](https://github.com/bangzhehuang/modded-nanogpt/tree/fc772cfb7ba811c417d8c83e88ffb8defc417359/records/track_1_short/2026-12-13_H100Kernels)] [[详注](docs/catalog.md#gpu-speedrun)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 让编码 Agent 设计实现族，由脚本批量生成、校验、测量和变异候选，把逐候选推理移出实验内循环。经筛选的内核与执行调度在完整训练中联合复验，公开 nanoGPT 案例报告同一 8×H100 节点平均训练计时缩短 5.07%。

- **HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training**. PCL / Huawei · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.05885v1)] [[详注](docs/catalog.md#hyperinfrarsi)]<br>
  `经验记忆` `Harness 进化` `评测反馈` — 以固定工作量下的完整训练更新计时为准，先核对数值行为和实际执行路径，再保留代码或配置改进。跨任务积累版本化经验和可执行检查，用固定检查集对比库版本来验证复用价值。

- **IterSim: Rethinking Training Simulation in the Agent Era**. WILL / Tsinghua · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.21875v1)] [[详注](docs/catalog.md#itersim)]<br>
  `外部 Agent` `经验记忆` `模型引导` `评测反馈` — 为代理调优分布式训练提供单 GPU 性能反馈，按改动类型复用内核测量或链路参数，并以误差界决定补测与升级验证。真实 32 卡实验检验了反馈速度如何影响搜索进展，而非仅比较模拟精度。

- **NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale**. CUHK-Shenzhen / SLAI · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.41334v1)] [[代码](https://github.com/FreedomIntelligence/NumericBridge)] [[项目](https://numericbridge.com/)] [[详注](docs/catalog.md#numericbridge)]<br>
  `经验记忆` `搜索进化` `评测反馈` — 在锁定的原始工作负载上迭代定位和修复 GPU/NPU 执行数值差异，覆盖推理、SFT 与 RL。代理检索共享案例、逐项试改，局部回归通过后仍须复验完整工作负载。社区经验经维护者审阅后供后续调查重测。

- **RedRSI-RL: Recursive Self-Improvement of Post-Training Infrastructure via Memory-Driven Evolving Workflows and Runtime Co-Design**. Xiaohongshu / SJTU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.18215v1)] [[代码](https://github.com/redai-studio/RedRSI-RL)] [[技术说明](https://github.com/redai-studio/RedRSI-RL/blob/ad8ba7bac6747e849553eeb49ab87dcdd6450c6e/README.md)] [[详注](docs/catalog.md#redrsi-rl)]<br>
  `外部 Agent` `经验记忆` `搜索进化` `Harness 进化` — 把后训练优化经验与可变工作流 DAG 结合，依据 GPU 等待、改动冲突和验证结果调整多 Agent 分工与搜索阶段。通过隔离工作区、分层验收和配套 Relax 热调优接口，联合改进训练、rollout 与同步路径，并将有效经验用于后续运行。

- **RSI-CCL: Cognitive Multi-Agent Synthesis with Gated Recursive Self-Improvement for Heterogeneous Collective Communication**. Zhiyuan-Kang · 项目 · 2026-12. [[代码](https://github.com/Zhiyuan-Kang/RSI-CCL)] [[技术说明](https://github.com/Zhiyuan-Kang/RSI-CCL/blob/1a8ca902d5a55711e287ae97ecd511a6283c5fa7/README.md)] [[详注](docs/catalog.md#rsi-ccl)]<br>
  `内置 Agent` `经验记忆` `搜索进化` `评测反馈` — 用内层多角色搜索构造 AllGather/AllReduce 调度，从符号约束和可选 SimAI/ns-3 回放取得反馈。外层把轨迹提炼为带适用条件的策略卡，经隔离反驳、配对门控与留一剔除后供后续任务使用。公开代码包含真实模型接口与离线模式。

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. InfraRSI Team · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.11558v1)] [[代码](https://github.com/TokenRhythm/InfraRSI)] [[详注](docs/catalog.md#infrarsi)]<br>
  `经验记忆` `搜索进化` `模型引导` — 联合搜索分布式训练的配置、算子和通信方案，用运行时间、OOM 与验证反馈修正在线先验及时间、内存模型。在冻结的工作负载协议下，结合跨硬件经验库指导后续试验。

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. DAGroup-PKU · 项目 · 2026-10. [[代码](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[博客](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[技术说明](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[详注](docs/catalog.md#researchboost-agent)]<br>
  `外部 Agent` `搜索进化` `评测反馈` — 在冻结裁判下支撑持续的训练代码优化。代理剖析热点、从保留的最佳实现继续改写，并独立复验最终候选。提供持久运行证据、会话恢复及多个真实训练工作负载的社区集成。

**相关应用：** [Armil](docs/catalog.md#armil) · [DeciTrain](docs/catalog.md#decitrain)

<a id="scheduling"></a>

## 资源调度

- **Apple GPU Mutex for RSI**. WindChimeRan · 项目 · 2026-12. [[代码](https://github.com/WindChimeRan/apple_gpu_mutex_for_rsi)] [[技术说明](https://github.com/WindChimeRan/apple_gpu_mutex_for_rsi/blob/f54a3514a88a293d2bf2f66814ed6bf3b2b3462a/README.md)] [[详注](docs/catalog.md#apple-gpu-mutex-for-rsi)]<br>
  `Harness 进化` `评测反馈` — 让同一台 Apple Silicon 主机上的多个编码代理轮流测量 Metal 内核和服务，减少并行试验争用同一 GPU。共享状态与历史记录显示谁在测、为何测试及何时可用，服务进程和端口按试验隔离。项目提供 vLLM-Metal 冒烟记录。

- **DeciTrain: Scheduling Decentralized LLM Training with Specialized Decision Models**. ZJU · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.28692v1)] [[详注](docs/catalog.md#decitrain)]<br>
  `经验记忆` `评测反馈` — 为异构 GPU 集群选择训练作业放置和并行配置。用同工作量、相近背景负载的实测回放持续校准模型调用及采纳规则。八节点实测中，通信密集和动态负载的平均作业完成时间相对各自强基线分别缩短 15.5% 和 13.0%。

- **RSI-Scale: Evolving Agentic Data Synthesis Systems at Scale in Minutes**. ByteDance Seed / UVA · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.40527v1)] [[详注](docs/catalog.md#rsi-scale)]<br>
  `搜索进化` `模型引导` `评测反馈` — 让服务模型根据 CPU 仿真诊断改写自身集群的准入、路由和预填充/解码调度代码。多岛搜索保留历史策略，以未见流量顺序复验候选，再在线切换并支持回滚。一次演化迭代约需 1.5–2.2 分钟。

- **Agentic CPU-GPU Scheduling for Heterogeneous AI Workloads**. Brown · arXiv · 2026-07. [[论文](https://arxiv.org/abs/2607.22242v1)] [[详注](docs/catalog.md#agentic-cpu-gpu-scheduling)]<br>
  `内置 Agent` `模型引导` — 研究实测反馈如何指导 AI 工具的 CPU/GPU 放置。监控器更新时延估计，并通过迁移和交换探测补充显存受限时的可行方案，让 LLM 在后续轮次修正决策，在 13 个四工具场景中检验反馈到规划的作用。

**相关应用：** [AlphaEvolve · Infra](docs/catalog.md#alphaevolve)

<a id="evaluation"></a>

## 评测基准

- **Ascend Qwen3.8 Inference RSI**. VinciJL · 项目 · 2026-12. [[代码](https://github.com/VinciJL/ascend-qwen38-infer-rsi)] [[技术说明](https://github.com/VinciJL/ascend-qwen38-infer-rsi/blob/5bf559c0e3d17622f41c1d5491e93c9645b9c166/README.md)] [[详注](docs/catalog.md#ascend-qwen38-infer-rsi)]<br>
  `评测反馈` — 为双卡 Ascend 上的 Qwen3.8 推理优化提供固定评测器与保留、回滚规约。三次吞吐计时配合正确性门控，约束代理只改引擎、内核和执行配置。当前公开基线与评测代码，尚无 Agent 优化轨迹或完整父任务包。

- **Ascend Qwen3.8 Training RSI**. VinciJL · 项目 · 2026-12. [[代码](https://github.com/VinciJL/ascend-qwen38-train-rsi)] [[技术说明](https://github.com/VinciJL/ascend-qwen38-train-rsi/blob/4d5f3348acdb48c9449b6c8a74f65766dda39f3f/README.md)] [[详注](docs/catalog.md#ascend-qwen38-train-rsi)]<br>
  `评测反馈` — 为双卡 Ascend 上的 LoRA 训练执行优化提供固定工作负载、步时反馈和独立确认规约。代理可调整算子、分片与通信，但须保持训练数学与输入不变。当前发布基线和评测脚本，八步测量不能替代长期训练等价验证。

- **Auto-KForge — Beyond Speedups: Capability, Correctness, and Coverage in Agentic Kernel Generation**. Gimlet Labs · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.15895v1)] [[详注](docs/catalog.md#auto-kforge-analysis)]<br>
  `评测反馈` — 从硬件上限达成率、数值合约和形状覆盖分析 Auto-KForge 的生产内核搜索。共享谱系与剖析反馈指导后续修改，全案例正确性和几何平均计时约束单形状投机。实际失败案例揭示高提速分数掩盖的输入范围与部署问题。

- **C2A-Kernel-Bench: Benchmarking Continuous Kernel Evolution for CUDA-to-Ascend Migration**. ZJU / UCAS · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.44332v1)] [[代码](https://github.com/TinyTigerPan/C2A-Kernel-Bench)] [[项目](https://tinytigerpan.github.io/c2a-kernel-bench-web)] [[详注](docs/catalog.md#c2a-kernel-bench)]<br>
  `评测反馈` — 以生产 CUDA/Triton 算子为起点，在单卡或四卡 Ascend 上评测迁移后的持续优化。固定预算、最佳候选封存和退出后盲测将首次正确与后续性能进步分开，前四名模型在最终通过任务上继续获得 2.41–4.05 倍加速。

- **The Exploration Cost of Feedback — Feedback Is Not a Free Lunch: The Exploration Cost of Auxiliary Information in Agentic Algorithm Discovery**. Georgia Tech / MSR · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.36306v1)] [[详注](docs/catalog.md#feedback-exploration-cost)]<br>
  `评测反馈` — 研究真实诊断如何影响模拟数据中心控制程序的迭代搜索，控制对象包括负载延后执行、储能和冷却。五个模型的最强百次提交轨迹在持续诊断下均探索更少新依赖、得到更低分数。从相同历史撤去诊断的对照说明，精细反馈也可能压缩后续探索。

- **Guidance Agent for GPU Kernel Optimisation**. redbluetulip · 项目 · 2026-12. [[代码](https://github.com/redbluetulip/kernel-agent)] [[技术说明](https://github.com/redbluetulip/kernel-agent/blob/f2f811190a0e78cbc9bb0dd4729da46cea342ab2/README.md)] [[详注](docs/catalog.md#guidance-agent-gpu-kernels)]<br>
  `评测反馈` — 以同一个 GDN 内核搜索状态为起点，对比两种一次性人工提示如何改变后续搜索。在 RTX 4060 Laptop GPU 上独立复测两组入选实现，三轮交错比较的配对速度比为 1.304×。公开仓库提供轨迹和 CPU 原型。

- **Making Heterogeneity Count: Agentic Design-Space Exploration for AI and HPC Systems**. UIUC / ANL · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.39325v1)] [[详注](docs/catalog.md#heterogeneity-agent-dse)]<br>
  `评测反馈` — 用校准的分析评价器研究 LLM 对训练、推理和 AI–HPC 资源配置的迭代搜索，检查功率、设备兼容性和互联约束。更完整的模型将同代异构优势估计从 34% 降至 1.3%。118 次代理运行与随机搜索对照揭示，可信反馈和搜索能力必须分别评价。

- **HotSwap-Bench**. grandolantow · 项目 · 2026-12. [[代码](https://github.com/grandolantow/hotswap-bench)] [[技术说明](https://github.com/grandolantow/hotswap-bench/blob/1e767e1f5702919a6c16b3e558a6c2d4f8db1acb/README.md)] [[详注](docs/catalog.md#hotswap-bench)]<br>
  `评测反馈` — 评测推理热更新是否真正启用目标代码、保持输出并正确恢复。外部裁判记录事务和独立执行证据，回放程序从日志重算判定。提供模拟负面对照及 RSInfer 等适配器，明确区分可回放、机制已证实和性能已认证，不能用 mock 通过替代真机证据。

- **inferdiff**. SubaruNatsuki01 · 项目 · 2026-12. [[代码](https://github.com/SubaruNatsuki01/inferdiff)] [[技术说明](https://github.com/SubaruNatsuki01/inferdiff/blob/756ac2ea4019e00481afdbbadfede17bfd3430d1/docs/design.md)] [[详注](docs/catalog.md#inferdiff)]<br>
  `评测反馈` — 为推理优化提供数值回归反馈。它逐位置比较候选与冻结参考，用完整 logits 哈希和跨批形状标定的噪声阈值区分精确匹配、近似匹配与超阈值差异，并可将结果用于 CI 准入或定位首个变化模块。

- **Inference Arena**. gowthamsundaresan · 项目 · 2026-12. [[代码](https://github.com/gowthamsundaresan/inference-arena)] [[技术说明](https://github.com/gowthamsundaresan/inference-arena/blob/7c28424a527a0f9a91e2c081e5323f781aa7294c/docs/research.md)] [[详注](docs/catalog.md#inference-arena)]<br>
  `外部 Agent` `评测反馈` — 以五项可执行任务评测推理迭代优化。调度、KV 路由和推测解码以固定流量回放比较候选策略，分页注意力与 MoE 分派独立执行数值和计时检查。Agent Swarm 可将测得的候选成绩用于后续搜索。

- **InfraMaint: Can Coding Agents Maintain Low-Resource AI Infrastructure?** SJTU / SII · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.20437v1)] [[详注](docs/catalog.md#inframaint)]<br>
  `评测反馈` — 评测代理对低资源 Ascend 软件栈的多轮仓库级改进，并利用真实设备检查、编辑位置对照和失败轨迹分析定位反馈瓶颈。任务跨越编译、框架与服务，覆盖修复和功能改进，也包含性能优化，不能把解决率直接解释为加速。

- **KACoBench: Kernel-Algorithm Co-Optimization for Neural Network Inference**. ByteDance Seed / CUHK-Shenzhen · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.05286v2)] [[代码](https://github.com/bytedance/KACoBench)] [[项目](https://kacobench.github.io/)] [[详注](docs/catalog.md#kacobench)]<br>
  `评测反馈` — 以 203 项模型、模块和局部算子任务评测算法与内核联合优化。公开输入上的自检为代理提供质量和性能反馈，独立输入评价选定候选，并增加可选作弊审阅，研究质量约束下的迭代优化。

- **KARSI-Corpus & KARSI-Bench**. err0r4eve3 · 项目 · 2026-12. [[代码](https://github.com/err0r4eve3/karsi-dataset)] [[技术说明](https://github.com/err0r4eve3/karsi-dataset/blob/b39177cea81279645bd0a07efcf6f356c1489243/README.md)] [[详注](docs/catalog.md#karsi-bench)]<br>
  `评测反馈` — 公开带父代源码、逐步判定和实测记录的内核优化语料，并分别提供评测器校准、多形状任务和进化轨迹。区分自主代理、人工调优与合成检查，当前三轨包含 240 项校准用例、20 项任务和 1,169 个进化样本。

- **Kernel Agent Repro — An LLM Agent Optimizes Tensor Operators Using Hardware Feedback**. CUHK-Shenzhen · 项目 · 2026-12. [[代码](https://github.com/f-zhaoweiming/kernel-agent-repro)] [[技术说明](https://github.com/f-zhaoweiming/kernel-agent-repro/blob/78559502d90ea7d5188e3e4917da4fa0ede2971f/PROTOCOL.md)] [[详注](docs/catalog.md#kernel-agent-repro)]<br>
  `评测反馈` — 公开重放内核代理的候选谱系、设备反馈和晋升判定，分析硬件反馈是否真正进入下一次请求。档案包含 30 条反馈链接和分离的筛选、确认、终测记录。两条 P800 改进轨迹都保留起始实现，避免把更复杂候选或更少 token 直接当成加速。

- **KernelRank: Benchmarking LLM Kernel Optimization for RSI Infrastructure across GPU, PPU, and NPU**. ZJU / Li Auto · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.24105v2)] [[技术说明](https://kernelrank.github.io/)] [[详注](docs/catalog.md#kernelrank)]<br>
  `评测反馈` — 以相同设备反馈机会比较跨 GPU、PPU、NPU 的内核迭代搜索。每条轨迹保留失败与慢版本，80 个判定候选后独立复测优胜者，同时记录调用及 token 开销，区分优化进展与简单的一次生成得分。

- **MARS — On the science of autonomous research and discovery I**. Meta / Princeton · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.15488v1)] [[详注](docs/catalog.md#mars-kernel-analysis)]<br>
  `评测反馈` — 以 H100 上的固定 FP32 矩阵乘研究内核迭代搜索，对比保留当前程序和奖励的 Metropolis 循环、独立采样与多样性提示。多代理实验分别衡量搜索时延和算力开销，揭示该任务达到评测目标后继续增加代理的收益限制。

- **RACER2: Proving AI Kernels Equivalent Across Hardware Vendors**. Northeastern / Amazon · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.32508v1)] [[详注](docs/catalog.md#racer2)]<br>
  `评测反馈` — 用共享符号图核验 PTX、AMDGPU LLVM IR 与 Trainium NISA MLIR 内核的跨硬件等价性。500 个代理生成 NKI 内核中证明 357 个等价，20 个差异被定位为常量表示问题，为将验证结果用于后续修复提供边界证据。

- **Revolta: A Multi-ISA Framework for Verifying Machine Learning Kernels**. Stanford / EPFL · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.14258v1)] [[详注](docs/catalog.md#revolta)]<br>
  `评测反馈` — 为生成的机器学习内核提供跨 NVIDIA PTX、AMD ISA 与 Trainium NKI 的核验组件。事件图检查同步和竞争，共享表达式转换结合快速规范化与 Lean 证明。可复用重写降低重复核验成本，为后续内核生成提供反馈。

- **Robust-RSI: Fault Repair in Autonomous Model Training for Recursive Self-Improvement**. SJTU / Shanghai AI Lab · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.50976v1)] [[代码](https://github.com/SAIL-Research-Lab/Robust-RSI)] [[详注](docs/catalog.md#robust-rsi)]<br>
  `评测反馈` — 用独立行为探针评测训练管线的迭代改写，区分模型分数提高与实现错误被修复。记录代码版本和父子关系后发现，代理会丢弃先前正确修复，也可能把新故障传给后续版本。继承对象是训练代码，模型权重每次重置。

- **rocJITsu Kernel Check — Catching broken AMD GPU kernels without an AMD GPU**. DevManpreet5 · 项目 · 2026-12. [[代码](https://github.com/DevManpreet5/rocjitsu-kernel-check)] [[技术说明](https://github.com/DevManpreet5/rocjitsu-kernel-check/blob/d83c1fdf72a544f6c5f6343f866a766e59ef03f2/README.md)] [[详注](docs/catalog.md#rocjitsu-kernel-check)]<br>
  `评测反馈` — 评估在 GEAK 的 GPU 验收前用 CPU 仿真筛掉错误内核。对比原实现与候选的输出、保护区和竞态，返回 PASS/FAIL/UNCLEAR，并把失败原因送回代理。测量显示可减少部分 GPU 检查占用，但未验证完整代理运行或真实 AMD 设备收益。

- **RowBench**. Row Major · 项目 · 2026-12. [[代码](https://github.com/rowmajor-labs/rowbench)] [[技术说明](https://github.com/rowmajor-labs/rowbench/blob/858da0c2fec1fc0df5edac5883647f438aedac3b/docs/technical-report-001.md)] [[详注](docs/catalog.md#rowbench)]<br>
  `评测反馈` — 为自主内核开发提供可调用的机器评分环境，覆盖六类算子和 28 个形状。所有形状须先正确，再与融合或编译的 PyTorch 基线比较。公开设备计分与 Triton 接口示例，当前实证以基线余量和验证协议为主。

- **RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research**. UNC · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.12838v1)] [[代码](https://github.com/aiming-lab/RSI-Exam)] [[项目](https://rsi-exam.ai/)] [[产物](https://huggingface.co/datasets/RSI-Exam/RSI-Exam-1.0)] [[详注](docs/catalog.md#rsi-exam-infra)]<br>
  `评测反馈` — 以分页变长 GQA 解码和变长 GQA 正反向任务评价内核迭代优化。代理依据可见反馈保留或回退实现，独立隐藏输入验证检验收益迁移。公开解码任务采用隔离进程的基线—候选—基线计时与数值门禁。

- **RSI-Harness-Scheduler**. lirz2026 · 项目 · 2026-12. [[代码](https://github.com/lirz2026/RSI-Harness-Scheduler)] [[技术说明](https://github.com/lirz2026/RSI-Harness-Scheduler/blob/3f1ab081c649d7948f4d8a59fa913e0edb33c2f7/labs/README.md)] [[详注](docs/catalog.md#rsi-harness-scheduler)]<br>
  `评测反馈` — 用模拟资源共享与真实 CPU 神经网络，检验受限调度 Harness 改写中的规则结构、观测窗口和操作记忆。等候选数消融发现，完整方法仍超过 1% 超时目标，经验更新未稳定改善泛化。提供两次 CPU 记录与独立选版检查。

- **RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement**. HKU / CUHK · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.23623v1)] [[代码](https://github.com/Novix-Lab/RSI-Index)] [[详注](docs/catalog.md#rsi-index-infra)]<br>
  `评测反馈` — 在通用 RSI 评测中单列 25 项 AI 内核任务，复用上游数值与性能契约，并把代理研究环境和最终评分隔离。此条仅覆盖该 Infra 子集，重点记录冻结提交、运行环境与轨迹分析，不把跨领域总榜当作内核自改进能力。

- **RSI KV Cache**. WenjunKV24 · 项目 · 2026-12. [[代码](https://github.com/WenjunKV24/rsi-kv-cache)] [[技术说明](https://github.com/WenjunKV24/rsi-kv-cache/blob/fdf286f1dc722007c7c8bef6618871f98ff7ec12/rsi/README.md)] [[详注](docs/catalog.md#rsi-kv-cache)]<br>
  `评测反馈` — 用 Qwen3-14B 的真实缓存裁剪检验反馈是否能改善后续提案。每次换任务清空最佳配置，只迁移诊断条件下的动作收益统计，并用冻结版本、归因干预和等预算对照评测。晚期提案器优于初始版本，但手写规则更强，结果限合成任务族。

- **Silent Miscompilation and Prompt Injection in LLM-Based Compiler Optimization: A Case Study**. UGA · <a href="https://aics.site/AICS2027/program.html"><img src="assets/venues/aaai-aics-workshop-2027.svg" alt="AAAI AICS Workshop ’27" height="20" align="absmiddle"></a> · 2026-12. [[论文](https://arxiv.org/abs/2612.19294v1)] [[详注](docs/catalog.md#silent-miscompilation)]<br>
  `评测反馈` — 审计同时用于训练奖励与输出准入的 Alive2 检查器，发现默认循环边界可能把错误改写当成成功优化。通过更深检查和真实执行反例区分形式批准与实际正确性，揭示不可靠反馈会夸大优化能力的风险。

- **SOCR: Applying CPU and Cluster Scheduling Strategies to Recursive Self-Improvement Workflow**. Tsinghua / Zhongguancun Lab · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.30126v1)] [[详注](docs/catalog.md#socr)]<br>
  `评测反馈` — 用细粒度阶段图评估 RSI 多轮工作流的 GPU 分配，让采样、评分和训练共享设备并保留热引擎。四租户配对仿真显示，关键路径优先与提前准备相对同样使用分阶段租约和缓存的基线，将完工时间和最慢租户减速均降低 9.7%。

- **SWE-KERNEL-BENCH: A Live Benchmark for GPU Kernel Generation**. IBM Research · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.21630v1)] [[代码](https://github.com/IBM/swe-kernel-bench)] [[详注](docs/catalog.md#swe-kernel-bench)]<br>
  `评测反馈` — 用真实合并 PR 的优化实现作为隐藏性能目标，而非只比较 PyTorch eager。显式对照无 GPU 生成与八次设备工具反馈下的迭代优化，并通过交错计时和全工作负载检查区分正确代码与达到生产优化水平的代码。

- **VitaKernels: Unlocking Hidden Speedups in Scientific AI via Agentic GPU Kernel Optimization**. HKU / AbIntelli · arXiv · 2026-12. [[论文](https://arxiv.org/abs/2612.22237v1)] [[代码](https://github.com/xinwuye/VitaKernels)] [[详注](docs/catalog.md#vitakernels)]<br>
  `评测反馈` — 把科学 AI 的几何、图与张量模块纳入内核迭代评测，提供结构化输入契约、隐藏参数测试及隔离原生计时。除最终加速外，还分析困难任务中的代理轨迹，定位工具链、接口与语义错误如何阻碍搜索。

- **KernelScape — The Price of Control: An Empirical Study of Programming Representations and Profiling for LLM-Driven GPU Kernel Optimization**. U of T · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2612.39995v1)] [[代码](https://github.com/taratt/kernelscape)] [[详注](docs/catalog.md#kernelscape)]<br>
  `评测反馈` — 在同一条生成、修复与性能反馈链中比较 Triton、CuTe、CUDA 和 PTX，并控制剖析反馈何时进入后续改写。五个模型、25 个算子的结果表明，立即给出剖析并非普遍有效，其作用取决于表达层次和模型能力。

- **OpenRSI-AI-Infra-Bench**. OpenRSI Foundation · 项目 · 2026-11. [[代码](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench)] [[技术说明](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench/blob/main/docs/how-it-works.md)] [[项目](https://openrsi.foundation/OpenRSI-AI-Infra-Bench/)] [[详注](docs/catalog.md#openrsi-ai-infra-bench)]<br>
  `外部 Agent` `评测反馈` — 在八项 TTS/ASR 任务中评测固定模型权重下的 SGLang-Omni 吞吐优化。独立容器裁判按冻结基线检查质量、时延与流式连续性，代理复用已验证的运行时改动继续迭代。

- **PallasBench: Can Agents Beat Expert TPU Kernels?** Google · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2612.31396v1)] [[代码](https://github.com/AI-Hypercomputer/accelerator-agents/tree/main/JAXBench)] [[详注](docs/catalog.md#pallasbench)]<br>
  `评测反馈` — 以专家 Pallas 实现作为 23 项 TPU 任务、84 个配置的性能基线。候选须在全部声明配置上正确，才计入设备计时收益。配套 MaxKernel 将规划、编译、测试、自调优和剖析接成多轮反馈循环。

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** ByteDance / Tsinghua AIR · arXiv · 2026-11. [[论文](https://arxiv.org/abs/2611.24395v2)] [[代码](https://github.com/GenSI-THUAIR/RSIBench-Infra)] [[项目](https://rsibench-infra.github.io/)] [[详注](docs/catalog.md#rsibench-infra)]<br>
  `评测反馈` — 评测代理对训练与推理软件栈的引擎、算子和指令层改动，以独立部署、质量约束及端到端计时检验收益。公开 Lite 实现覆盖五个单卡 H200 推理任务，使用 OCI 提交与隔离验证。

- **AlignDiag: Stage-Aware Multi-Source Diagnosis for Cross-Hardware Training Migration**. SII / Fudan · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2612.25179v1)] [[详注](docs/catalog.md#aligndiag)]<br>
  `评测反馈` — 为跨硬件训练迁移提供定位与复验反馈。按前向、反向及参数更新区分正常数值漂移与真实故障，并用联合替换和逐项撤回检查下游是否恢复。GPU 与 NPU 实验检验多处错误同时出现时的定位能力。

- **AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?** ECNU / Shenzhen Loop Area Institute · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2612.25206v1)] [[项目](https://ascend-arena.kernelhive.ai/)] [[详注](docs/catalog.md#ascendarena)]<br>
  `评测反馈` — 让代理优化 101 个 CANN 现有算子，保留冻结的参考、绑定与测试集。它将逐轮验证和剖析反馈接到仓库级补丁搜索，并同时约束汇总提速与逐案例最低提速，使总体收益掩盖的局部回归可见。

- **MetaKernelBench: Measuring GPU Kernel Knowledge Transfer Beyond Code**. Westlake / SJTU · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2610.05014v1)] [[代码](https://github.com/YIGE24/MetaKernelBench)] [[项目](https://yige24.github.io/MetaKernelBench)] [[详注](docs/catalog.md#metakernelbench)]<br>
  `评测反馈` — 用同一问题的 CuTe DSL 与 TIRx 变体测量经验迁移，只传递自然语言技能并隐藏源实现。与相同预算的独立尝试配对比较，直接检验记忆和技能复用带来的收益与负迁移。

- **RSI-Inference Bench: A Long-Horizon Benchmark for Self-Improving Inference Systems**. Apple / HKUST · 项目 · 2026-10. [[代码](https://github.com/apple-aiml-research/ml-rsi-inference-bench)] [[技术说明](https://github.com/apple-aiml-research/ml-rsi-inference-bench/blob/main/README.md)] [[项目](https://apple-aiml-research.github.io/ml-rsi-inference-bench/)] [[详注](docs/catalog.md#rsi-inference-bench)]<br>
  `评测反馈` — 用 37 项 vLLM、SGLang 真实引擎任务评测长时程编码代理，覆盖模型接入、推理优化和性能回归修复。独立验证候选源码，以接入通过率和正确性门控的加速比分别衡量能力。

- **Stacking LLM Inference Optimizations: When Individual Speedups Fail to Combine**. U. Dhaka / BUP · arXiv · 2026-10. [[论文](https://arxiv.org/abs/2612.29477v1)] [[详注](docs/catalog.md#stacking-llm-inference)]<br>
  `评测反馈` — 实测 32 种推理配置，检查单项加速能否叠加，并对比逐步消去与同预算随机搜索。逐步消去用 10–15 次测量在十种场景中均命中最快组合。独立质量复核显示，样本内通过的选择仍可能在留出数据上退化。

- **KernelBench-M — Measuring the Checker: Mutation Analysis for GPU-Kernel Benchmark Oracles**. NUS / NTU · arXiv · 2026-09. [[论文](https://arxiv.org/abs/2609.22220v1)] [[产物](https://huggingface.co/datasets/Elfsong/KernelBench-M)] [[详注](docs/catalog.md#kernelbench-m)]<br>
  `评测反馈` — 对已验证 CUDA 实现注入故障，用独立的有效输入见证构建检测矩阵，量化优化奖励所依赖裁判的漏检。基于矩阵选择测试，并在留出变异体上检验检测能力，发现精度故障更易逃过原始裁判。

- **OpenRSI Index: Infra Optimization Tasks**. OpenRSI Foundation · 项目 · 2026-09. [[代码](https://github.com/OpenRSI-Foundation/OpenRSI-Index)] [[技术说明](https://github.com/OpenRSI-Foundation/OpenRSI-Index/blob/main/RSI-Harness/README.md)] [[详注](docs/catalog.md#openrsi-index-infra)]<br>
  `外部 Agent` `评测反馈` — 提供 GEMM、融合交叉熵和稀疏 Prefill 的可执行内核优化任务。RSI-Harness 组织候选提交、独立裁判反馈与逐轮日志，在任务规定的正确性、负载和计时约束下评价代理的持续优化。

- **Atrex-Bench — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. Alibaba · arXiv · 2026-07. [[论文](https://arxiv.org/abs/2607.14541v1)] [[详注](docs/catalog.md#atrex-aka)]<br>
  `外部 Agent` `评测反馈` — 以生产轨迹构建覆盖 30 个算子、440 个形状的基准，按服务耗时加权，并用 Roofline 上限衡量性能差距。配套 AKA 代理结合剖析与迭代记忆，在搜索停滞时选择性遮蔽历史。

- **AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel Optimization Agents**. AMD · <a href="https://neurips.cc/virtual/2026/poster/139376"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-05. [[论文](https://arxiv.org/abs/2605.16819v1)] [[代码](https://github.com/AMD-AGI/AgentKernelArena)] [[技术说明](https://github.com/AMD-AGI/AgentKernelArena/blob/43d3ef5b378f16a1fe61ca28dc2cd20c7b606656/docs/reference/release-notes.md#agentkernelarena-200)] [[详注](docs/catalog.md#agentkernelarena)]<br>
  `评测反馈` — 在隔离环境里评测可编译、剖析和多轮改写的内核优化代理，以独立检查和留出形状考察改动能否泛化。v2.0.0 发布 418 个内核任务和 52 个端到端服务任务，内核分数衡量从基线向隐藏 roofline 推进的程度。

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. Tsinghua · <a href="https://proceedings.mlr.press/v306/chong26b.html"><img src="assets/venues/icml-2026.svg" alt="ICML ’26" height="20" align="absmiddle"></a> · 2026-05. [[论文](https://arxiv.org/abs/2605.26720v1)] [[代码](https://github.com/yuxuan-z19/cudanalyst)] [[详注](docs/catalog.md#cudanalyst)]<br>
  `评测反馈` — 冻结 CUDA 内核状态，选择性改变调试、分析与剖析反馈，定位下一步规划依据。通过代际受控干预分离信号作用与轨迹漂移，研究自演化代理如何把执行证据转为修改计划。

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. ELLIS Tübingen / MPI-IS · <a href="https://jeybird248.github.io/"><img src="assets/venues/icml-aiwild-workshop-2026.svg" alt="ICML AIWILD Workshop ’26" height="20" align="absmiddle"></a> · 2026-05. [[论文](https://arxiv.org/abs/2607.20468v1)] [[代码](https://github.com/aisa-group/InferenceBench)] [[详注](docs/catalog.md#inferencebench)]<br>
  `评测反馈` — 给代理固定时间预算，优化可运行 LLM 服务的 Prefill、Decode 和并发等目标，并检查质量与完整性。以同预算简单搜索为对照，分析方案探索、部署及系统化测量的差异。

- **KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels**. Tsinghua · arXiv · 2026-05. [[论文](https://arxiv.org/abs/2605.04956v3)] [[代码](https://github.com/BonnieW05/KernelBenchX)] [[详注](docs/catalog.md#kernelbenchx)]<br>
  `评测反馈` — 在 176 项 Triton 任务上分开评价调用、严格正确性与性能，使用对应 GPU 的计时基线。v3 逐轮分析显示 GEAK 更擅长修复错误，已正确且修改过的相邻候选中位速度比仅 1.000×。同时公开历史轮次转移供反馈分析。

- **SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits**. NVIDIA · <a href="https://nips.cc/virtual/2026/poster/139395"><img src="assets/venues/neurips-2026.svg" alt="NeurIPS ’26" height="20" align="absmiddle"></a> · 2026-03. [[论文](https://arxiv.org/abs/2603.19173v1)] [[代码](https://github.com/NVIDIA/SOL-ExecBench)] [[项目](https://research.nvidia.com/benchmarks/sol-execbench)] [[详注](docs/catalog.md#sol-execbench)]<br>
  `评测反馈` — 把候选内核的收益放到软件基线与硬件 SOL 上界之间评价，为代理优化提供固定目标。真实模型工作负载结合隔离执行、缓存控制和抗作弊检查，区分击败较弱基线与接近硬件效率上限。

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. UW / CMU · <a href="https://proceedings.mlsys.org/paper_files/paper/2026/hash/37e44c4b5321605735be9761f9b758fc-Abstract-Conference.html"><img src="assets/venues/mlsys-2026.svg" alt="MLSys ’26" height="20" align="absmiddle"></a> · 2026-01. [[论文](https://arxiv.org/abs/2601.00227v1)] [[代码](https://github.com/flashinfer-ai/flashinfer-bench)] [[详注](docs/catalog.md#flashinfer-bench)]<br>
  `评测反馈` — 以 Trace 格式统一工作负载、候选实现和评价记录，按真实服务轨迹检查生成内核的正确性与性能。动态替换机制将选定内核接回推理引擎，连接生成、评测和部署。

- **robust-kbench — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. Sakana AI · arXiv · 2025-09. [[论文](https://arxiv.org/abs/2509.14279v1)] [[博客](https://sakana.ai/ai-cuda-engineer/)] [[项目](https://github.com/SakanaAI/robust-kbench)] [[产物](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[详注](docs/catalog.md#ai-cuda-engineer)]<br>
  `评测反馈` — 通过 robust-kbench 和代理式验证检查不同条件下的 CUDA 正确性，揭露无效加速。配套进化搜索与脚手架消融研究可靠反馈如何改变内核筛选，修正早期评测中的漏洞。

- **KernelBench: Can LLMs Write Efficient GPU Kernels?** Stanford · <a href="https://proceedings.mlr.press/v267/ouyang25a.html"><img src="assets/venues/icml-2025.svg" alt="ICML ’25" height="20" align="absmiddle"></a> · 2025-02. [[论文](https://arxiv.org/abs/2502.10517v1)] [[代码](https://github.com/ScalingIntelligence/KernelBench)] [[详注](docs/catalog.md#kernelbench)]<br>
  `评测反馈` — 提供 250 项 PyTorch 工作负载，以正确性检查和 fast_p 衡量内核有效加速。比较并行采样与执行、剖析反馈驱动的串行改进，检验逐轮修改能否改善内核质量。
<!-- END CATALOG -->

<a id="contributing"></a>

## 资料与贡献

- [资源详录](docs/catalog.md)：实验依据、适用限制与来源定位。
- [机制索引](docs/mechanisms.md)：按改进机制查找工作。
- [BibTeX](references.bib)：论文引用条目。
- [收录规则与贡献](CONTRIBUTING.md#scope-zh)：收录标准、分类原则与提交方式。
