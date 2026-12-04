# Awesome Infra RSI · 资源详录

> 由 data/resources.json 生成。修改数据后运行 python scripts/catalog.py build。

[首页](../README.zh-CN.md) · [English](catalog.en.md) · [BibTeX](../references.bib) · [机制索引](mechanisms.md)

**40 项论文方法 · 8 个项目 · 4 项评测与分析** · 更新于 2026-12-04

性能结论来自作者报告；本仓库独立复现 0 项。

方法记录实际更新状态、复用范围、发现和限制；评测资源说明其记录与研究对象。一手来源后附章节定位及审阅版本；这不代表全文审稿、代码审计或独立复现。

[内核优化](#kernels) · [编译优化](#compilers) · [推理系统](#inference) · [训练系统](#training) · [资源调度](#scheduling) · [评测与分析](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a><a id="kernels"></a>

## 内核优化

<a id="compoundingkernel"></a>

### CompoundingKernel

**CompoundingKernel: Self-Improving from Zero to First**

2026-11 · 论文方法 · arXiv · arXiv v2
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: GPU 算子实现
- **更新状态**: 正确实现档案、派生关系与搜索历史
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

2026-11 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / 经验记忆 · 跨运行 / 跨任务

- **对象分类**: 内核优化
- **Infra 对象**: Attention、MoE 等硬件算子
- **更新状态**: 已验收算子谱系与独立验证的硬件机制知识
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

<a id="kernelseek"></a>

### KernelSeek

**Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**

2026-11 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 无依赖 FlashAttention 的深度性能优化
- **更新状态**: 实现谱系、评价结果及下一代待验证优化问题
- **反馈与更新**: 在进化变体中保留实现谱系与评测结果，策略代理据历史提出下一代待验证问题，驱动并行变异。
- **证据与发现**: 比较提问引导、工具密集代理和进化搜索；分析 Hopper 与 Blackwell 注意力案例的提问复用。
- **适用边界**: 问题库主要由人工经验形成，尚未证明自动取代人工决策或泛化到其他算子。flash-cuda 是生成的内核产物，不是完整代理。
- **涉及平台**: NVIDIA Hopper GPU, NVIDIA Blackwell GPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2611.03517v1) · [产物](https://github.com/Snowflake-AI-Research/flash-cuda)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2611.03517v1) — §2.4–2.6 question bank and evolutionary variant; §5.5 Questions and Evolutionary Search; §5.6 Reuse
- [blob 9972a4f554b2ae904718acfa3d4a35e01b226e66 · checked 2026-12-04](https://github.com/Snowflake-AI-Research/flash-cuda/blob/main/README.md) — Dependency-free FlashAttention-3 CUDA/PTX implementation; generated-kernel release scope

来源审阅: 2026-12-04.

<a id="modelblaster"></a>

### ModelBlaster

**ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**

2026-11 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 · 跨任务 / 跨硬件

- **对象分类**: 内核优化；兼及：推理系统
- **分类说明**: 以跨后端内核优化为主，同时包含子图与整模型执行优化；模型级执行变换不等同于模型能力训练。
- **Infra 对象**: 跨后端的算子、子图和整模型执行
- **更新状态**: 长期性能知识库与文本形式的优化策略；模型权重固定
- **反馈与更新**: 把性能状态、变换和结果积累到长期知识库，以 Actor–Critic 文本反馈指导后续算子和模型优化。
- **证据与发现**: 论文评估 CUDA、OpenCL 和 RVV，并给出跨目标迁移、模型级优化与记忆内容分析。
- **适用边界**: 推理时上下文学习，权重不更新；当前公开仓库主要展示 Zephyr/RISC-V 流程，不能视为论文全部后端的完整发布。
- **涉及平台**: NVIDIA GPU, Qualcomm GPU, RISC-V RVV
- **实现入口**: 公开仓库
- **相关工作**: [KernelBlaster](#kernelblaster)

[论文](https://arxiv.org/abs/2611.04104v1) · [代码](https://github.com/ucb-bar/ModelBlaster)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2611.04104v1) — §3.1.3 Persistent Long-Term Memory; §3.1.4 Actor–Critic Textual Gradient Descent; §3.2; §4.2–4.5
- [blob e99b94778009a2bd6df23439e6b9643e25e702b5 · checked 2026-12-04](https://github.com/ucb-bar/ModelBlaster/blob/main/README.md) — Overview and Zephyr/RISC-V optimization workflow

来源审阅: 2026-12-04.

<a id="areal-rsi-kernels"></a>

### AReaL-RSI · Kernel scope

**AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · Harness 进化 / 经验记忆 · 跨运行

- **对象分类**: 内核优化
- **Infra 对象**: 实际 GPU 算子优化任务；研究角色、经验与流程作为优化机制
- **更新状态**: 研究角色、经验、技能与后续研究流程
- **反馈与更新**: 共享带来源和适用条件的经验，研究结束后审阅并修订角色、知识与技能，供后续研究轮次使用。
- **证据与发现**: 包含七个 KernelBench 任务及并行协作对照；最终候选用固定种子和独占 GPU 复测。
- **适用边界**: 只收录 GPU 算子范围。等计算预算扩展与跨轮 Harness 进化的因果收益尚未确立；均值同时包含正确性和速度因素。公开仓库为通用框架，论文全部任务与复测脚本的发布覆盖未逐项确认。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2610.18083v1) · [代码](https://github.com/areal-project/AReaL-RSI)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.18083v1) — §3 Conditional Memory Sharing; §4 Experience-Driven Evolution of Researcher Harnesses; §5.1–5.3
- [blob e5b4fe30ea58c927d6dc12d5c697e423b45c128e · checked 2026-12-04](https://github.com/areal-project/AReaL-RSI/blob/main/README.md) — Paper identity; Highlights: persistent execution, reusable experience and auditable research; Research Examples

来源审阅: 2026-12-04.

<a id="ascendevolve"></a>

### AscendEvolve

**Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: Ascend NPU 算子合成与优化
- **更新状态**: 经过评价的候选算子及任务内累积的优化经验
- **反馈与更新**: 以版本核验的硬件知识解释运行结果，把候选和经验积累进两阶段进化搜索，指导后续变换。
- **证据与发现**: 分别消融外部知识、经验与机制级综合，并分析对搜索探索能力的影响。
- **适用边界**: 平台知识库在搜索中保持不变；进化的是候选与经验，不能称为平台知识自动学习。未确认官方代码。
- **涉及平台**: Ascend NPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2610.27588v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.27588v1) — §3.2–3.5 knowledge, experience and evolutionary search; §4.3–4.6 ablations

来源审阅: 2026-12-04.

<a id="cannbot-cake"></a>

### CANNBot-CAKE

**CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 / Harness 进化 · 跨运行

- **对象分类**: 内核优化
- **Infra 对象**: Ascend 算子生成、DSL 路由与优化工具链
- **更新状态**: 有来源与版本的 CAKE Book，以及经审阅的路由、技能与修复
- **反馈与更新**: CAKE Book 记录有版本和来源的运行经验；持续代理据 CI 证据提出路由、技能与修复更新，经人工审阅后用于后续运行。
- **证据与发现**: 报告路由观察、算子进化案例和运行经验；分别描述任务内 Evolution 与系统层自改进。
- **适用边界**: 当前评测未隔离 CAKE Book 的因果收益。论文指向 GitCode；公开 GitHub 插件为 CAKE2，不据此认定论文完整实现已发布。
- **涉及平台**: Ascend 950PR NPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2610.31034v1) · [项目](https://gitcode.com/cann/cannbot-skills) · [产物](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.31034v1) — §3 Adaptive Routing; §4 Evolutionary Optimization; §5.1–5.4 CAKE Book and governance; §6.2

来源审阅: 2026-12-04.

<a id="evolving-agent-teams"></a>

### EAT · Kernel scope

**Evolving Agent Teams**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · Harness 进化 / 经验记忆 · 跨会话

- **对象分类**: 内核优化
- **Infra 对象**: 专家级 GPU 算子实现；团队与协调流程作为优化机制
- **更新状态**: 团队角色、协调规则、知识组织与持久化算子产物
- **反馈与更新**: 监督代理依据成败重设团队角色、协作和知识组织；持久文件系统把发现与算子版本传给后续团队。
- **证据与发现**: 在 FlashInfer 等算子任务上给出预算控制的进展曲线、团队机制消融与专家实现比较。
- **适用边界**: 本条仅收录实际算子实验；团队配置进化不等于基础模型权重更新，也未单独证明跨任务能力持续增长。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2610.36848v1) · [代码](https://github.com/caoshiyi/EAT)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.36848v1) — §3.2 Evolving Agent Teams; §3.3 MLA Decode; §4.1–4.7
- [blob a8b74be069f8130673daf55c2c1875c61e9add7f · checked 2026-12-04](https://github.com/caoshiyi/EAT/blob/main/README.md) — Evolving teams, persistent shared knowledge and kernel experiments

来源审阅: 2026-12-04.

<a id="rngd-kernel-loop"></a>

### RNGD Kernel Loop

**A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 / 搜索进化 · 跨会话

- **对象分类**: 内核优化
- **Infra 对象**: Gemma 解码的三个 RNGD NPU 算子
- **更新状态**: 目标硬件知识库、Design Tree 与已验收算子实现
- **反馈与更新**: 从文档核验、微基准与编译错误建立并修订目标知识库，保留 Design Tree 和已验收实现供后续代理使用。
- **证据与发现**: 报告共享设备上持续 12 天的案例，并公开提示、性能测量和验收工具；工具链变化后重新核验知识。
- **适用边界**: 单一比赛中的三个算子；不能外推为普遍 NPU 迁移。公开内容以提示和测量工具为主，未确认完整实验产物。
- **涉及平台**: FuriosaAI RNGD NPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2610.38329v1) · [产物](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2610.38329v1) — §III Experimental Setup; §IV Onboarding the Agent; §V Loop Architecture and Design Trees; §VI Results
- [blob ebc95c6cc2eac8d6a6bc1024ce347e738fc6101d · checked 2026-12-04](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop/blob/main/README.md) — Public prompts, profiling and acceptance-test materials

来源审阅: 2026-12-04.

<a id="areal-tik"></a>

### AReaL-TIK

**AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**

2026-09 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **分类说明**: 主要修改 rollout 与更新阶段的耦合算子，因此归内核优化；训练是应用场景，优化 IR 是搜索与证据表示，不能仅凭名称归编译优化。
- **Infra 对象**: RL 训练中 rollout 与更新阶段的耦合算子
- **更新状态**: 优化派生图、失败候选与数值／性能验证证据
- **反馈与更新**: 以优化 IR 持久保存派生图、失败候选和验证证据，后续分支复用历史，并只晋级满足数值与时延约束的实现。
- **证据与发现**: 同时评价算子搜索与 PPO/GRPO 端到端训练，强调 rollout 和更新路径的数值一致性。
- **适用边界**: 主要场景是 RL 训练；孤立算子速度不能直接当作 Serving 加速。严格数值门槛与指定工作负载限制可接受的优化。
- **涉及平台**: NVIDIA A100, NVIDIA H20, NVIDIA H200
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2609.35140v1) · [代码](https://github.com/areal-project/AReaL-TIK)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2609.35140v1) — §4.3 Persistent Search State; §5.2–5.4; §6.1 End-to-End PPO and GRPO Training; §6.4–6.5
- [blob 6fcbdf9a4b39933fa8bc25943aa1c98d9116a57f · checked 2026-12-04](https://github.com/areal-project/AReaL-TIK/blob/main/README.md) — Optimization IR, persistent search and unified RL kernel workflow

来源审阅: 2026-12-04.

<a id="kernelzero"></a>

### KernelZero

**KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**

2026-09 · 论文方法 · arXiv · arXiv v2
优化代理训练 · 参数学习 · 跨任务

- **对象分类**: 内核优化
- **分类说明**: 优化对象是 GPU 内核；Proposer／Coder 的权重与课程是改进机制。资源角色为优化代理训练，不归训练系统。
- **Infra 对象**: GPU 算子生成与性能优化
- **更新状态**: Proposer／Coder 权重与由能力边界驱动的任务课程
- **反馈与更新**: Proposer 持续生成贴近 Coder 能力边界的任务，两者由正确性和性能奖励交替更新，推动课程与模型协同进化。
- **证据与发现**: 比较协同训练、固定任务和组件消融，并在算子生成基准上评价泛化。
- **适用边界**: 属于模型训练阶段的自博弈闭环；不是部署中的 Serving 引擎自行修改权重。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2609.33074v2) · [代码](https://github.com/kcxain/KernelZero)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2609.33074v2) — §2.1 KernelZero Framework; §2.2 Proposer; §2.3 Coder; §3.2–3.3
- [blob 5c211f70be55c910336b31ca48fb149d8dd04b2e · checked 2026-12-04](https://github.com/kcxain/KernelZero/blob/master/README.md) — Co-evolving proposer/coder training and evaluation

来源审阅: 2026-12-04.

<a id="sage"></a>

### SAGE

**From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**

2026-09 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 · 跨任务

- **对象分类**: 内核优化
- **Infra 对象**: 低样本 Ascend 算子合成
- **更新状态**: 经验效用估计、检索选择与有容量限制的常驻记忆
- **反馈与更新**: 追踪经验是否被采用及其执行收益，更新检索效用，并将高价值规则整合进有容量限制的常驻记忆。
- **证据与发现**: 给出任务顺序、跨生成模型记忆迁移和消融实验，区分检索命中与经验被实际采用。
- **适用边界**: 生成模型权重固定；记忆迁移不等于跨硬件迁移，功能成功率与算子加速分别看待。未确认官方代码入口。
- **涉及平台**: Ascend NPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2609.35568v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2609.35568v1) — §3.3 Adoption-Traced Utility Estimation; §3.4 Utility-Gated Consolidation; §4.4–4.6

来源审阅: 2026-12-04.

<a id="kope"></a>

### KOPE

**Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**

2026-08 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 · 跨任务 / 跨硬件

- **对象分类**: 内核优化
- **Infra 对象**: Ascend 等硬件上的算子优化
- **更新状态**: 含决策、分支及执行结果的经验图
- **反馈与更新**: 把决策、执行结果与分支写入经验图，在固定上下文预算下检索注入，影响后续步骤和任务。
- **证据与发现**: 提供记忆与上下文管理消融，并分开分析跨硬件覆盖率和性能。
- **适用边界**: 源硬件经验可扩大覆盖却降低目标性能；需同时看固定交集计时与全任务成功率。未确认官方代码入口。
- **涉及平台**: Ascend 910C, K3 accelerator
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2608.25570v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2608.25570v1) — Experience Graph Memory; Experimental Setup; Ablations; Appendix A cross-hardware transfer

来源审阅: 2026-12-04.

<a id="agenticcann"></a>

### AgenticCANN

**AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**

2026-07 · 论文方法 · arXiv · arXiv v3
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: Ascend C 算子生成与性能优化
- **更新状态**: 由编译、精度与性能反馈筛选的候选种群
- **反馈与更新**: 按阶段在算法与实现变异之间调整探索，利用编译、精度与性能反馈更新候选种群。
- **证据与发现**: 评价知识编排、阶段自适应进化及生产算子案例。
- **适用边界**: 六层知识编排是人工整理的先验，不是自更新记忆；主要实验为私有的 54 算子集合，未确认官方实现。
- **涉及平台**: Ascend 910B NPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2607.26661v3)

**来源定位**

- [arXiv v3](https://arxiv.org/html/2607.26661v3) — §3.1 Knowledge-Orchestrated Generation; §3.2 Stage-Adaptive Evolution; §4.1–4.4

来源审阅: 2026-12-04.

<a id="atrex-aka"></a>

### Atrex-Kernel-Agent (AKA)

**Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**

2026-07 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 生产推理热点算子与实际形状分布
- **更新状态**: 已验收算子、性能诊断、迭代记忆与保留的基线
- **反馈与更新**: 记录性能诊断、已验收算子与迭代记忆；停滞时仅遮蔽部分记忆，保留基线和证据后重启搜索。
- **证据与发现**: Atrex-Bench 从推理轨迹构建 30 算子、440 形状；受控代理案例区分真正目标 DSL 实现与 PyTorch 回退。
- **适用边界**: GPU Wiki 的静态参考不自动算作自学习。论文案例与当前 AKA v0.4 的 Git 历史和多代理协议分开看待，不能混用结果。
- **涉及平台**: NVIDIA H20, XPU-A (anonymized)
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2607.14541v1) · [代码](https://github.com/alibaba/atrex-kernel-agent) · [项目](https://github.com/alibaba/atrex-bench)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2607.14541v1) — §3 Atrex-Bench; §4.3 correctness illusion; §5.2–5.3 retained run state and optimization dropout; §5.4–5.6 cases
- [blob e0001584e8960c59b2cffe1e32a1cb5cf83677d4 · checked 2026-12-04](https://github.com/alibaba/atrex-kernel-agent/blob/main/README.md) — AKA v0.4 accepted full-evaluation Git history, private runs and peer refs

来源审阅: 2026-12-04.

<a id="davinci-kernel"></a>

### daVinci-kernel

**daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**

2026-06 · 论文方法 · arXiv · arXiv v3
优化代理训练 · 参数学习 / 经验记忆 · 跨任务

- **对象分类**: 内核优化
- **分类说明**: 最终对象是 CUDA／Triton 内核；技能与代理权重属于优化器状态。训练阶段的优化器学习不代表部署引擎在线训练。
- **Infra 对象**: CUDA 与 Triton 算子生成和优化
- **更新状态**: 反馈筛选的技能库及选择、生成、总结代理的权重
- **反馈与更新**: 将已验证轨迹总结为技能，反馈筛选后写入共享库，并联合训练技能选择、生成和总结代理。
- **证据与发现**: 给出技能库与联合 RL 的互补消融、训练动态和测试时扩展实验。
- **适用边界**: 训练阶段协同进化与测试时技能使用分别看待；不能由论文结果推断生产推理服务会在线更新模型。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2606.16497v3) · [代码](https://github.com/GAIR-NLP/daVinci-kernel)

**来源定位**

- [arXiv v3](https://arxiv.org/html/2606.16497v3) — §3.2 Skill Library; §3.3–3.5 agents; §3.7 Joint Reinforcement Learning; §4.3–4.5
- [blob 3f50853b9c99f1c91798d4d59f50435f2b2a7f87 · checked 2026-12-04](https://github.com/GAIR-NLP/daVinci-kernel/blob/main/README.md) — Paper identity, skill-library and training workflow

来源审阅: 2026-12-04.

<a id="mkevolve"></a>

### MKEvolve

**MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**

2026-06 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 可分解、重组与融合的多算子程序
- **更新状态**: 已验证子程序、组合与性能束搜索状态
- **反馈与更新**: 在模块化搜索中保留已验证子程序和组合，以性能束搜索迭代拆分、融合及算子实现。
- **证据与发现**: 比较整体生成与模块化进化，并通过数值检查和作弊检测评价组合后的程序。
- **适用边界**: 任务内程序搜索，不等于跨任务学习。论文指向的 ModularKernelEvolution 仓库在审阅时不可访问，故未列为公开代码。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2607.20501v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2607.20501v1) — §3 Methodology: LLMEvolveKernel, LLMSplit and fusion agents; §4 Experiments

来源审阅: 2026-12-04.

<a id="ako4x"></a>

### AKO4X

**AKO4X: Campaign-based kernel optimization with optional harness co-evolution**

2026-05 · 项目 · Project technical write-up
优化方法 · 搜索进化 / Harness 进化 · 跨运行

- **对象分类**: 内核优化
- **Infra 对象**: 单算子的跨轮性能搜索与优化 Harness
- **更新状态**: 跨轮候选档案；可选的经审阅知识、模板与工具更新
- **反馈与更新**: 主代理从每轮验收档案选择下一轮起点；可选模式还据回顾证据审核并应用知识、模板和工具改进。
- **证据与发现**: 公开多轮工作流、技术报告与 B200 上的 FlashInfer 比赛案例，明确区分三种运行模式。
- **适用边界**: 档案默认是单算子跨轮复用，不自动构成跨任务学习。Harness 协同进化须主动开启；AKO4ALL 的静态技能协议不具备同一机制。
- **涉及平台**: NVIDIA B200
- **实现入口**: 公开仓库
- **行业或社区可见度**: AKO4X 已公开 MLSys 2026 FlashInfer 比赛实现与报告；仓库有 88 stars（2026-12-04 快照）。 [依据](https://github.com/TongmingLAIC/AKO4X)

[代码](https://github.com/TongmingLAIC/AKO4X) · [技术说明](https://tongminglaic.github.io/AKO/) · [项目](https://github.com/TongmingLAIC/AKO4ALL)

**来源定位**

- [blob b578a89681cde69e7d0c90eae543ad271367017f · checked 2026-12-04](https://github.com/TongmingLAIC/AKO4X/blob/main/README.md) — News 2026-05-31 release; comparison with AKO4ALL; Three Operating Modes; Results
- [checked 2026-12-04](https://tongminglaic.github.io/AKO/) — AKO4ALL / AKO4X comparison, campaign workflow and technical report

来源审阅: 2026-12-04.

<a id="htam"></a>

### HTAM

**HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**

2026-05 · 论文方法 · arXiv · arXiv v2
优化方法 · 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: GPU 算子优化
- **更新状态**: 随反馈修订的层级经验图节点、边与状态转移
- **反馈与更新**: 将全局方向、局部策略和状态转移组织为层级记忆图，用执行反馈更新节点与边，指导后续动作。
- **证据与发现**: 报告算子实验、后端与基准迁移分析，以及记忆结构和动作选择消融。
- **适用边界**: 本条按任务内状态复用标注；后端迁移实验不能单独证明持续跨任务记忆学习。未确认官方实现。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2605.29734v2)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2605.29734v2) — §4.1–4.3 Hierarchical Transition-Attended Memory; §5.4 Backend and Transfer Analysis; §5.5 Ablation Study

来源审阅: 2026-12-04.

<a id="kernel-foundry-experts"></a>

### Kernel Foundry · Multi-expert

**Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**

2026-05 · 论文方法 · arXiv · arXiv v2
优化方法 · 搜索进化 / 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 诊断驱动的 GPU 算子优化
- **更新状态**: 多岛候选档案与诊断生成的可检索经验
- **反馈与更新**: 多岛候选进化结合诊断反馈，将优化经验整理进库，检索后用于后续候选生成。
- **证据与发现**: 报告 KernelBench 实验，并分别消融多专家诊断、经验反馈与搜索组件。
- **适用边界**: 与 ISL 的 KernelFoundry 是不同工作；按任务内复用标注，不将知识收集等同于已验证的持续跨任务学习。未确认代码。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 未确认官方实现入口
- **相关工作**: [KernelFoundry · ISL](#kernelfoundry-isl)

[论文](https://arxiv.org/abs/2605.30359v2)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2605.30359v2) — §3.3.1 Evolution; §3.3.2 Diagnosis and Experience-Guided Feedback; §3.4 Domain Knowledge Collection; §4.3–4.4

来源审阅: 2026-12-04.

<a id="autokernel"></a>

### AutoKernel

**AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**

2026-03 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 整模型热路径中的 Triton/CUDA 算子
- **更新状态**: 已验收热路径算子、结果账本与后续搜索起点
- **反馈与更新**: 保留通过验证的实现与结果账本，以编辑—测量—保留或回退循环演进算子，并按模型耗时分配后续预算。
- **证据与发现**: 给出分阶段正确性检查、多算子调度和模型级评价，区别局部提速与最终收益。
- **适用边界**: 固定代理与验证流程下的任务内程序进化；硬件数据库支持范围不能当作已测试平台，亦未证明跨任务学习。
- **涉及平台**: NVIDIA H100, NVIDIA A100, NVIDIA RTX 4090
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2603.21331v1) · [代码](https://github.com/RightNow-AI/autokernel)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2603.21331v1) — §3.1–3.4 model profiling and retained keep/revert state; §4 Five-Stage Correctness Verification; §7–§8 evaluation

来源审阅: 2026-12-04.

<a id="avo"></a>

### AVO

**AVO: Agentic Variation Operators for Autonomous Evolutionary Search**

2026-03 · 论文方法 · NeurIPS 2026 · arXiv v2
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 高性能 Attention 等算子
- **更新状态**: 算子实现谱系、执行反馈与后续探索方向
- **反馈与更新**: 代理读取实现谱系与执行反馈，进行实现变异、修复和验证；长程监督在搜索停滞时重定向探索。
- **证据与发现**: v2 提供持续演化、同预算组件消融及跨谱系共享的初步实验。
- **适用边界**: 领域知识库在报告的演化运行中保持固定；不能表述为知识库已共同学习或长期跨任务经验积累。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2603.24517v2)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2603.24517v2) — §3.3 Continuous Evolution; Appendices E/F/G

来源审阅: 2026-12-04.

<a id="evokernel"></a>

### EvoKernel

**Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**

2026-03 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 · 跨任务 / 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 以 Ascend C 为主的 NPU 算子合成
- **更新状态**: 跨任务经验与分阶段检索价值／Q 值
- **反馈与更新**: 为起草和提速阶段学习不同的记忆价值，反馈更新检索 Q 值，并在算子任务间共享经验。
- **证据与发现**: 包含检索策略和多任务记忆消融，并扩展到其他后端。
- **适用边界**: 生成正确性和相对初稿加速是不同指标；官方项目页已确认，未把同名 Triton 仓库当作论文实现。
- **涉及平台**: Ascend NPU, NVIDIA GPU
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2603.10846v1) · [项目](https://evokernel.zhuo.li/)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2603.10846v1) — §3.2–3.5 value-driven memory and verification; §4.3–4.5 generalization and ablations

来源审阅: 2026-12-04.

<a id="kernel-smith"></a>

### Kernel-Smith

**Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**

2026-03 · 论文方法 · arXiv · arXiv v2
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 多后端算子与推理库集成
- **更新状态**: 质量—多样性档案及候选的编译、数值与性能反馈
- **反馈与更新**: 从质量—多样性档案抽取父代与启发候选，把编译、数值、性能和错误日志反馈给下一代搜索。
- **证据与发现**: 使用 OpenEvolve 实现搜索，分别评价 NVIDIA 与 MetaX，并展示 SGLang、LMDeploy 等集成产物。
- **适用边界**: 程序搜索与独立的 SFT/RL 训练配方分别看待；公开集成 PR 不等于完整代理代码。部分聚合指标把未提速任务记为零。
- **涉及平台**: NVIDIA GPU, MetaX GPU
- **实现入口**: 公开项目页或产物；未确认完整实现
- **相关工作**: [OpenEvolve · Metal case](#openevolve-metal)

[论文](https://arxiv.org/abs/2603.28342v2) · [产物](https://github.com/sgl-project/sglang/pull/20778)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2603.28342v2) — §3.2 Agent Framework; §4 Training Recipe; §5.1 metrics; §5.2–5.3 backends; §6 applications

来源审阅: 2026-12-04.

<a id="kernelagent"></a>

### KernelAgent

**KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**

2026-03 · 项目 · PyTorch technical blog
优化方法 · 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 推理用 Triton 算子
- **更新状态**: 跨轮共享的反思、硬件诊断与改动结果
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

2026-03 · 论文方法 · arXiv · arXiv v2
优化方法 · 经验记忆 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: GPU 算子优化与修复
- **更新状态**: 任务内修复、优化轨迹与失败记录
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

<a id="kernelfoundry-isl"></a>

### KernelFoundry · ISL

**KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**

2026-03 · 论文方法 · arXiv · arXiv v2
优化方法 · 搜索进化 / Harness 进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 以 Intel SYCL 为重点的硬件感知算子优化
- **更新状态**: MAP-Elites 档案与按轨迹修订的提示组件
- **反馈与更新**: 保留 MAP-Elites 多样性档案指导变异，同时根据搜索轨迹修订提示组件，减少长程上下文退化。
- **证据与发现**: 覆盖 Intel SYCL 与 NVIDIA CUDA，给出提示进化、参数优化和硬件感知消融。
- **适用边界**: 主要实验使用筛选后的算子子集，不能把结果当作完整 KernelBench；提示进化不等于模型训练。与多专家 Kernel Foundry 不同。
- **涉及平台**: Intel Arc 140V, Intel Arc B580, NVIDIA RTX A6000
- **实现入口**: 公开仓库
- **相关工作**: [Kernel Foundry · Multi-expert](#kernel-foundry-experts)

[论文](https://arxiv.org/abs/2603.12440v2) · [代码](https://github.com/isl-org/kernelfoundry)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2603.12440v2) — §3.2 MAP-Elites; §3.5 Meta-Prompting; §4 hardware and filtered benchmarks; §5.1–5.5
- [blob 571ff1677a69c35a1d890ca98ebb15bc2b65951c · checked 2026-12-04](https://github.com/isl-org/kernelfoundry/blob/main/README.md) — Hardware-aware evolutionary optimizer and supported languages

来源审阅: 2026-12-04.

<a id="k-search"></a>

### K-Search

**K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**

2026-02 · 论文方法 · arXiv · arXiv v2
优化方法 · 模型引导 / 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: GQA、MLA、MoE 等复杂算子
- **更新状态**: 任务内搜索树、前沿行动与优先级；不据此推断权重更新
- **反馈与更新**: 执行反馈更新搜索树、前沿行动与优先级，以模型引导规划和局部代码改写继续探索，保留非单调优化路径。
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

2026-02 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 · 跨任务 / 跨硬件

- **对象分类**: 内核优化
- **Infra 对象**: 多代 GPU 上的 CUDA 优化
- **更新状态**: 持续更新的 CUDA 性能状态、动作与结果知识库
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

2025-12 · 论文方法 · ISCA 2026 · arXiv v4
优化方法 · 经验记忆 / 搜索进化 · 任务内 / 跨会话

- **对象分类**: 内核优化
- **Infra 对象**: 推荐模型的训练与推理算子
- **更新状态**: 搜索节点、诊断报告与写回的成功策略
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

2025-11 · 论文方法 · MLSys 2026 · arXiv v2
优化方法 · 经验记忆 · 跨任务

- **对象分类**: 内核优化
- **Infra 对象**: AI 加速器算子
- **更新状态**: 由慢快算子对归纳的优化策略记忆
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

<a id="evoengineer"></a>

### EvoEngineer

**EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**

2025-10 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 已有 CUDA 算子的程序优化
- **更新状态**: 按实测性能维护的实现种群、分支与父代选择
- **反馈与更新**: 以执行性能维护候选种群，并用分层遍历策略选择待变异实现，保留分支供后续搜索。
- **证据与发现**: 在 91 个深度学习算子上控制每任务试验预算，比较搜索配置和 token 成本。
- **适用边界**: 从预置 C++/CUDA 实现出发，并非完整 KernelBench 的从零生成；未确认官方公开实现，未证明跨任务记忆学习。
- **涉及平台**: NVIDIA RTX 4090
- **实现入口**: 未确认官方实现入口

[论文](https://arxiv.org/abs/2510.03760v1)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2510.03760v1) — §4.1.1 Traverse Techniques; §4.1.2 Population Management; §4.3 implementation; §5.1–5.4

来源审阅: 2026-12-04.

<a id="ai-cuda-engineer"></a>

### AI CUDA Engineer · Robust revision

**Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**

2025-09 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: 严格验证下的 CUDA 算子发现
- **更新状态**: 已评价算子档案及继续变异与组合的父代
- **反馈与更新**: 从已评价算子档案采样父代与组合候选，将正确性和性能检查的结果写回进化搜索。
- **证据与发现**: 更新版研究提供 robust-kbench、自动正确性核查和搜索消融，并揭示早期评测中的虚假加速。
- **适用边界**: 采用稳健修订版结论，不复用早期宣传倍数。公开的是评测代码和算子档案，未确认完整代理实现。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2509.14279v1) · [博客](https://sakana.ai/ai-cuda-engineer/) · [项目](https://github.com/SakanaAI/robust-kbench) · [产物](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2509.14279v1) — §3 robust-kbench; §4 verification; §5 kernel discovery; §6 scaffolding ablations
- [blob 77aea670ccc41dd40d07dbd831a359924514e458 · checked 2026-12-04](https://github.com/SakanaAI/robust-kbench/blob/main/README.md) — Robust benchmark, verification and release scope

来源审阅: 2026-12-04.

<a id="eok"></a>

### EoK

**Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**

2025-09 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: RISC-V 向量计算算子
- **更新状态**: 优化思路及与其共同演进的算子代码种群
- **反馈与更新**: 将历史库优化抽象为思路先验，以性能评价共同选择和变异优化思路及对应代码种群。
- **证据与发现**: 给出 RISC-V 算子实验、Mish 案例和思路引导消融。
- **适用边界**: 历史提交构成初始化先验，不等于在线跨任务记忆；从周期性能推断单个提交价值采用近似归因。
- **涉及平台**: RISC-V RVV
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2509.14265v1) · [代码](https://github.com/Optima-CityU/Evolution_of_Kernels)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2509.14265v1) — §3.3 Idea Pool; §3.4 Parallel Idea-Guided EoH Searches with RAG; §4.2–4.4
- [blob d9f86f32d84557980c45db27409a7aedc8ac187d · checked 2026-12-04](https://github.com/Optima-CityU/Evolution_of_Kernels/blob/main/README.md) — Evolution of Kernels paper and RISC-V optimization workflow

来源审阅: 2026-12-04.

<a id="gepa-kernels"></a>

### GEPA · Kernel scope

**GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**

2025-07 · 论文方法 · ICLR 2026 (Oral) · arXiv v2
优化方法 · Harness 进化 · 任务内

- **对象分类**: 内核优化
- **分类说明**: 只收录原文的 AMD NPU／NVIDIA 内核实验；进化的是生成代理提示，不能据此将通用 GEPA 全部应用视作 Infra。
- **Infra 对象**: AMD NPU 与 NVIDIA CUDA 算子生成及性能优化
- **更新状态**: 由编译与执行反馈选择、反思和组合的生成代理提示
- **反馈与更新**: 反思编译、剖析和执行反馈，保留并组合高价值提示，更新算子生成代理后续使用的指令。
- **证据与发现**: §5.1 在早期 NPUEval 与 35 个 KernelBench 代表任务上实测，评价 NPU 向量利用率和 CUDA 相对 PyTorch eager 的速度；附录 M 展示进化后的提示。
- **适用边界**: 仅收录算子应用；完整目标任务集同时用于搜索和选择，不能据此声称未见任务泛化。通用算法与论文产物公开，但完整 Kernel 实验管线的发布覆盖尚未确认。
- **涉及平台**: AMD XDNA2 NPU, NVIDIA V100 GPU
- **实现入口**: 公开项目页或产物；未确认完整实现
- **日期备注**: The month is the first arXiv submission; kernel applications are reviewed in v2 (2026-02-14).

[论文](https://arxiv.org/abs/2507.19457v2) · [项目](https://github.com/gepa-ai/gepa) · [产物](https://github.com/gepa-ai/gepa-artifact)

**来源定位**

- [arXiv v2](https://arxiv.org/html/2507.19457v2) — §3 reflection, prompt archive and Pareto selection; §5.1 GEPA for inference-time search; Appendix M.1–M.2 kernel prompts
- [blob 6e2438b1fac3184c38a9efa9dca93417e750b08d · checked 2026-12-04](https://github.com/gepa-ai/gepa-artifact/blob/main/README.md) — Research-artifact release scope; experiment data; configuration and citation
- [blob eb3a815f6f11c779f3c14c3bd53b0008be113912 · checked 2026-12-04](https://github.com/gepa-ai/gepa-artifact/blob/main/scripts/experiment_configs.py) — get_benchmarks(): released launch configuration lists six NLP/QA/math benchmark families

来源审阅: 2026-12-04.

<a id="openevolve-metal"></a>

### OpenEvolve · Metal case

**OpenEvolve: Evolutionary Metal attention-kernel discovery**

2025-06 · 项目 · Project technical write-up
优化方法 · 搜索进化 · 任务内

- **对象分类**: 内核优化
- **Infra 对象**: Apple Silicon 的 Metal 注意力算子
- **更新状态**: 经数值与性能评价筛选的 Metal 候选档案与种群
- **反馈与更新**: 以数值与性能评价维护候选档案和岛屿种群，抽取父代与参考实现继续变异 Metal 代码。
- **证据与发现**: 作者博客展示具体算子案例；当前示例修正子进程注入、精度和模型配置后，25 轮最佳实现仍比 MLX 基线慢 3.2%。
- **适用边界**: 本条仅限具体 Metal 应用，不泛收通用进化框架。历史博客与修正后代码结论不同；有进化闭环不保证超过专家基线。
- **涉及平台**: Apple Silicon GPU
- **实现入口**: 公开仓库
- **相关工作**: [Kernel-Smith](#kernel-smith)
- **行业或社区可见度**: OpenEvolve 有 7,939 stars（2026-12-04 快照）；Kernel-Smith 论文明确使用其实现算子搜索。 [依据](https://arxiv.org/html/2603.28342v2)
- 月份为所列技术博客的日期，项目首次发布日未据此推断。

[代码](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt) · [博客](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery) · [项目](https://github.com/algorithmicsuperintelligence/openevolve)

**来源定位**

- [2025-06-27](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery) — Evolutionary kernel discovery, evaluation and mixed per-case results
- [blob e7fae54c6e6795772a3ed44f982f70a884b226ae · checked 2026-12-04](https://github.com/algorithmicsuperintelligence/openevolve/blob/main/examples/mlx_metal_kernel_opt/README.md) — Validity Fixes; Current Status; committed corrected run and Known Limitations
- [arXiv v2](https://arxiv.org/html/2603.28342v2) — §3.2: Kernel-Smith explicitly instantiates OpenEvolve for GPU kernel search

来源审阅: 2026-12-04.

<a id="aspl-agent"></a>

### ASPL Agent (V1)

**Adaptive Self-improvement LLM Agentic System for ML Library Development**

2025-02 · 论文方法 · ICML 2025 · arXiv v2
优化方法 · 经验记忆 · 跨任务

- **对象分类**: 内核优化
- **Infra 对象**: 架构专用机器学习算子库
- **更新状态**: 筛选后的已验证示例与分层演示集合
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

<a id="compilers"></a>

## 编译优化

<a id="cake-compiler"></a>

### CAKE · Compiler–Agent

**CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**

2026-08 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / Harness 进化 · 跨任务

- **对象分类**: 编译优化；兼及：内核优化
- **分类说明**: 主要对象是随算子需求与失败反馈演进的 IR、编译支持和验证规则；GPU 算子是共同改进与验证对象。
- **Infra 对象**: GPU 算子、IR 与编译器验证能力
- **更新状态**: CAKE IR、编译支持、静态验证规则与经验证的算子实现
- **反馈与更新**: 由新算子需求与失败报告驱动 IR、降级规则和静态检查更新，经算子集验证后用于下一类算子搜索。
- **证据与发现**: 描述编译器与算子共同演进，评价前沿算子和已知实现复现，并给出 FlashInfer 集成产物。
- **适用边界**: 与 Ascend 的 CANNBot-CAKE 无关；公开 PR 证明集成产物，不等于完整编译器与代理已开放。
- **涉及平台**: NVIDIA Blackwell GPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2608.12629v1) · [产物](https://github.com/flashinfer-ai/flashinfer/pull/4262)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2608.12629v1) — §2.1 Bottom-up IR evolution; §3.2 Compiler evolution; §4 Agent workflow; §5–6

来源审阅: 2026-12-04.

<a id="systems"></a><a id="inference"></a>

## 推理系统

<a id="rsinfer"></a>

### RSInfer

**RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**

2026-12 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / 评测反馈 · 任务内

- **对象分类**: 推理系统
- **Infra 对象**: 可持续热更新与回退的 LLM 推理引擎
- **更新状态**: 通过独立校验的引擎版本、状态标识与可回退更新记录
- **反馈与更新**: 代理在事务化隔离单元上修改引擎，冷启动校验通过后晋级已标识的系统版本，作为后续优化基线。
- **证据与发现**: 报告多模型自主 RSI 运行、更新时延、安全回退和跨配置的契约验证。
- **适用边界**: 外部优化代理固定；支持安全变更和引擎进化不等于优化器自身能力递归增长。主要评测集中于所列 Blackwell 平台与工作负载。
- **涉及平台**: NVIDIA SM100 GPU, NVIDIA SM103 GPU
- **实现入口**: 公开仓库
- **相关工作**: [Atrex-Kernel-Agent (AKA)](#atrex-aka)

[论文](https://arxiv.org/abs/2612.05815v1) · [代码](https://github.com/open-agent-infra/RSInfer)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2612.05815v1) — §3.1 Three Key Designs; §4.1–4.3 isolation, transactional updates and state identity; §6.2–6.5
- [blob 9edc1cdd8cd7c6f7378b60647ed8922ad9f0cce2 · checked 2026-12-04](https://github.com/open-agent-infra/RSInfer/blob/master/README.md) — Agent-native inference architecture, transactional updates and autonomous RSI campaigns

来源审阅: 2026-12-04.

<a id="seis"></a>

### SEIS

**SEIS: Self-Evolving Inference Systems**

2026-10 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 / 经验记忆 · 跨会话

- **对象分类**: 推理系统
- **Infra 对象**: 完整 mini-sglang 推理引擎
- **更新状态**: 已验收引擎代码、进度报告与评价结果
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
优化方法 · 经验记忆 / 搜索进化 · 跨会话

- **对象分类**: 推理系统；兼及：内核优化
- **分类说明**: 主要改进推理服务的整体配置和执行，部分配方包含内核改动；不把项目能力直接视为 Arbor 论文结果。
- **Infra 对象**: 推理服务的配置、框架与算子
- **更新状态**: 可重放的配置／补丁配方、测量与失败经验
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

2026-06 · 论文方法 · arXiv · arXiv v2
优化方法 · 经验记忆 / 搜索进化 · 任务内

- **对象分类**: 推理系统；兼及：内核优化
- **分类说明**: 系统配置、框架修复和内核重写共同服务实际推理任务；按系统级优化主归类，内核作为交叉对象。
- **Infra 对象**: 跨框架、配置与算子的系统优化
- **更新状态**: 系统优化树、知识账本与按证据调整的搜索顺序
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
优化方法 · 经验记忆 / 搜索进化 · 任务内 / 跨运行

- **对象分类**: 推理系统；兼及：内核优化
- **分类说明**: 本条同时覆盖 GPU 内核与完整推理服务；按包含端到端验收的推理系统主归类，并保留内核交叉引用。
- **Infra 对象**: GPU 算子和完整模型推理服务
- **更新状态**: 实机验收后的工作流记忆、洞察与经验卡片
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

<a id="inferrsi"></a>

### InferRSI

**InferRSI: Evidence-driven inference optimization with reusable knowledge**

— · 项目 · Project technical write-up
优化方法 · 经验记忆 / 搜索进化 · 跨运行

- **对象分类**: 推理系统
- **Infra 对象**: 推理引擎、模型接入与多模态执行路径
- **更新状态**: 已验收引擎改动、逐轮证据与经审阅的知识库发现
- **反馈与更新**: 冻结质量与性能协议，以逐轮证据指导引擎改动；经审阅的发现写入知识库，供后续优化运行检索。
- **证据与发现**: 提供真实模型案例、成对的知识开关实验流程和独立进程终测，并明确标注质量未通过或结论未定的结果。
- **适用边界**: 知识晋级仍需审阅，不是全自动自我修改。知识开关是评测流程，不等于已证实普遍学习收益；功能接入与通过质量门槛的提速分别看待。
- **涉及平台**: Ascend NPU, NVIDIA GPU
- **实现入口**: 公开仓库
- **行业或社区可见度**: 公开项目已有 238 stars（2026-12-04 快照），并提供可追踪的推理项目与上游优化案例。 [依据](https://github.com/InferMatrixLab/InferRSI)

[代码](https://github.com/InferMatrixLab/InferRSI) · [技术说明](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)

**来源定位**

- [blob 57aef7b8cce9b0dbf4d800c9a7355e65848730f1 · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/README.md) — How It Works: outer and inner loops; Selected Results and validation status
- [blob 9aa77f482be81939cd95624c7989e2fb34fa29ac · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/architecture.md) — Module responsibilities and current knowledge/harness boundaries
- [blob 1edfb66cec43998d7366e040e86d3199050d131d · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/benchmarks/benchmark-comparison.md) — Paired knowledge-on/off campaigns; evidence and corpus boundaries
- [technical write-up · checked 2026-12-04](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md) — InferRSI technical introduction and measured inference cases

来源审阅: 2026-12-04.

<a id="kern"></a>

### kern

**kern: Manifest-Based Inference Execution and Agent-Driven Optimization**

— · 项目 · Project case study
优化方法 · 搜索进化 / Harness 进化 · 跨运行

- **对象分类**: 推理系统；兼及：内核优化
- **分类说明**: 按实际服务负载下的前向执行和 Manifest 优化归推理系统；内核是其中的优化对象，不能仅由服务收益推断内核级收益。
- **Infra 对象**: 实际服务负载下的模型前向执行、Manifest 与 GPU 算子
- **更新状态**: 已验收 Manifest／内核及按运行证据修订的简报和回归门槛
- **反馈与更新**: 将已验收的 Manifest 和算子用于下一轮服务，并据运行证据修订任务简报、性能归因与回归门槛。
- **证据与发现**: 公开 Qwen3.8-27B 在 GB300 上的三轮 AgentX 回放案例，分别比较初始 Manifest、优化后版本和原生 vLLM，并记录优化流程本身的改动。
- **适用边界**: 该案例限于单模型、单卡和一种流量；基准主要计前向执行，原生 vLLM 仍有更好的尾延迟。人工设定预算并停止运行，不能据此推断跨任务学习。
- **涉及平台**: NVIDIA GB300
- **实现入口**: 公开仓库
- **行业或社区可见度**: 公开仓库有 254 stars（2026-12-04 快照），并发布 vLLM 与 SGLang 集成及可追踪的优化案例。 [依据](https://github.com/pegainfer-project/kern)
- **日期备注**: The documented campaign ran on 2026-09-25–26; the project's first release month is unconfirmed.

[代码](https://github.com/pegainfer-project/kern) · [技术说明](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)

**来源定位**

- [blob e55edaf26008688188be17724b78bd2934f0db85 · checked 2026-12-04](https://github.com/pegainfer-project/kern/blob/master/README.md) — What agents have done with it; Architecture; Agents change the whole stack
- [blob 2a8cb2f02c4d74b6ed04299e039ad9ef68a10827 · checked 2026-12-04](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md) — How the loop turns §§3–5; Results; What the loop learned; Limits

来源审阅: 2026-12-04.

<a id="training"></a>

## 训练系统

<a id="infrarsi"></a>

### InfraRSI

**InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**

2026-11 · 论文方法 · arXiv · arXiv v1
优化方法 · 经验记忆 / 搜索进化 / 模型引导 · 任务内 / 跨硬件

- **对象分类**: 训练系统；兼及：内核优化
- **分类说明**: 主要对象是训练执行中的配置、代码与通信耦合；内核参与联合搜索。性能／内存模型更新属于机制，不单独成为 Infra 类别。
- **Infra 对象**: 分布式训练执行、算子与启动配置
- **更新状态**: 候选配置／代码、在线先验、时间／内存预测模型与跨硬件经验
- **反馈与更新**: 用执行时间、OOM 和验证结果修正先验及性能/内存模型，沉淀跨硬件经验指导后续搜索。
- **证据与发现**: 联合搜索配置与代码，记录失败成本，并区分运行内先验修正和跨环境经验。
- **适用边界**: 原始实验是训练，不能把其收益写成推理服务结果；公开实现与论文实验需固定各自版本。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2611.11558v1) · [代码](https://github.com/TokenRhythm/InfraRSI)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2611.11558v1) — Five-stage workflow; online prior revision; cross-hardware experience bank

来源审阅: 2026-12-04.

<a id="researchboost-agent"></a>

### ResearchBoost-Agent

**ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**

2026-10 · 项目 · Project technical release
优化方法 · 搜索进化 / 评测反馈 · 任务内

- **对象分类**: 训练系统；兼及：内核优化
- **分类说明**: 整体目标是保持训练语义的执行效率与显存使用，热点算子是其中的优化手段；按训练系统主归类。
- **Infra 对象**: 保持训练语义的代码执行、热点算子与显存使用
- **更新状态**: 保留的最佳训练实现、测量、成败与工作日志；裁判冻结
- **反馈与更新**: 从当前最佳实现继续剖析和修改热点，以冻结裁判筛选并保留候选，将成败、测量和日志用于后续优化。
- **证据与发现**: 公开真实训练案例、短程数值核验和独立终验工作流；官方技术文章解释反馈如何指导下一步，并另有 Ascend 910C 实测与工具链分支。
- **适用边界**: 按任务内程序进化收录，不把静态技能卡或会话恢复当作跨任务学习。位级与统计验收的保证不同，短程检查不能替代长程训练验证。
- **涉及平台**: NVIDIA GPU, Ascend 910C NPU
- **实现入口**: 公开仓库
- **行业或社区可见度**: 公开仓库有 609 stars（2026-12-04 快照），提供项目技术发布、案例代码与社区使用记录。 [依据](https://github.com/DAGroup-PKU/ResearchBoost-Agent)

[代码](https://github.com/DAGroup-PKU/ResearchBoost-Agent) · [博客](https://ydove0324.github.io/hx_resume/blog/researchboost/) · [技术说明](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)

**来源定位**

- [blob f54fd9dd39aaee9b21c845119ec60129fbd1f477 · checked 2026-12-04](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/README.md) — News: 2026-10-19 public release and 2026-11-30 Ascend branch; How it works: A run and The judge
- [checked 2026-12-04](https://ydove0324.github.io/hx_resume/blog/researchboost/) — §3 Eval and actionable feedback; §4 frozen evaluation, single-hypothesis rounds and retained progress
- [blob 3b8b2f2359caa1e98274295ef56de6e5587a6582 · checked 2026-12-04](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md) — Goal mode; Layout: WORK_LOG.md, run evidence and FINAL.json; persistent session and external final check
- [checked 2026-12-04](https://ai4ai-for-anything.github.io/blog/ascend-910c/) — Optimization cases on Ascend 910C; platform-specific measurements and toolchain/skill scope

来源审阅: 2026-12-04.

<a id="scheduling"></a>

## 资源调度

<a id="alphaevolve"></a>

### AlphaEvolve · Infra

**AlphaEvolve: A coding agent for scientific and algorithmic discovery**

2025-06 · 论文方法 · arXiv · arXiv v1
优化方法 · 搜索进化 · 反哺 AI 计算栈

- **对象分类**: 资源调度；兼及：内核优化 / 训练系统
- **分类说明**: 以数据中心调度应用作为主归属，并交叉标注训练执行与内核案例；仅限 §3.3 的计算基础设施应用，不纳入数学发现。
- **Infra 对象**: 数据中心调度、训练内核与编译后代码
- **更新状态**: 已评价程序库与被选作后续父代的基础设施实现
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

## 评测与分析

<a id="rsibench-infra"></a>

### RSIBench-Infra

**RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?**

2026-11 · 评测与集成 · arXiv · arXiv v2
评测与分析 · 评测反馈 · 评价与集成

- **对象分类**: 推理系统；兼及：训练系统 / 内核优化
- **分类说明**: 是覆盖训练、推理与内核的软件栈评测资源；推理为主索引，其余任务显式标注，不把环境当作自学习优化器。
- **Infra 对象**: 生产规模训练与推理软件栈
- **记录状态**: 任务提交、独立部署、质量与端到端计时记录；环境不声明学习
- **反馈与更新**: 让代理改动引擎、算子和指令层，以独立部署、质量约束和端到端计时评价基础设施改进。
- **证据与发现**: 面向多模型、多模态和多加速器任务；评价对象与主题直接相交。
- **适用边界**: 任务级加速不自动证明跨任务学习；训练/推理子集与任务覆盖需分开报告。
- **涉及平台**: NVIDIA GPU, Ascend NPU
- **实现入口**: 公开项目页或产物；未确认完整实现

[论文](https://arxiv.org/abs/2611.24395v2) · [项目](https://rsibench-infra.github.io/)

**来源定位**

- [arXiv v2](https://arxiv.org/abs/2611.24395v2) — Benchmark tasks; OCI submission protocol; independent evaluation

来源审阅: 2026-12-04.

<a id="cudanalyst"></a>

### CUDAnalyst

**Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**

2026-05 · 分析研究 · ICML 2026 · arXiv v1
评测与分析 · 评测反馈 · 评价与集成

- **对象分类**: 内核优化
- **Infra 对象**: 算子优化代理从工具反馈到执行计划的决策
- **记录状态**: 冻结的算子状态、受控反馈干预与后续规划记录
- **反馈与更新**: 冻结算子状态，对调试器、分析器和 profiler 反馈作受控干预，分析它们如何改变下一步计划。
- **证据与发现**: 给出计划、摘要与反馈来源的归因实验，并检查跨模型、工作负载及 CPU Numba 的一致性。
- **适用边界**: 这是闭环优化的分析工具，不是自进化优化器；决策归因不能直接视为完整优化流程的因果加速。
- **涉及平台**: NVIDIA GPU, CPU / Numba
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2605.26720v1) · [代码](https://github.com/yuxuan-z19/cudanalyst) · [出版页](https://proceedings.mlr.press/v306/chong26b.html)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2605.26720v1) — §3.1–3.4 feedback intervention and attribution; §4 empirical study; §5.1–5.5 generalization; §6 limitations
- [blob e42d9c70dc7ab1d7670de9a03767f514b8ac2053 · checked 2026-12-04](https://github.com/yuxuan-z19/cudanalyst/blob/master/readme.md) — CUDAnalyst paper, feedback interventions and experiment code

来源审阅: 2026-12-04.

<a id="inferencebench"></a>

### InferenceBench

**InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**

2026-05 · 评测与集成 · arXiv · arXiv v1
评测与分析 · 评测反馈 · 评价与集成

- **对象分类**: 推理系统
- **Infra 对象**: 可运行的 LLM 推理服务
- **记录状态**: 候选服务实现、执行轨迹与质量／性能评价记录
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

2026-01 · 评测与集成 · arXiv · arXiv v1
评测与分析 · 评测反馈 · 评价与集成

- **对象分类**: 内核优化；兼及：推理系统
- **分类说明**: 主要评价并集成生成内核，同时覆盖真实推理轨迹和引擎接入；属于闭环支撑资源。
- **Infra 对象**: 真实 Serving 轨迹上的算子与引擎集成
- **记录状态**: 真实负载定义、候选内核、评价记录与引擎集成产物
- **反馈与更新**: 统一工作负载、候选实现和评测记录，并将已选算子替换回推理引擎，连接生成、评价与部署。
- **证据与发现**: 直接为 AI 改进推理内核的闭环提供接口与真实工作负载，而非单独列举一个算子库。
- **适用边界**: 它是闭环评价与集成环境；是否形成持续学习，取决于接入代理和其经验更新协议。
- **涉及平台**: NVIDIA GPU
- **实现入口**: 公开仓库

[论文](https://arxiv.org/abs/2601.00227v1) · [代码](https://github.com/flashinfer-ai/flashinfer-bench)

**来源定位**

- [arXiv v1](https://arxiv.org/html/2601.00227v1) — FlashInfer Trace; benchmarking; dynamic substitution / apply

来源审阅: 2026-12-04.
