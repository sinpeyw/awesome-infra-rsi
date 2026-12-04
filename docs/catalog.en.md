# Awesome Infra RSI · Annotated catalog

> Generated from data/resources.json. After editing metadata, run python scripts/catalog.py build.

[Home](../README.md) · [中文](catalog.md) · [BibTeX](../references.bib) · [Mechanisms](mechanisms.en.md)

**40 paper-backed methods · 8 projects · 4 evaluation / analysis works** · Updated 2026-12-04

Performance claims are author-reported; 0 entries independently reproduced by this catalog.

Methods identify updated state, reuse scope, findings and limits; evaluation resources describe their records and study targets. Primary sources include section locators and reviewed versions; this is not a full peer review, code audit or independent reproduction.

[Kernel Optimization](#kernels) · [Compiler Optimization](#compilers) · [Inference Systems](#inference) · [Training Systems](#training) · [Resource Scheduling](#scheduling) · [Evaluation and Analysis](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a><a id="kernels"></a>

## Kernel Optimization

<a id="compoundingkernel"></a>

### CompoundingKernel

**CompoundingKernel: Self-Improving from Zero to First**

2026-11 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: GPU kernel implementations
- **Updated state**: Archives of correct implementations, derivation links and search history
- **Feedback and update**: Maintains correct kernels and lineage per problem; a controller reads this archive to choose parents and directions for externally checked descendants.
- **Evidence and findings**: Studies reliable evaluation throughput, search control and reuse of an implementation archive.
- **Limitations**: Supports accumulated code and search-state improvement within a problem, not model-weight learning, cross-task generalization or a current leaderboard rank.
- **Platforms in scope**: NVIDIA B200
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2611.19230v2) · [Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)

**Source locations**

- [arXiv v2](https://arxiv.org/abs/2611.19230v2) — Abstract: per-problem archive, lineage and controller

Sources reviewed: 2026-12-04.

<a id="forgekernel"></a>

### ForgeKernel

**ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**

2026-11 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Memory · Across runs / Across tasks

- **Target categories**: Kernel Optimization
- **Infra target**: Hardware kernels including attention and MoE
- **Updated state**: Accepted kernel lineage and independently validated hardware-mechanism knowledge
- **Feedback and update**: Promotes validated kernels into next-generation references while accumulating independently tested hardware mechanisms as reusable cross-run knowledge.
- **Evidence and findings**: Distinguishes within-run architectural replanning from cross-run reference promotion and reports multi-generation experiments.
- **Limitations**: The paper's multi-hardware results differ from public implementation coverage; the launch design limits the self-evolution script to CuTe DSL tasks.
- **Platforms in scope**: NVIDIA GPU, Ascend NPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2611.04998v1) · [Code](https://github.com/OpenBMB/ForgeKernel)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2611.04998v1) — §3.4 Self-Evolution; §3.5 Knowledge Validation and Reuse; §4.3 experiments
- [checked 2026-12-04](https://github.com/OpenBMB/ForgeKernel/blob/main/docs/design/v1-launch.md) — §11 The self-evolution script

Sources reviewed: 2026-12-04.

<a id="kernelseek"></a>

### KernelSeek

**Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**

2026-11 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Deep optimization of dependency-free FlashAttention
- **Updated state**: Implementation lineage, evaluation results and optimization questions for the next generation
- **Feedback and update**: Its evolutionary variant retains implementation lineage and evaluations; a strategist uses this history to pose testable questions for subsequent parallel mutations.
- **Evidence and findings**: Compares question guidance, a tool-rich agent and evolutionary search, analyzing question reuse across Hopper and Blackwell attention cases.
- **Limitations**: The question bank largely derives from human experience; autonomous replacement of human steering and other-operator transfer remain unproven. flash-cuda is a kernel artifact, not the full agent.
- **Platforms in scope**: NVIDIA Hopper GPU, NVIDIA Blackwell GPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2611.03517v1) · [Artifacts](https://github.com/Snowflake-AI-Research/flash-cuda)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2611.03517v1) — §2.4–2.6 question bank and evolutionary variant; §5.5 Questions and Evolutionary Search; §5.6 Reuse
- [blob 9972a4f554b2ae904718acfa3d4a35e01b226e66 · checked 2026-12-04](https://github.com/Snowflake-AI-Research/flash-cuda/blob/main/README.md) — Dependency-free FlashAttention-3 CUDA/PTX implementation; generated-kernel release scope

Sources reviewed: 2026-12-04.

<a id="modelblaster"></a>

### ModelBlaster

**ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**

2026-11 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory · Across tasks / Across hardware

- **Target categories**: Kernel Optimization; also: Inference Systems
- **Classification scope**: Primarily cross-backend kernel optimization, also covering subgraph and whole-model execution. Model-level execution transformations are distinct from model-capability training.
- **Infra target**: Kernels, subgraphs and whole-model execution across backends
- **Updated state**: A long-term performance knowledge base and textual optimization policy; model weights stay fixed
- **Feedback and update**: Accumulates performance states, transformations and outcomes in long-term memory, using actor–critic textual feedback for later kernel and model optimization.
- **Evidence and findings**: Evaluates CUDA, OpenCL and RVV, with cross-target transfer, model-level optimization and analysis of learned memory.
- **Limitations**: Uses inference-time contextual learning with fixed weights. The current repository emphasizes Zephyr/RISC-V and does not establish release of every paper backend.
- **Platforms in scope**: NVIDIA GPU, Qualcomm GPU, RISC-V RVV
- **Implementation availability**: Public repository
- **Related work**: [KernelBlaster](#kernelblaster)

[Paper](https://arxiv.org/abs/2611.04104v1) · [Code](https://github.com/ucb-bar/ModelBlaster)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2611.04104v1) — §3.1.3 Persistent Long-Term Memory; §3.1.4 Actor–Critic Textual Gradient Descent; §3.2; §4.2–4.5
- [blob e99b94778009a2bd6df23439e6b9643e25e702b5 · checked 2026-12-04](https://github.com/ucb-bar/ModelBlaster/blob/main/README.md) — Overview and Zephyr/RISC-V optimization workflow

Sources reviewed: 2026-12-04.

<a id="areal-rsi-kernels"></a>

### AReaL-RSI · Kernel scope

**AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Harness Evolution / Memory · Across runs

- **Target categories**: Kernel Optimization
- **Infra target**: Actual GPU kernel optimization tasks, with research roles, experience and procedures as the optimization mechanism
- **Updated state**: Research roles, experience, skills and procedures for subsequent research runs
- **Feedback and update**: Shares experience with provenance and applicability conditions, then reviews and revises researcher orientations, knowledge and skills for later campaigns.
- **Evidence and findings**: Includes seven KernelBench tasks and parallel-coordination comparisons, with fixed-seed final reevaluation on an exclusively allocated GPU.
- **Limitations**: Scoped to GPU kernels. Matched-compute scaling and causal benefits from cross-campaign harness evolution remain unestablished; the aggregate mixes correctness and speed. The public repository is the general framework; release coverage of every paper task and reevaluation script has not been confirmed.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2610.18083v1) · [Code](https://github.com/areal-project/AReaL-RSI)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.18083v1) — §3 Conditional Memory Sharing; §4 Experience-Driven Evolution of Researcher Harnesses; §5.1–5.3
- [blob e5b4fe30ea58c927d6dc12d5c697e423b45c128e · checked 2026-12-04](https://github.com/areal-project/AReaL-RSI/blob/main/README.md) — Paper identity; Highlights: persistent execution, reusable experience and auditable research; Research Examples

Sources reviewed: 2026-12-04.

<a id="ascendevolve"></a>

### AscendEvolve

**Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Ascend NPU kernel synthesis and optimization
- **Updated state**: Evaluated candidate kernels and optimization experience accumulated within a task
- **Feedback and update**: Uses version-checked hardware knowledge to interpret outcomes and accumulates candidates and experience in a two-stage evolutionary search.
- **Evidence and findings**: Separately ablates external knowledge, experience and mechanism-level synthesis, analyzing their effects on exploration.
- **Limitations**: The platform knowledge base is immutable during search; candidates and experience evolve, not the platform knowledge itself. Official code is not confirmed.
- **Platforms in scope**: Ascend NPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2610.27588v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.27588v1) — §3.2–3.5 knowledge, experience and evolutionary search; §4.3–4.6 ablations

Sources reviewed: 2026-12-04.

<a id="cannbot-cake"></a>

### CANNBot-CAKE

**CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory / Harness Evolution · Across runs

- **Target categories**: Kernel Optimization
- **Infra target**: Ascend kernel generation, DSL routing and optimization tooling
- **Updated state**: The versioned, source-linked CAKE Book and reviewed routing, skill and repair updates
- **Feedback and update**: CAKE Book records versioned run experience; a persistent agent proposes routing, skill and repair updates from CI evidence for human-reviewed reuse.
- **Evidence and findings**: Reports routing observations, operator-evolution cases and operational experience, distinguishing task-local evolution from system-level improvement.
- **Limitations**: The evaluation does not isolate CAKE Book’s causal benefit. The paper points to GitCode; the public GitHub plugin is CAKE2 and does not establish a complete paper-code release.
- **Platforms in scope**: Ascend 950PR NPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2610.31034v1) · [Project](https://gitcode.com/cann/cannbot-skills) · [Artifacts](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.31034v1) — §3 Adaptive Routing; §4 Evolutionary Optimization; §5.1–5.4 CAKE Book and governance; §6.2

Sources reviewed: 2026-12-04.

<a id="evolving-agent-teams"></a>

### EAT · Kernel scope

**Evolving Agent Teams**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Harness Evolution / Memory · Across sessions

- **Target categories**: Kernel Optimization
- **Infra target**: Expert-level GPU kernel implementations, with teams and coordination as the optimization mechanism
- **Updated state**: Team roles, coordination rules, knowledge organization and persistent kernel artifacts
- **Feedback and update**: A supervisor revises roles, coordination and knowledge management from outcomes, passing findings and kernel versions to later teams through persistent files.
- **Evidence and findings**: Reports budget-controlled progress curves, team-mechanism ablations and expert comparisons on tasks including FlashInfer kernels.
- **Limitations**: Scoped to actual kernel experiments. Team-configuration evolution does not update backbone weights or independently establish continual cross-task capability growth.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2610.36848v1) · [Code](https://github.com/caoshiyi/EAT)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.36848v1) — §3.2 Evolving Agent Teams; §3.3 MLA Decode; §4.1–4.7
- [blob a8b74be069f8130673daf55c2c1875c61e9add7f · checked 2026-12-04](https://github.com/caoshiyi/EAT/blob/main/README.md) — Evolving teams, persistent shared knowledge and kernel experiments

Sources reviewed: 2026-12-04.

<a id="rngd-kernel-loop"></a>

### RNGD Kernel Loop

**A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory / Search & Evolution · Across sessions

- **Target categories**: Kernel Optimization
- **Infra target**: Three RNGD NPU kernels for Gemma decoding
- **Updated state**: A target-hardware knowledge base, Design Tree and accepted kernel implementations
- **Feedback and update**: Builds and revises target knowledge from checked documentation, microbenchmarks and compiler errors, retaining design trees and accepted kernels across agents.
- **Evidence and findings**: Reports a 12-day shared-device case with public prompts, profiling and acceptance tools, including knowledge revalidation after toolchain changes.
- **Limitations**: A three-kernel competition case, not general NPU transfer evidence. Public material centers on prompts and measurement tools; complete experiment artifacts are not confirmed.
- **Platforms in scope**: FuriosaAI RNGD NPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2610.38329v1) · [Artifacts](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.38329v1) — §III Experimental Setup; §IV Onboarding the Agent; §V Loop Architecture and Design Trees; §VI Results
- [blob ebc95c6cc2eac8d6a6bc1024ce347e738fc6101d · checked 2026-12-04](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop/blob/main/README.md) — Public prompts, profiling and acceptance-test materials

Sources reviewed: 2026-12-04.

<a id="areal-tik"></a>

### AReaL-TIK

**AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**

2026-09 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Classification scope**: Primarily changes coupled rollout/update kernels, so the target is kernel optimization. Training is the application context; its optimization IR represents search and evidence, not by itself compiler optimization.
- **Infra target**: Coupled rollout and update kernels in RL training
- **Updated state**: Optimization derivation graphs, failed candidates and numerical/performance verification evidence
- **Feedback and update**: An optimization IR retains derivations, failed candidates and verification evidence; later branches reuse this history and promote kernels meeting numerical and latency constraints.
- **Evidence and findings**: Evaluates kernel search and end-to-end PPO/GRPO training, emphasizing numerical agreement between rollout and update paths.
- **Limitations**: Primarily an RL-training setting; isolated kernel speed is not serving speed. Strict numerical gates and specified workloads constrain admissible optimizations.
- **Platforms in scope**: NVIDIA A100, NVIDIA H20, NVIDIA H200
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2609.35140v1) · [Code](https://github.com/areal-project/AReaL-TIK)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2609.35140v1) — §4.3 Persistent Search State; §5.2–5.4; §6.1 End-to-End PPO and GRPO Training; §6.4–6.5
- [blob 6fcbdf9a4b39933fa8bc25943aa1c98d9116a57f · checked 2026-12-04](https://github.com/areal-project/AReaL-TIK/blob/main/README.md) — Optimization IR, persistent search and unified RL kernel workflow

Sources reviewed: 2026-12-04.

<a id="kernelzero"></a>

### KernelZero

**KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**

2026-09 · Paper-backed method · arXiv · arXiv v2
Optimizer Training · Parameter Learning · Across tasks

- **Target categories**: Kernel Optimization
- **Classification scope**: GPU kernels are the optimization target; Proposer/Coder weights and curriculum are the improvement mechanism. Its role is optimizer training, not training-system optimization.
- **Infra target**: GPU kernel generation and performance optimization
- **Updated state**: Proposer/Coder weights and a task curriculum driven by the coder's capability frontier
- **Feedback and update**: Alternates updates to a task proposer and kernel coder, using correctness and performance rewards to co-evolve the curriculum and model capabilities.
- **Evidence and findings**: Compares co-training, fixed-task alternatives and component ablations, evaluating generalization on kernel-generation benchmarks.
- **Limitations**: A training-stage self-play loop, not evidence of a deployed serving engine autonomously changing its weights.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2609.33074v2) · [Code](https://github.com/kcxain/KernelZero)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2609.33074v2) — §2.1 KernelZero Framework; §2.2 Proposer; §2.3 Coder; §3.2–3.3
- [blob 5c211f70be55c910336b31ca48fb149d8dd04b2e · checked 2026-12-04](https://github.com/kcxain/KernelZero/blob/master/README.md) — Co-evolving proposer/coder training and evaluation

Sources reviewed: 2026-12-04.

<a id="sage"></a>

### SAGE

**From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**

2026-09 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory · Across tasks

- **Target categories**: Kernel Optimization
- **Infra target**: Data-scarce Ascend kernel synthesis
- **Updated state**: Experience-utility estimates, retrieval choices and capacity-limited resident memory
- **Feedback and update**: Updates retrieval utility from adopted experience and execution outcomes, then consolidates useful rules into bounded resident memory.
- **Evidence and findings**: Studies task order, memory transfer across generator backbones and ablations, distinguishing retrieval from actual adoption.
- **Limitations**: Generator weights stay fixed. Memory transfer is not hardware transfer; functional success and speed are separate outcomes. Official code is not confirmed.
- **Platforms in scope**: Ascend NPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2609.35568v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2609.35568v1) — §3.3 Adoption-Traced Utility Estimation; §3.4 Utility-Gated Consolidation; §4.4–4.6

Sources reviewed: 2026-12-04.

<a id="kope"></a>

### KOPE

**Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**

2026-08 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory · Across tasks / Across hardware

- **Target categories**: Kernel Optimization
- **Infra target**: Kernel optimization on Ascend and other accelerators
- **Updated state**: An experience graph of decisions, branches and execution outcomes
- **Feedback and update**: Records decisions, execution outcomes and branches in an experience graph, retrieving them under a fixed context budget for later steps and tasks.
- **Evidence and findings**: Provides memory and context-management ablations and separates cross-hardware coverage from performance.
- **Limitations**: Source-hardware memory can improve coverage while hurting target performance; inspect fixed-intersection timing and full-suite coverage together. An official code link was not confirmed.
- **Platforms in scope**: Ascend 910C, K3 accelerator
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2608.25570v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2608.25570v1) — Experience Graph Memory; Experimental Setup; Ablations; Appendix A cross-hardware transfer

Sources reviewed: 2026-12-04.

<a id="agenticcann"></a>

### AgenticCANN

**AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**

2026-07 · Paper-backed method · arXiv · arXiv v3
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Ascend C operator generation and performance optimization
- **Updated state**: Candidate populations selected using compilation, numerical and performance feedback
- **Feedback and update**: Adapts algorithmic and implementation variation by stage, updating the candidate population from compilation, accuracy and performance feedback.
- **Evidence and findings**: Evaluates knowledge orchestration, stage-adaptive evolution and production-operator cases.
- **Limitations**: The six-level knowledge hierarchy is curated prior knowledge, not self-updating memory. Main experiments use a private 54-operator set; official implementation is not confirmed.
- **Platforms in scope**: Ascend 910B NPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2607.26661v3)

**Source locations**

- [arXiv v3](https://arxiv.org/html/2607.26661v3) — §3.1 Knowledge-Orchestrated Generation; §3.2 Stage-Adaptive Evolution; §4.1–4.4

Sources reviewed: 2026-12-04.

<a id="atrex-aka"></a>

### Atrex-Kernel-Agent (AKA)

**Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**

2026-07 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Production inference kernels and traced shape distributions
- **Updated state**: Accepted kernels, performance diagnoses, iteration memory and retained baselines
- **Feedback and update**: Records profiling, accepted kernels and iteration memory; on stagnation, selectively masks memory while retaining the baseline and evidence for restarted search.
- **Evidence and findings**: Atrex-Bench traces 30 operators and 440 shapes; controlled agent cases distinguish genuine target-DSL kernels from PyTorch fallbacks.
- **Limitations**: Static GPU Wiki references are not themselves learning. Paper cases and current AKA v0.4 Git-history and multi-agent protocols have separate evidence.
- **Platforms in scope**: NVIDIA H20, XPU-A (anonymized)
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2607.14541v1) · [Code](https://github.com/alibaba/atrex-kernel-agent) · [Project](https://github.com/alibaba/atrex-bench)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2607.14541v1) — §3 Atrex-Bench; §4.3 correctness illusion; §5.2–5.3 retained run state and optimization dropout; §5.4–5.6 cases
- [blob e0001584e8960c59b2cffe1e32a1cb5cf83677d4 · checked 2026-12-04](https://github.com/alibaba/atrex-kernel-agent/blob/main/README.md) — AKA v0.4 accepted full-evaluation Git history, private runs and peer refs

Sources reviewed: 2026-12-04.

<a id="davinci-kernel"></a>

### daVinci-kernel

**daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**

2026-06 · Paper-backed method · arXiv · arXiv v3
Optimizer Training · Parameter Learning / Memory · Across tasks

- **Target categories**: Kernel Optimization
- **Classification scope**: CUDA/Triton kernels are the final target; skills and agent weights are optimizer state. Training-phase optimizer learning does not imply online training inside a deployed engine.
- **Infra target**: CUDA and Triton kernel generation and optimization
- **Updated state**: A feedback-filtered skill library and the weights of selection, generation and summarization agents
- **Feedback and update**: Summarizes verified trajectories into skills, admits them through feedback checks, and jointly trains skill-selection, generation and summarization agents.
- **Evidence and findings**: Provides complementary skill-library and joint-RL ablations, training dynamics and test-time scaling experiments.
- **Limitations**: Training-stage co-evolution and test-time skill use are distinct; the results do not establish online model updates in production serving.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2606.16497v3) · [Code](https://github.com/GAIR-NLP/daVinci-kernel)

**Source locations**

- [arXiv v3](https://arxiv.org/html/2606.16497v3) — §3.2 Skill Library; §3.3–3.5 agents; §3.7 Joint Reinforcement Learning; §4.3–4.5
- [blob 3f50853b9c99f1c91798d4d59f50435f2b2a7f87 · checked 2026-12-04](https://github.com/GAIR-NLP/daVinci-kernel/blob/main/README.md) — Paper identity, skill-library and training workflow

Sources reviewed: 2026-12-04.

<a id="mkevolve"></a>

### MKEvolve

**MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**

2026-06 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Multi-kernel programs with decomposition, restructuring and fusion
- **Updated state**: Verified subprograms, compositions and performance beam-search state
- **Feedback and update**: Retains verified subprograms and compositions, using performance-scored beam search to evolve decomposition, fusion and kernel implementations.
- **Evidence and findings**: Compares whole-program generation with modular evolution, evaluating composed programs through numerical checks and cheating detection.
- **Limitations**: Task-local program search, not cross-task learning. The paper’s ModularKernelEvolution repository was unavailable at review, so no public implementation is claimed.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2607.20501v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2607.20501v1) — §3 Methodology: LLMEvolveKernel, LLMSplit and fusion agents; §4 Experiments

Sources reviewed: 2026-12-04.

<a id="ako4x"></a>

### AKO4X

**AKO4X: Campaign-based kernel optimization with optional harness co-evolution**

2026-05 · Project · Project technical write-up
Optimization Method · Search & Evolution / Harness Evolution · Across runs

- **Target categories**: Kernel Optimization
- **Infra target**: Multi-round search and optimization harnesses for individual kernels
- **Updated state**: Cross-round candidate archives; optional reviewed knowledge, template and tool updates
- **Feedback and update**: A master seeds successive rounds from accepted variant archives; an optional mode also gates retrospective changes to knowledge, templates and tools.
- **Evidence and findings**: Publishes multi-round workflows, a technical report and FlashInfer contest cases on B200, distinguishing three operating modes.
- **Limitations**: Archives support rounds for one operator, not automatic cross-task learning. Harness co-evolution is opt-in; AKO4ALL’s static skill protocol does not provide that mechanism.
- **Platforms in scope**: NVIDIA B200
- **Implementation availability**: Public repository
- **Industry or community visibility**: Publishes its MLSys 2026 FlashInfer contest system and report; the repository has 88 stars at the 2026-12-04 snapshot. [Source](https://github.com/TongmingLAIC/AKO4X)

[Code](https://github.com/TongmingLAIC/AKO4X) · [Write-up](https://tongminglaic.github.io/AKO/) · [Project](https://github.com/TongmingLAIC/AKO4ALL)

**Source locations**

- [blob b578a89681cde69e7d0c90eae543ad271367017f · checked 2026-12-04](https://github.com/TongmingLAIC/AKO4X/blob/main/README.md) — News 2026-05-31 release; comparison with AKO4ALL; Three Operating Modes; Results
- [checked 2026-12-04](https://tongminglaic.github.io/AKO/) — AKO4ALL / AKO4X comparison, campaign workflow and technical report

Sources reviewed: 2026-12-04.

<a id="htam"></a>

### HTAM

**HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**

2026-05 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: GPU operator optimization
- **Updated state**: Feedback-revised hierarchical experience-graph nodes, edges and state transitions
- **Feedback and update**: Organizes directions, local strategies and transitions in a hierarchical memory graph, updating it from execution feedback for later action selection.
- **Evidence and findings**: Reports operator experiments, backend and benchmark transfer analysis, and memory-structure and action-selection ablations.
- **Limitations**: Labelled as task-local reuse; backend transfer alone does not establish continual memory learning across tasks. Official implementation is not confirmed.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2605.29734v2)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2605.29734v2) — §4.1–4.3 Hierarchical Transition-Attended Memory; §5.4 Backend and Transfer Analysis; §5.5 Ablation Study

Sources reviewed: 2026-12-04.

<a id="kernel-foundry-experts"></a>

### Kernel Foundry · Multi-expert

**Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**

2026-05 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Search & Evolution / Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Diagnosis-driven GPU kernel optimization
- **Updated state**: Multi-island candidate archives and retrievable experience generated from diagnoses
- **Feedback and update**: Combines multi-island candidate evolution with diagnosis, collecting optimization experience for retrieval in later candidate generation.
- **Evidence and findings**: Reports KernelBench experiments and ablations of multi-expert diagnosis, experience feedback and search components.
- **Limitations**: Distinct from ISL’s KernelFoundry. Labelled as task-local reuse rather than validated continual cross-task learning; official code is not confirmed.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed
- **Related work**: [KernelFoundry · ISL](#kernelfoundry-isl)

[Paper](https://arxiv.org/abs/2605.30359v2)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2605.30359v2) — §3.3.1 Evolution; §3.3.2 Diagnosis and Experience-Guided Feedback; §3.4 Domain Knowledge Collection; §4.3–4.4

Sources reviewed: 2026-12-04.

<a id="autokernel"></a>

### AutoKernel

**AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**

2026-03 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Triton/CUDA kernels on whole-model hot paths
- **Updated state**: Accepted hot-path kernels, result ledgers and starting points for later search
- **Feedback and update**: Retains verified implementations and a results ledger through edit–measure–keep/revert cycles, allocating further effort by model-runtime contribution.
- **Evidence and findings**: Provides staged correctness checks, multi-kernel orchestration and model-level evaluation, distinguishing local gains from final outcomes.
- **Limitations**: Task-local program evolution under a fixed agent and verifier. Hardware-database support is not measured coverage, and cross-task learning is not established.
- **Platforms in scope**: NVIDIA H100, NVIDIA A100, NVIDIA RTX 4090
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2603.21331v1) · [Code](https://github.com/RightNow-AI/autokernel)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2603.21331v1) — §3.1–3.4 model profiling and retained keep/revert state; §4 Five-Stage Correctness Verification; §7–§8 evaluation

Sources reviewed: 2026-12-04.

<a id="avo"></a>

### AVO

**AVO: Agentic Variation Operators for Autonomous Evolutionary Search**

2026-03 · Paper-backed method · NeurIPS 2026 · arXiv v2
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: High-performance attention and related kernels
- **Updated state**: Kernel implementation lineage, execution feedback and subsequent exploration directions
- **Feedback and update**: Agents use implementation lineage and execution feedback to mutate, repair and verify kernels; long-horizon supervision redirects stalled search.
- **Evidence and findings**: Version 2 includes continuous evolution, matched-budget component ablations and preliminary cross-lineage sharing.
- **Limitations**: The domain knowledge base is fixed during the reported run; do not describe it as co-evolving knowledge or established long-term cross-task learning.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2603.24517v2)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2603.24517v2) — §3.3 Continuous Evolution; Appendices E/F/G

Sources reviewed: 2026-12-04.

<a id="evokernel"></a>

### EvoKernel

**Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**

2026-03 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory · Across tasks / Within task

- **Target categories**: Kernel Optimization
- **Infra target**: NPU kernel synthesis, primarily in Ascend C
- **Updated state**: Cross-task experience and stage-specific retrieval values / Q-values
- **Feedback and update**: Learns stage-specific memory values for drafting and refinement, updates retrieval Q-values from feedback and shares experience across operators.
- **Evidence and findings**: Includes retrieval-policy and multi-task-memory ablations, with experiments on additional backends.
- **Limitations**: Correctness and speedup over initial drafts are distinct outcomes; an unrelated same-name Triton repository is not treated as this paper's implementation.
- **Platforms in scope**: Ascend NPU, NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2603.10846v1) · [Project](https://evokernel.zhuo.li/)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2603.10846v1) — §3.2–3.5 value-driven memory and verification; §4.3–4.5 generalization and ablations

Sources reviewed: 2026-12-04.

<a id="kernel-smith"></a>

### Kernel-Smith

**Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**

2026-03 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Multi-backend kernels and inference-library integration
- **Updated state**: Quality-diversity archives and candidate compilation, numerical and performance feedback
- **Feedback and update**: Samples parents and inspirations from a quality-diversity archive, feeding compilation, numerical, performance and error evidence into subsequent generations.
- **Evidence and findings**: Instantiates search through OpenEvolve, evaluates NVIDIA and MetaX separately, and presents integration artifacts including SGLang and LMDeploy.
- **Limitations**: Program search is separate from the SFT/RL recipe. Public integration PRs do not establish full agent code; some aggregates zero out non-speedups.
- **Platforms in scope**: NVIDIA GPU, MetaX GPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed
- **Related work**: [OpenEvolve · Metal case](#openevolve-metal)

[Paper](https://arxiv.org/abs/2603.28342v2) · [Artifacts](https://github.com/sgl-project/sglang/pull/20778)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2603.28342v2) — §3.2 Agent Framework; §4 Training Recipe; §5.1 metrics; §5.2–5.3 backends; §6 applications

Sources reviewed: 2026-12-04.

<a id="kernelagent"></a>

### KernelAgent

**KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**

2026-03 · Project · PyTorch technical blog
Optimization Method · Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Triton inference kernels
- **Updated state**: Shared cross-round reflections, hardware diagnoses and change outcomes
- **Feedback and update**: Shares structured reflections on hardware diagnosis, edits and failures across rounds to guide subsequent optimization.
- **Evidence and findings**: The official blog reports H100 KernelBench L1 experiments and links the public optimization workflow.
- **Limitations**: Cross-round reflection is task-local; repository support is broader than the platform actually evaluated in the blog.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository
- **Industry or community visibility**: Published by PyTorch with a public implementation in meta-pytorch. [Source](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)
- The month refers to the linked technical blog, not an inferred first project release.

[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) · [Code](https://github.com/meta-pytorch/KernelAgent)

**Source locations**

- [2026-03-06](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/) — Learn across rounds through shared memory; Orchestration; performance summary
- [checked 2026-12-04](https://github.com/meta-pytorch/KernelAgent/blob/main/README.md) — Hardware-guided optimization pipeline

Sources reviewed: 2026-12-04.

<a id="kernelclaw"></a>

### KernelClaw

**KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**

2026-03 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Memory · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: GPU kernel optimization and repair
- **Updated state**: Task-local repair and optimization trajectories and failure records
- **Feedback and update**: Writes task-local repair and optimization attempts back into memory so later planning avoids repeated failures and low-yield strategies.
- **Evidence and findings**: Version 2 specifies dual memory, ablations and audited evaluation; the repository is named KernelMem.
- **Limitations**: Formerly KernelSkill; distinguishes expert long-term rules from dynamic short-term trajectories and does not establish automatic cross-task learning of that expert library.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository
- **Aliases / former names**: KernelSkill, KernelMem

[Paper](https://arxiv.org/abs/2603.10085v2) · [Code](https://github.com/0satan0/KernelMem)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2603.10085v2) — §4.3 Dual-Memory; §5.6 Ablation; Appendices H/Q/R

Sources reviewed: 2026-12-04.

<a id="kernelfoundry-isl"></a>

### KernelFoundry · ISL

**KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**

2026-03 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Search & Evolution / Harness Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Hardware-aware kernel optimization with an Intel SYCL focus
- **Updated state**: MAP-Elites archives and trajectory-revised prompt components
- **Feedback and update**: Retains a MAP-Elites archive to guide mutations and revises prompt components from search trajectories to reduce long-context degradation.
- **Evidence and findings**: Covers Intel SYCL and NVIDIA CUDA, with prompt-evolution, parameter-optimization and hardware-awareness ablations.
- **Limitations**: Main experiments use filtered task subsets, not the full KernelBench. Prompt evolution is not model training; this is distinct from the multi-expert Kernel Foundry.
- **Platforms in scope**: Intel Arc 140V, Intel Arc B580, NVIDIA RTX A6000
- **Implementation availability**: Public repository
- **Related work**: [Kernel Foundry · Multi-expert](#kernel-foundry-experts)

[Paper](https://arxiv.org/abs/2603.12440v2) · [Code](https://github.com/isl-org/kernelfoundry)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2603.12440v2) — §3.2 MAP-Elites; §3.5 Meta-Prompting; §4 hardware and filtered benchmarks; §5.1–5.5
- [blob 571ff1677a69c35a1d890ca98ebb15bc2b65951c · checked 2026-12-04](https://github.com/isl-org/kernelfoundry/blob/main/README.md) — Hardware-aware evolutionary optimizer and supported languages

Sources reviewed: 2026-12-04.

<a id="k-search"></a>

### K-Search

**K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**

2026-02 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Model Guidance / Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Complex GQA, MLA and MoE kernels
- **Updated state**: Task-local search trees, frontier actions and priorities; no weight updates inferred
- **Feedback and update**: Execution feedback revises the search tree, frontier actions and priorities; model-guided planning and local code refinement continue exploration, including non-monotonic paths.
- **Evidence and findings**: Evaluates complex FlashInfer kernels and a GPU Mode task, with emphasis on structural planning.
- **Limitations**: Evidence primarily concerns search within a problem, not demonstrated continual cross-task learning or serving gains.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2602.19128v2) · [Code](https://github.com/caoshiyi/K-Search)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2602.19128v2) — Search via Co-Evolving World Model; experiments
- [checked 2026-12-04](https://github.com/caoshiyi/K-Search/blob/main/README.md) — Overview; multi-backend task system

Sources reviewed: 2026-12-04.

<a id="kernelblaster"></a>

### KernelBlaster

**KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**

2026-02 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory · Across tasks / Across hardware

- **Target categories**: Kernel Optimization
- **Infra target**: CUDA optimization across GPU generations
- **Updated state**: A persistent CUDA knowledge base of performance states, actions and outcomes
- **Feedback and update**: Stores performance states, transformations and outcomes in a persistent CUDA knowledge base, then retrieves and updates them for future tasks.
- **Evidence and findings**: Separates in-context policy learning from parameter fine-tuning and provides verification, profiling and evaluation components.
- **Limitations**: Cross-hardware claims remain bounded by the evaluated platforms and knowledge-base construction protocol.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2602.14293v1) · [Code](https://github.com/NVlabs/KernelBlaster)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2602.14293v1) — §3 Methodology: knowledge-base construction and policy evaluation; §4 Evaluation

Sources reviewed: 2026-12-04.

<a id="kernelevolve"></a>

### KernelEvolve

**KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**

2025-12 · Paper-backed method · ISCA 2026 · arXiv v4
Optimization Method · Memory / Search & Evolution · Within task / Across sessions

- **Target categories**: Kernel Optimization
- **Infra target**: Training and inference kernels for recommendation models
- **Updated state**: Search nodes, diagnostic reports and written-back successful strategies
- **Feedback and update**: Persists search nodes and diagnostic reports to guide later context; the official report also describes writing successful strategies back into skills.
- **Evidence and findings**: Combines heterogeneous operator tests with production recommendation cases; the official blog explains skill accumulation.
- **Limitations**: Cross-session skills are described in the official report; a complete public agent implementation was not confirmed.
- **Platforms in scope**: NVIDIA GPU, AMD GPU, Meta MTIA
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2512.23236v4) · [Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)

**Source locations**

- [arXiv v4](https://arxiv.org/html/2512.23236v4) — §3.2.2 Context Memory Sub-Agent; §4–5 evaluation
- [2026-04-02](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/) — Retrieval-Augmented Knowledge Base

Sources reviewed: 2026-12-04.

<a id="accelopt"></a>

### AccelOpt

**AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**

2025-11 · Paper-backed method · MLSys 2026 · arXiv v2
Optimization Method · Memory · Across tasks

- **Target categories**: Kernel Optimization
- **Infra target**: AI accelerator kernels
- **Updated state**: Optimization-strategy memory distilled from slow–fast kernel pairs
- **Feedback and update**: Distils reusable strategies from executed slow–fast kernel pairs into an optimization memory for later tasks.
- **Evidence and findings**: NKIBench experiments study accumulated memory benefits; the repository also contains an NVIDIA workflow.
- **Limitations**: Keep the paper's Trainium evaluation separate from the repository's later GPU workflow.
- **Platforms in scope**: AWS Trainium, NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2511.15915v2) · [Code](https://github.com/zhang677/AccelOpt) · [Project](https://ppl.stanford.edu/accelopt.html)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2511.15915v2) — Optimization memory; NKIBench evaluation
- [checked 2026-12-04](https://github.com/zhang677/AccelOpt/blob/master/README.md) — Setup: AWS Trainium / NVIDIA GPU

Sources reviewed: 2026-12-04.

<a id="evoengineer"></a>

### EvoEngineer

**EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**

2025-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Program optimization of existing CUDA kernels
- **Updated state**: Implementation populations, branches and parent selection maintained using measured performance
- **Feedback and update**: Maintains a performance-scored population and uses layered traversal to select implementations for mutation, retaining branches for further search.
- **Evidence and findings**: Controls per-task trial budgets across 91 deep-learning operators, comparing search configurations and token costs.
- **Limitations**: Starts from supplied C++/CUDA implementations rather than generating the full KernelBench from scratch. Official code and cross-task memory learning are not established.
- **Platforms in scope**: NVIDIA RTX 4090
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2510.03760v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2510.03760v1) — §4.1.1 Traverse Techniques; §4.1.2 Population Management; §4.3 implementation; §5.1–5.4

Sources reviewed: 2026-12-04.

<a id="ai-cuda-engineer"></a>

### AI CUDA Engineer · Robust revision

**Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**

2025-09 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: CUDA kernel discovery under robust verification
- **Updated state**: Evaluated kernel archives and parents for further mutation and combination
- **Feedback and update**: Samples parents and combinations from evaluated kernel archives, feeding correctness and performance checks back into evolutionary search.
- **Evidence and findings**: The revised study supplies robust-kbench, automated correctness checks and search ablations, exposing misleading gains in earlier evaluations.
- **Limitations**: Uses the robust revision rather than early advertised speedups. Benchmark code and kernel archives are public; the complete agent is not confirmed.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2509.14279v1) · [Blog](https://sakana.ai/ai-cuda-engineer/) · [Project](https://github.com/SakanaAI/robust-kbench) · [Artifacts](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2509.14279v1) — §3 robust-kbench; §4 verification; §5 kernel discovery; §6 scaffolding ablations
- [blob 77aea670ccc41dd40d07dbd831a359924514e458 · checked 2026-12-04](https://github.com/SakanaAI/robust-kbench/blob/main/README.md) — Robust benchmark, verification and release scope

Sources reviewed: 2026-12-04.

<a id="eok"></a>

### EoK

**Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**

2025-09 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: RISC-V vector compute kernels
- **Updated state**: Optimization ideas and co-evolving kernel-code populations
- **Feedback and update**: Uses ideas distilled from library history as priors, jointly selecting and varying optimization ideas and code populations through performance evaluation.
- **Evidence and findings**: Provides RISC-V kernel experiments, a Mish case study and idea-guidance ablations.
- **Limitations**: Historical commits seed priors rather than online cross-task memory. Inferring individual commit value from periodic performance uses approximate attribution.
- **Platforms in scope**: RISC-V RVV
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2509.14265v1) · [Code](https://github.com/Optima-CityU/Evolution_of_Kernels)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2509.14265v1) — §3.3 Idea Pool; §3.4 Parallel Idea-Guided EoH Searches with RAG; §4.2–4.4
- [blob d9f86f32d84557980c45db27409a7aedc8ac187d · checked 2026-12-04](https://github.com/Optima-CityU/Evolution_of_Kernels/blob/main/README.md) — Evolution of Kernels paper and RISC-V optimization workflow

Sources reviewed: 2026-12-04.

<a id="gepa-kernels"></a>

### GEPA · Kernel scope

**GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**

2025-07 · Paper-backed method · ICLR 2026 (Oral) · arXiv v2
Optimization Method · Harness Evolution · Within task

- **Target categories**: Kernel Optimization
- **Classification scope**: Limited to the paper's AMD NPU/NVIDIA kernel experiments. Generator prompts evolve; generic GEPA applications are not all infrastructure work.
- **Infra target**: AMD NPU and NVIDIA CUDA kernel generation and performance optimization
- **Updated state**: Generator prompts selected, reflected on and combined using compilation and execution feedback
- **Feedback and update**: Reflects on compilation, profiling and execution feedback, retaining and combining useful prompts to update instructions used by the kernel-generation agent.
- **Evidence and findings**: Section 5.1 evaluates an early NPUEval and 35 representative KernelBench tasks, measuring NPU vector utilization and CUDA performance against PyTorch eager; Appendix M shows evolved prompts.
- **Limitations**: Scoped to kernel applications. Search and selection use the full target task set, not a held-out-task generalization test. Generic algorithm code and paper artifacts are public; release of the full kernel experiment pipeline is not confirmed.
- **Platforms in scope**: AMD XDNA2 NPU, NVIDIA V100 GPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed
- **Date note**: The month is the first arXiv submission; kernel applications are reviewed in v2 (2026-02-14).

[Paper](https://arxiv.org/abs/2507.19457v2) · [Project](https://github.com/gepa-ai/gepa) · [Artifacts](https://github.com/gepa-ai/gepa-artifact)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2507.19457v2) — §3 reflection, prompt archive and Pareto selection; §5.1 GEPA for inference-time search; Appendix M.1–M.2 kernel prompts
- [blob 6e2438b1fac3184c38a9efa9dca93417e750b08d · checked 2026-12-04](https://github.com/gepa-ai/gepa-artifact/blob/main/README.md) — Research-artifact release scope; experiment data; configuration and citation
- [blob eb3a815f6f11c779f3c14c3bd53b0008be113912 · checked 2026-12-04](https://github.com/gepa-ai/gepa-artifact/blob/main/scripts/experiment_configs.py) — get_benchmarks(): released launch configuration lists six NLP/QA/math benchmark families

Sources reviewed: 2026-12-04.

<a id="openevolve-metal"></a>

### OpenEvolve · Metal case

**OpenEvolve: Evolutionary Metal attention-kernel discovery**

2025-06 · Project · Project technical write-up
Optimization Method · Search & Evolution · Within task

- **Target categories**: Kernel Optimization
- **Infra target**: Metal attention kernels on Apple Silicon
- **Updated state**: Metal candidate archives and populations selected by numerical and performance evaluation
- **Feedback and update**: Maintains candidate archives and island populations from numerical and performance evaluation, sampling parents and inspirations for further Metal-code mutation.
- **Evidence and findings**: The author’s blog presents a concrete kernel case; after subprocess-hook, dtype and model-configuration fixes, the current example’s best of 25 iterations remains 3.2% slower than MLX.
- **Limitations**: Scoped to the Metal application rather than the generic framework. Historical blog claims differ from corrected code results; an evolutionary loop does not guarantee beating an expert baseline.
- **Platforms in scope**: Apple Silicon GPU
- **Implementation availability**: Public repository
- **Related work**: [Kernel-Smith](#kernel-smith)
- **Industry or community visibility**: OpenEvolve has 7,939 stars at the 2026-12-04 snapshot; Kernel-Smith explicitly uses it for kernel search. [Source](https://arxiv.org/html/2603.28342v2)
- The month refers to the linked technical blog, not an inferred first project release.

[Code](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt) · [Blog](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery) · [Project](https://github.com/algorithmicsuperintelligence/openevolve)

**Source locations**

- [2025-06-27](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery) — Evolutionary kernel discovery, evaluation and mixed per-case results
- [blob e7fae54c6e6795772a3ed44f982f70a884b226ae · checked 2026-12-04](https://github.com/algorithmicsuperintelligence/openevolve/blob/main/examples/mlx_metal_kernel_opt/README.md) — Validity Fixes; Current Status; committed corrected run and Known Limitations
- [arXiv v2](https://arxiv.org/html/2603.28342v2) — §3.2: Kernel-Smith explicitly instantiates OpenEvolve for GPU kernel search

Sources reviewed: 2026-12-04.

<a id="aspl-agent"></a>

### ASPL Agent (V1)

**Adaptive Self-improvement LLM Agentic System for ML Library Development**

2025-02 · Paper-backed method · ICML 2025 · arXiv v2
Optimization Method · Memory · Across tasks

- **Target categories**: Kernel Optimization
- **Infra target**: Architecture-specific ML libraries
- **Updated state**: Selected verified examples and stratified demonstration sets
- **Feedback and update**: Filters and stratifies verified solutions into demonstrations for subsequent unsolved or newly introduced operator tasks.
- **Evidence and findings**: Provides an experience-selection algorithm and system ablations; the main outcome is functional library construction.
- **Limitations**: This entry covers the 2025 V1 work. It measures functional construction rather than serving speed. Only the BMM benchmark subset is public; in-context experience does not imply weight training.
- **Platforms in scope**: Reconfigurable accelerator
- **Implementation availability**: Public repository
- **Aliases / former names**: ASPL Agent, PCL-lite

[Paper](https://arxiv.org/abs/2502.02534v2) · [Proceedings](https://proceedings.mlr.press/v267/zhang25at.html) · [Code](https://github.com/zhang677/PCL-lite) · [Blog](https://zhang677.github.io/blog_md/aspl.html)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2502.02534v2) — §3 Adaptive self-improvement learning; §6 Experiments
- [checked 2026-12-04](https://github.com/zhang677/PCL-lite/blob/master/README.md) — Self-improvement agent experiment; Guide §3: only BMM tasks are public

Sources reviewed: 2026-12-04.

<a id="compilers"></a>

## Compiler Optimization

<a id="cake-compiler"></a>

### CAKE · Compiler–Agent

**CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**

2026-08 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Harness Evolution · Across tasks

- **Target categories**: Compiler Optimization; also: Kernel Optimization
- **Classification scope**: The primary target is IR, compiler support and verification rules that evolve from kernel demands and failures; GPU kernels are co-optimized and used for validation.
- **Infra target**: GPU kernels, IR and compiler validation capabilities
- **Updated state**: CAKE IR, compiler support, static verification rules and validated kernel implementations
- **Feedback and update**: Evolves IR, lowering and static checks from new kernel requirements and failure reports, validating changes on a corpus before subsequent kernel-family search.
- **Evidence and findings**: Describes compiler–kernel co-evolution, evaluates frontier synthesis and known-kernel reproduction, and links FlashInfer integration artifacts.
- **Limitations**: Distinct from Ascend’s CANNBot-CAKE. Public PRs establish integration artifacts, not release of the complete compiler and agent.
- **Platforms in scope**: NVIDIA Blackwell GPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2608.12629v1) · [Artifacts](https://github.com/flashinfer-ai/flashinfer/pull/4262)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2608.12629v1) — §2.1 Bottom-up IR evolution; §3.2 Compiler evolution; §4 Agent workflow; §5–6

Sources reviewed: 2026-12-04.

<a id="systems"></a><a id="inference"></a>

## Inference Systems

<a id="rsinfer"></a>

### RSInfer

**RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**

2026-12 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Evaluation Feedback · Within task

- **Target categories**: Inference Systems
- **Infra target**: An LLM serving engine supporting continued updates and rollback
- **Updated state**: Independently verified engine versions, state identities and reversible update records
- **Feedback and update**: Agents modify isolated engine units transactionally, promoting identified system versions after cold verification as baselines for further optimization.
- **Evidence and findings**: Reports autonomous RSI campaigns across models, update latency, safe rollback and contract checks across configurations.
- **Limitations**: The external optimization agent is fixed. Safe mutation and engine evolution do not establish recursively growing optimizer capability; evaluation centers on the stated Blackwell workloads.
- **Platforms in scope**: NVIDIA SM100 GPU, NVIDIA SM103 GPU
- **Implementation availability**: Public repository
- **Related work**: [Atrex-Kernel-Agent (AKA)](#atrex-aka)

[Paper](https://arxiv.org/abs/2612.05815v1) · [Code](https://github.com/open-agent-infra/RSInfer)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2612.05815v1) — §3.1 Three Key Designs; §4.1–4.3 isolation, transactional updates and state identity; §6.2–6.5
- [blob 9edc1cdd8cd7c6f7378b60647ed8922ad9f0cce2 · checked 2026-12-04](https://github.com/open-agent-infra/RSInfer/blob/master/README.md) — Agent-native inference architecture, transactional updates and autonomous RSI campaigns

Sources reviewed: 2026-12-04.

<a id="seis"></a>

### SEIS

**SEIS: Self-Evolving Inference Systems**

2026-10 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution / Memory · Across sessions

- **Target categories**: Inference Systems
- **Infra target**: The complete mini-sglang inference engine
- **Updated state**: Accepted engine code, progress reports and evaluation results
- **Feedback and update**: Later sessions inherit accepted engine code, progress reports and evaluation results; parallel chains can exchange discoveries.
- **Evidence and findings**: Compares independent attempts with inherited sessions and checks engine changes through numerical and downstream-task gates.
- **Limitations**: The agent is fixed; the paper's main results use Qwen3-0.6B on H100 with single-request inference. The project page links a public scaffold reporting RTX PRO 6000 runs, not a confirmed complete reproduction of the paper.
- **Platforms in scope**: NVIDIA H100 (paper), NVIDIA RTX PRO 6000 (linked scaffold)
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2610.04646v1) · [Project](https://github.com/nehzux/SEIS) · [Artifacts](https://github.com/smth-fun/self-evolving-inference-system)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2610.04646v1) — §3.2–3.4 gates and session protocols; §5 inherited work; §6 evaluation limits
- [checked 2026-12-04](https://github.com/nehzux/SEIS/blob/main/README.md) — Engine code and reports pass between sessions
- [checked 2026-12-04](https://github.com/smth-fun/self-evolving-inference-system/blob/main/README.md) — How it works; Results; Reproducing — linked public scaffold

Sources reviewed: 2026-12-04.

<a id="hyperloom"></a>

### Hyperloom

**Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**

2026-09 · Project · ROCm technical blog
Optimization Method · Memory / Search & Evolution · Across sessions

- **Target categories**: Inference Systems; also: Kernel Optimization
- **Classification scope**: Primarily improves serving configuration and execution, with some recipes changing kernels. Project capabilities are not automatically Arbor paper results.
- **Infra target**: Serving configuration, framework source and kernels
- **Updated state**: Replayable configuration/patch recipes, measurements and failure experience
- **Feedback and update**: Sessions replay validated recipes and write back configuration, patches, measurements and failure lessons for later sessions.
- **Evidence and findings**: The official report describes end-to-end acceptance, recipe memory and operating-point sweeps; the repository lists upstream optimization records.
- **Limitations**: Reviewed as a blog-backed project; performance is author-reported. Related to Arbor, but versions, features and experiments are kept separate.
- **Platforms in scope**: AMD GPU
- **Implementation availability**: Public repository
- **Related work**: [Arbor](#arbor) · [GEAK v4](#geak)
- **Industry or community visibility**: An official ROCm technical release with a public project and upstream integration records. [Source](https://github.com/AMD-AGI/Hyperloom)
- The month refers to the linked technical blog, not an inferred first project release.

[Code](https://github.com/AMD-AGI/Hyperloom) · [Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)

**Source locations**

- [2026-09-21](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html) — How Hyperloom Works; Self-Evolving Experience for Cumulative Optimization
- [checked 2026-12-04](https://github.com/AMD-AGI/Hyperloom/blob/main/docs/conceptual/optimization-loop.md) — CLOSE; Feedback loops; artifacts

Sources reviewed: 2026-12-04.

<a id="arbor"></a>

### Arbor

**Arbor: How Search Policy Shapes Agent Behavior in System Optimization**

2026-06 · Paper-backed method · arXiv · arXiv v2
Optimization Method · Memory / Search & Evolution · Within task

- **Target categories**: Inference Systems; also: Kernel Optimization
- **Classification scope**: System configuration, framework fixes and kernel rewrites serve actual inference tasks; system-level optimization determines the primary category, with kernels as another target.
- **Infra target**: System optimization across framework, configuration and kernels
- **Updated state**: System optimization trees, a knowledge ledger and evidence-adjusted search ordering
- **Feedback and update**: Writes accepted and failed outcomes into an optimization tree and knowledge ledger; search policies re-rank and expand targets from accumulated evidence.
- **Evidence and findings**: Compares search policies with the same agent, tree, tools and evaluator, distinguishing framework fixes from kernel rewrites.
- **Limitations**: Arbor is a methods paper; Hyperloom is a related project. Its Recipe KB and production features are not automatically this paper's evaluated implementation.
- **Platforms in scope**: AMD GPU
- **Implementation availability**: Official implementation link not confirmed
- **Related work**: [Hyperloom](#hyperloom)

[Paper](https://arxiv.org/abs/2606.12563v2)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2606.12563v2) — §2.2 Optimization Tree and Knowledge Ledger; §2.3 validation; §4.2 policy comparison

Sources reviewed: 2026-12-04.

<a id="geak"></a>

### GEAK v4

**GEAK v4**

— · Project · AMD technical report
Optimization Method · Memory / Search & Evolution · Within task / Across runs

- **Target categories**: Inference Systems; also: Kernel Optimization
- **Classification scope**: This entry covers GPU kernels and complete serving systems; end-to-end serving acceptance determines the primary category, with a kernel cross-reference.
- **Infra target**: GPU kernels and whole-model inference serving
- **Updated state**: Workflow memory, insights and experience cards after hardware acceptance checks
- **Feedback and update**: Updates workflow memory, insights and learned cards after independent acceptance, then reuses them in later rounds or runs with on-device validation.
- **Evidence and findings**: The official article distinguishes kernel and end-to-end workflows; a public v4.0.0 tag pins an implementation version.
- **Limitations**: Cross-run learning is documented by the authors; read-only perf_knowledge is not an automatically updated memory. The first v4 release date was not verified.
- **Platforms in scope**: AMD GPU
- **Implementation availability**: Public repository
- **Industry or community visibility**: Published by AMD with a public v4 implementation tag. [Source](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)

[Code](https://github.com/AMD-AGI/GEAK/tree/v4.0.0) · [Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)

**Source locations**

- [GEAK v4 report](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html) — Evolution; kernel workflow; evidence-gated learning loop
- [v4.0.0](https://github.com/AMD-AGI/GEAK/blob/v4.0.0/README.md) — Cross-round memory; repository layout

Sources reviewed: 2026-12-04.

<a id="inferrsi"></a>

### InferRSI

**InferRSI: Evidence-driven inference optimization with reusable knowledge**

— · Project · Project technical write-up
Optimization Method · Memory / Search & Evolution · Across runs

- **Target categories**: Inference Systems
- **Infra target**: Inference engines, model bring-up and multimodal execution paths
- **Updated state**: Accepted engine changes, round-by-round evidence and reviewed knowledge-base findings
- **Feedback and update**: Freezes quality and performance protocols, uses round evidence to guide engine edits, and admits reviewed findings to a library for later campaigns.
- **Evidence and findings**: Provides real-model cases, a paired knowledge-on/off workflow and fresh-process final tests, explicitly marking quality failures and inconclusive results.
- **Limitations**: Knowledge promotion requires review rather than fully autonomous self-modification. The paired workflow does not itself establish general learning gains; bring-up and quality-qualified speedups are distinct.
- **Platforms in scope**: Ascend NPU, NVIDIA GPU
- **Implementation availability**: Public repository
- **Industry or community visibility**: The public project has 238 stars at the 2026-12-04 snapshot and documents traceable inference and upstream optimization cases. [Source](https://github.com/InferMatrixLab/InferRSI)

[Code](https://github.com/InferMatrixLab/InferRSI) · [Write-up](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)

**Source locations**

- [blob 57aef7b8cce9b0dbf4d800c9a7355e65848730f1 · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/README.md) — How It Works: outer and inner loops; Selected Results and validation status
- [blob 9aa77f482be81939cd95624c7989e2fb34fa29ac · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/architecture.md) — Module responsibilities and current knowledge/harness boundaries
- [blob 1edfb66cec43998d7366e040e86d3199050d131d · checked 2026-12-04](https://github.com/InferMatrixLab/InferRSI/blob/main/docs/benchmarks/benchmark-comparison.md) — Paired knowledge-on/off campaigns; evidence and corpus boundaries
- [technical write-up · checked 2026-12-04](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md) — InferRSI technical introduction and measured inference cases

Sources reviewed: 2026-12-04.

<a id="kern"></a>

### kern

**kern: Manifest-Based Inference Execution and Agent-Driven Optimization**

— · Project · Project case study
Optimization Method · Search & Evolution / Harness Evolution · Across runs

- **Target categories**: Inference Systems; also: Kernel Optimization
- **Classification scope**: Classified as inference-system optimization of forward execution and manifests under serving load. Kernels are another target; serving gains do not establish individual kernel gains.
- **Infra target**: Model forward execution, manifests and GPU kernels under serving workloads
- **Updated state**: Accepted manifests/kernels and run-evidence-driven revisions to briefs and regression gates
- **Feedback and update**: Promotes accepted manifests and kernels into subsequent serving rounds, using run evidence to revise dispatch briefs, profiling and regression gates.
- **Evidence and findings**: Publishes a three-round Qwen3.8-27B campaign on GB300 with AgentX replay, comparing initial and optimized manifests with stock vLLM and recording changes to the optimization loop.
- **Limitations**: The case covers one model, one GPU and one traffic source. The benchmark mainly prices forward execution; stock vLLM retains better tail latency. A human set the budget and stopped the run; cross-task learning is not established.
- **Platforms in scope**: NVIDIA GB300
- **Implementation availability**: Public repository
- **Industry or community visibility**: The public repository has 254 stars at the 2026-12-04 snapshot and publishes vLLM/SGLang integrations with traceable optimization cases. [Source](https://github.com/pegainfer-project/kern)
- **Date note**: The documented campaign ran on 2026-09-25–26; the project's first release month is unconfirmed.

[Code](https://github.com/pegainfer-project/kern) · [Write-up](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)

**Source locations**

- [blob e55edaf26008688188be17724b78bd2934f0db85 · checked 2026-12-04](https://github.com/pegainfer-project/kern/blob/master/README.md) — What agents have done with it; Architecture; Agents change the whole stack
- [blob 2a8cb2f02c4d74b6ed04299e039ad9ef68a10827 · checked 2026-12-04](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md) — How the loop turns §§3–5; Results; What the loop learned; Limits

Sources reviewed: 2026-12-04.

<a id="training"></a>

## Training Systems

<a id="infrarsi"></a>

### InfraRSI

**InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**

2026-11 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Memory / Search & Evolution / Model Guidance · Within task / Across hardware

- **Target categories**: Training Systems; also: Kernel Optimization
- **Classification scope**: The main target is coupled configuration, code and communication in training execution; kernels participate in joint search. Performance/memory model updates are mechanisms, not infrastructure categories.
- **Infra target**: Distributed training execution, kernels and launch configuration
- **Updated state**: Candidate configurations/code, online priors, time/memory prediction models and cross-hardware experience
- **Feedback and update**: Uses runtime, OOM and verification feedback to revise priors and time/memory models, retaining cross-hardware experience for later search.
- **Evidence and findings**: Co-optimizes configuration and code, records failed-trial cost and separates within-run prior updates from cross-environment experience.
- **Limitations**: The original experiments concern training, not serving; pin public implementation and paper evaluation separately.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2611.11558v1) · [Code](https://github.com/TokenRhythm/InfraRSI)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2611.11558v1) — Five-stage workflow; online prior revision; cross-hardware experience bank

Sources reviewed: 2026-12-04.

<a id="researchboost-agent"></a>

### ResearchBoost-Agent

**ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**

2026-10 · Project · Project technical release
Optimization Method · Search & Evolution / Evaluation Feedback · Within task

- **Target categories**: Training Systems; also: Kernel Optimization
- **Classification scope**: The overall target is execution efficiency and memory use while preserving training semantics; hot kernels are part of that optimization. Training systems are the primary category.
- **Infra target**: Training-code execution, hot kernels and memory use under preserved training semantics
- **Updated state**: Retained best training implementations, measurements, outcomes and work logs; the judge stays frozen
- **Feedback and update**: Profiles and edits hotspots from the current best implementation, retains candidates under a frozen judge, and carries outcomes, measurements and logs into subsequent optimization.
- **Evidence and findings**: Publishes real training cases, short-run numerical checks and an independent final check. Official articles explain how feedback guides further edits and document an Ascend 910C branch and measurements.
- **Limitations**: Included as task-local program evolution; static skill cards and session recovery do not establish cross-task learning. Bitwise and statistical gates provide different guarantees, and short checks do not replace long-run training validation.
- **Platforms in scope**: NVIDIA GPU, Ascend 910C NPU
- **Implementation availability**: Public repository
- **Industry or community visibility**: The public repository has 609 stars at the 2026-12-04 snapshot, with technical releases, case code and documented community use. [Source](https://github.com/DAGroup-PKU/ResearchBoost-Agent)

[Code](https://github.com/DAGroup-PKU/ResearchBoost-Agent) · [Blog](https://ydove0324.github.io/hx_resume/blog/researchboost/) · [Write-up](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)

**Source locations**

- [blob f54fd9dd39aaee9b21c845119ec60129fbd1f477 · checked 2026-12-04](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/README.md) — News: 2026-10-19 public release and 2026-11-30 Ascend branch; How it works: A run and The judge
- [checked 2026-12-04](https://ydove0324.github.io/hx_resume/blog/researchboost/) — §3 Eval and actionable feedback; §4 frozen evaluation, single-hypothesis rounds and retained progress
- [blob 3b8b2f2359caa1e98274295ef56de6e5587a6582 · checked 2026-12-04](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md) — Goal mode; Layout: WORK_LOG.md, run evidence and FINAL.json; persistent session and external final check
- [checked 2026-12-04](https://ai4ai-for-anything.github.io/blog/ascend-910c/) — Optimization cases on Ascend 910C; platform-specific measurements and toolchain/skill scope

Sources reviewed: 2026-12-04.

<a id="scheduling"></a>

## Resource Scheduling

<a id="alphaevolve"></a>

### AlphaEvolve · Infra

**AlphaEvolve: A coding agent for scientific and algorithmic discovery**

2025-06 · Paper-backed method · arXiv · arXiv v1
Optimization Method · Search & Evolution · Deployed in the AI compute stack

- **Target categories**: Resource Scheduling; also: Kernel Optimization / Training Systems
- **Classification scope**: The datacenter scheduling application determines the primary placement, with cross-references for training execution and kernels. Scope is limited to computing-infrastructure applications in §3.3, excluding mathematical discovery.
- **Infra target**: Datacenter scheduling, training kernels and compiler-generated code
- **Updated state**: Evaluated program archives and infrastructure implementations selected as later parents
- **Feedback and update**: Evaluated programs enter a population and seed later evolution; this entry is limited to the paper's infrastructure applications.
- **Evidence and findings**: Section 3.3 describes deployed scheduling and Gemini training-kernel changes: concrete AI-driven improvement of its supporting compute stack.
- **Limitations**: General mathematical discovery is outside this entry. Program evolution and deployment do not establish unbounded recursive growth of optimizer capability.
- **Platforms in scope**: Google TPU, Datacenter
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2506.13131v1) · [Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2506.13131v1) — §2.4–2.5 evaluation/evolution; §3.3 computing ecosystem

Sources reviewed: 2026-12-04.

<a id="evaluation"></a>

## Evaluation and Analysis

<a id="rsibench-infra"></a>

### RSIBench-Infra

**RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?**

2026-11 · Benchmark / integration · arXiv · arXiv v2
Evaluation / Analysis · Evaluation Feedback · Evaluation and integration

- **Target categories**: Inference Systems; also: Training Systems / Kernel Optimization
- **Classification scope**: An evaluation resource spanning training, inference and kernels. Inference is its primary index placement; other tasks are explicit, and the environment is not treated as a self-learning optimizer.
- **Infra target**: Production-scale training and inference stacks
- **Recorded state**: Task submissions, independent deployments, quality and end-to-end timing records; the environment does not claim learning
- **Feedback and update**: Evaluates agent changes across engine, kernel and instruction levels through independent deployment, quality constraints and end-to-end timing.
- **Evidence and findings**: Covers multiple model families, modalities and accelerators, directly evaluating the infrastructure-improvement component.
- **Limitations**: Task-level speedup does not establish cross-task learning; separate training, inference and task coverage.
- **Platforms in scope**: NVIDIA GPU, Ascend NPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2611.24395v2) · [Project](https://rsibench-infra.github.io/)

**Source locations**

- [arXiv v2](https://arxiv.org/abs/2611.24395v2) — Benchmark tasks; OCI submission protocol; independent evaluation

Sources reviewed: 2026-12-04.

<a id="cudanalyst"></a>

### CUDAnalyst

**Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**

2026-05 · Analysis · ICML 2026 · arXiv v1
Evaluation / Analysis · Evaluation Feedback · Evaluation and integration

- **Target categories**: Kernel Optimization
- **Infra target**: Tool-feedback-to-plan decisions in kernel-optimization agents
- **Recorded state**: Frozen kernel states, controlled feedback interventions and subsequent planning records
- **Feedback and update**: Freezes kernel states and intervenes on debugger, analyzer and profiler feedback to analyze how it changes subsequent plans.
- **Evidence and findings**: Attributes effects of planning, summaries and feedback sources, checking consistency across backbones, workloads and CPU Numba tasks.
- **Limitations**: An analysis tool for optimization loops, not a self-evolving optimizer. Decision attribution is not a causal speedup claim for an entire optimization system.
- **Platforms in scope**: NVIDIA GPU, CPU / Numba
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2605.26720v1) · [Code](https://github.com/yuxuan-z19/cudanalyst) · [Proceedings](https://proceedings.mlr.press/v306/chong26b.html)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2605.26720v1) — §3.1–3.4 feedback intervention and attribution; §4 empirical study; §5.1–5.5 generalization; §6 limitations
- [blob e42d9c70dc7ab1d7670de9a03767f514b8ac2053 · checked 2026-12-04](https://github.com/yuxuan-z19/cudanalyst/blob/master/readme.md) — CUDAnalyst paper, feedback interventions and experiment code

Sources reviewed: 2026-12-04.

<a id="inferencebench"></a>

### InferenceBench

**InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**

2026-05 · Benchmark / integration · arXiv · arXiv v1
Evaluation / Analysis · Evaluation Feedback · Evaluation and integration

- **Target categories**: Inference Systems
- **Infra target**: A deployable LLM inference server
- **Recorded state**: Candidate serving implementations, execution trajectories and quality/performance evaluation records
- **Feedback and update**: Gives agents a fixed budget to optimize prefill, decode, concurrency or a combined objective, retaining trajectories and checking quality and integrity.
- **Evidence and findings**: Compares agents with equal-budget simple search and exposes differences in exploration, deployment and systematic evaluation.
- **Limitations**: Measures open-ended optimization outcomes rather than continual learning itself; quality and integrity checks remain protocol-specific.
- **Platforms in scope**: NVIDIA H100
- **Implementation availability**: Public repository
- **Date note**: First-submission date reported on the primary arXiv page: 2026-05-20.

[Paper](https://arxiv.org/abs/2607.20468v1) · [Code](https://github.com/aisa-group/InferenceBench)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2607.20468v1) — §3.1–3.4 task, scenarios, quality/integrity gates; §4–5 results

Sources reviewed: 2026-12-04.

<a id="flashinfer-bench"></a>

### FlashInfer-Bench

**FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**

2026-01 · Benchmark / integration · arXiv · arXiv v1
Evaluation / Analysis · Evaluation Feedback · Evaluation and integration

- **Target categories**: Kernel Optimization; also: Inference Systems
- **Classification scope**: Primarily evaluates and integrates generated kernels, also covering real serving traces and engine integration. It is a loop-support resource.
- **Infra target**: Kernels and engine integration under real serving traces
- **Recorded state**: Real-workload definitions, candidate kernels, evaluation records and engine integration artifacts
- **Feedback and update**: Unifies workloads, candidate implementations and evaluation records, with substitution back into inference engines to connect generation, evaluation and deployment.
- **Evidence and findings**: Provides interfaces and real workloads for the AI-to-inference-kernel improvement loop, rather than merely a kernel library.
- **Limitations**: It is an evaluation and integration environment; continual learning depends on the attached agent and its update protocol.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2601.00227v1) · [Code](https://github.com/flashinfer-ai/flashinfer-bench)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2601.00227v1) — FlashInfer Trace; benchmarking; dynamic substitution / apply

Sources reviewed: 2026-12-04.
