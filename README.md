<h1 align="center">Awesome Infra RSI</h1>

<p align="center"><strong>Recursive Self-Improvement for AI Infrastructure</strong></p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="docs/catalog.en.md">Catalog</a> ·
  <a href="references.bib">BibTeX</a>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2563eb?style=flat-square" alt="License: MIT"></a>
  <a href="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml"><img src="https://github.com/sinpeyw/awesome-infra-rsi/actions/workflows/validate.yml/badge.svg" alt="Catalog validation"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-8055c8?style=flat-square" alt="PRs welcome"></a>
</p>

A curated list of **papers, projects and benchmarks for self-improving AI infrastructure**. Inference first, covering kernel and compiler optimization, inference and training systems, and resource scheduling.

Methods must use execution feedback to update retained state for subsequent infrastructure optimization. [Inclusion criteria →](docs/taxonomy.md)

<p align="center">
  <a href="assets/infra-rsi-map.svg">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-compact-dark.svg">
      <source media="(max-width: 640px)" srcset="assets/infra-rsi-map-compact.svg">
      <source media="(prefers-color-scheme: dark)" srcset="assets/infra-rsi-map-dark.svg">
      <img src="assets/infra-rsi-map.svg" width="960" alt="Agent → infrastructure → feedback → retained state → next iteration.">
    </picture>
  </a>
</p>

<!-- BEGIN STATS -->
**40 paper-backed methods · 8 projects · 4 evaluation / analysis works** · Updated 2026-12-04
<!-- END STATS -->

<!-- BEGIN CONTENTS -->
## Contents

- [Papers and Projects](#resources): [Kernel Optimization](#kernels) · [Compiler Optimization](#compilers) · [Inference Systems](#inference) · [Training Systems](#training) · [Resource Scheduling](#scheduling)
- [Evaluation and Analysis](#evaluation)
- [Mechanism Index](docs/mechanisms.en.md)
- [Contributing](#contributing)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>

**Mechanism tags** (multiple per work): [`Memory`](docs/mechanisms.en.md#memory) · [`Search & Evolution`](docs/mechanisms.en.md#search) · [`Model Guidance`](docs/mechanisms.en.md#model-guidance) · [`Harness Evolution`](docs/mechanisms.en.md#harness) · [`Parameter Learning`](docs/mechanisms.en.md#parameter-learning) · [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation)

The main list groups work by its Infra target; tags link to the mechanism index. Optimizer training is explicitly marked. Notes record updated state, reuse scope and sources. [Taxonomy →](docs/taxonomy.md)
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

## Papers and Projects

Grouped by primary Infra target, newest first by paper submission, project release or blog month. Each work has one full entry; other applications are cross-referenced and scoped in its notes. Paper links pin reviewed versions.

<a id="kernels"></a>

### Kernel Optimization

Generation and optimization of individual or fused kernels and kernel libraries, including kernels used in training.

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.19230v2)] [[Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[Notes](docs/catalog.en.md#compoundingkernel)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Maintains correct kernels and lineage per problem; a controller reads this archive to choose parents and directions for externally checked descendants.

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04998v1)] [[Code](https://github.com/OpenBMB/ForgeKernel)] [[Notes](docs/catalog.en.md#forgekernel)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Memory`](docs/mechanisms.en.md#memory) — Promotes validated kernels into next-generation references while accumulating independently tested hardware mechanisms as reusable cross-run knowledge.

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.03517v1)] [[Artifacts](https://github.com/Snowflake-AI-Research/flash-cuda)] [[Notes](docs/catalog.en.md#kernelseek)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Its evolutionary variant retains implementation lineage and evaluations; a strategist uses this history to pose testable questions for subsequent parallel mutations.

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04104v1)] [[Code](https://github.com/ucb-bar/ModelBlaster)] [[Notes](docs/catalog.en.md#modelblaster)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Accumulates performance states, transformations and outcomes in long-term memory, using actor–critic textual feedback for later kernel and model optimization.

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.18083v1)] [[Code](https://github.com/areal-project/AReaL-RSI)] [[Notes](docs/catalog.en.md#areal-rsi-kernels)]<br>
  [`Harness Evolution`](docs/mechanisms.en.md#harness) [`Memory`](docs/mechanisms.en.md#memory) — Shares experience with provenance and applicability conditions, then reviews and revises researcher orientations, knowledge and skills for later campaigns.

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.27588v1)] [[Notes](docs/catalog.en.md#ascendevolve)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Memory`](docs/mechanisms.en.md#memory) — Uses version-checked hardware knowledge to interpret outcomes and accumulates candidates and experience in a two-stage evolutionary search.

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.31034v1)] [[Project](https://gitcode.com/cann/cannbot-skills)] [[Artifacts](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[Notes](docs/catalog.en.md#cannbot-cake)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Harness Evolution`](docs/mechanisms.en.md#harness) — CAKE Book records versioned run experience; a persistent agent proposes routing, skill and repair updates from CI evidence for human-reviewed reuse.

- **EAT · Kernel scope — Evolving Agent Teams**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.36848v1)] [[Code](https://github.com/caoshiyi/EAT)] [[Notes](docs/catalog.en.md#evolving-agent-teams)]<br>
  [`Harness Evolution`](docs/mechanisms.en.md#harness) [`Memory`](docs/mechanisms.en.md#memory) — A supervisor revises roles, coordination and knowledge management from outcomes, passing findings and kernel versions to later teams through persistent files.

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.38329v1)] [[Artifacts](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[Notes](docs/catalog.en.md#rngd-kernel-loop)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Builds and revises target knowledge from checked documentation, microbenchmarks and compiler errors, retaining design trees and accepted kernels across agents.

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35140v1)] [[Code](https://github.com/areal-project/AReaL-TIK)] [[Notes](docs/catalog.en.md#areal-tik)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — An optimization IR retains derivations, failed candidates and verification evidence; later branches reuse this history and promote kernels meeting numerical and latency constraints.

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.33074v2)] [[Code](https://github.com/kcxain/KernelZero)] [[Notes](docs/catalog.en.md#kernelzero)]<br>
  [`Parameter Learning`](docs/mechanisms.en.md#parameter-learning) `Optimizer Training` — Alternates updates to a task proposer and kernel coder, using correctness and performance rewards to co-evolve the curriculum and model capabilities.

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35568v1)] [[Notes](docs/catalog.en.md#sage)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Updates retrieval utility from adopted experience and execution outcomes, then consolidates useful rules into bounded resident memory.

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.25570v1)] [[Notes](docs/catalog.en.md#kope)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Records decisions, execution outcomes and branches in an experience graph, retrieving them under a fixed context budget for later steps and tasks.

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.26661v3)] [[Notes](docs/catalog.en.md#agenticcann)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Adapts algorithmic and implementation variation by stage, updating the candidate population from compilation, accuracy and performance feedback.

- **Atrex-Kernel-Agent (AKA) — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.14541v1)] [[Code](https://github.com/alibaba/atrex-kernel-agent)] [[Project](https://github.com/alibaba/atrex-bench)] [[Notes](docs/catalog.en.md#atrex-aka)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Memory`](docs/mechanisms.en.md#memory) — Records profiling, accepted kernels and iteration memory; on stagnation, selectively masks memory while retaining the baseline and evidence for restarted search.

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.16497v3)] [[Code](https://github.com/GAIR-NLP/daVinci-kernel)] [[Notes](docs/catalog.en.md#davinci-kernel)]<br>
  [`Parameter Learning`](docs/mechanisms.en.md#parameter-learning) [`Memory`](docs/mechanisms.en.md#memory) `Optimizer Training` — Summarizes verified trajectories into skills, admits them through feedback checks, and jointly trains skill-selection, generation and summarization agents.

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2607.20501v1)] [[Notes](docs/catalog.en.md#mkevolve)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Retains verified subprograms and compositions, using performance-scored beam search to evolve decomposition, fusion and kernel implementations.

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *Project · 2026-05*. [[Code](https://github.com/TongmingLAIC/AKO4X)] [[Write-up](https://tongminglaic.github.io/AKO/)] [[Project](https://github.com/TongmingLAIC/AKO4ALL)] [[Notes](docs/catalog.en.md#ako4x)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Harness Evolution`](docs/mechanisms.en.md#harness) — A master seeds successive rounds from accepted variant archives; an optional mode also gates retrospective changes to knowledge, templates and tools.

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.29734v2)] [[Notes](docs/catalog.en.md#htam)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Organizes directions, local strategies and transitions in a hierarchical memory graph, updating it from execution feedback for later action selection.

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.30359v2)] [[Notes](docs/catalog.en.md#kernel-foundry-experts)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Memory`](docs/mechanisms.en.md#memory) — Combines multi-island candidate evolution with diagnosis, collecting optimization experience for retrieval in later candidate generation.

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.21331v1)] [[Code](https://github.com/RightNow-AI/autokernel)] [[Notes](docs/catalog.en.md#autokernel)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Retains verified implementations and a results ledger through edit–measure–keep/revert cycles, allocating further effort by model-runtime contribution.

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[Paper](https://arxiv.org/abs/2603.24517v2)] [[Notes](docs/catalog.en.md#avo)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Agents use implementation lineage and execution feedback to mutate, repair and verify kernels; long-horizon supervision redirects stalled search.

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10846v1)] [[Project](https://evokernel.zhuo.li/)] [[Notes](docs/catalog.en.md#evokernel)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Learns stage-specific memory values for drafting and refinement, updates retrieval Q-values from feedback and shares experience across operators.

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.28342v2)] [[Artifacts](https://github.com/sgl-project/sglang/pull/20778)] [[Notes](docs/catalog.en.md#kernel-smith)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Samples parents and inspirations from a quality-diversity archive, feeding compilation, numerical, performance and error evidence into subsequent generations.

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *Project · Blog 2026-03*. [[Code](https://github.com/meta-pytorch/KernelAgent)] [[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[Notes](docs/catalog.en.md#kernelagent)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Shares structured reflections on hardware diagnosis, edits and failures across rounds to guide subsequent optimization.

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10085v2)] [[Code](https://github.com/0satan0/KernelMem)] [[Notes](docs/catalog.en.md#kernelclaw)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Writes task-local repair and optimization attempts back into memory so later planning avoids repeated failures and low-yield strategies.

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.12440v2)] [[Code](https://github.com/isl-org/kernelfoundry)] [[Notes](docs/catalog.en.md#kernelfoundry-isl)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Harness Evolution`](docs/mechanisms.en.md#harness) — Retains a MAP-Elites archive to guide mutations and revises prompt components from search trajectories to reduce long-context degradation.

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.19128v2)] [[Code](https://github.com/caoshiyi/K-Search)] [[Notes](docs/catalog.en.md#k-search)]<br>
  [`Model Guidance`](docs/mechanisms.en.md#model-guidance) [`Search & Evolution`](docs/mechanisms.en.md#search) — Execution feedback revises the search tree, frontier actions and priorities; model-guided planning and local code refinement continue exploration, including non-monotonic paths.

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.14293v1)] [[Code](https://github.com/NVlabs/KernelBlaster)] [[Notes](docs/catalog.en.md#kernelblaster)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Stores performance states, transformations and outcomes in a persistent CUDA knowledge base, then retrieves and updates them for future tasks.

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[Paper](https://arxiv.org/abs/2512.23236v4)] [[Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[Notes](docs/catalog.en.md#kernelevolve)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Persists search nodes and diagnostic reports to guide later context; the official report also describes writing successful strategies back into skills.

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[Paper](https://arxiv.org/abs/2511.15915v2)] [[Code](https://github.com/zhang677/AccelOpt)] [[Project](https://ppl.stanford.edu/accelopt.html)] [[Notes](docs/catalog.en.md#accelopt)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Distils reusable strategies from executed slow–fast kernel pairs into an optimization memory for later tasks.

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2510.03760v1)] [[Notes](docs/catalog.en.md#evoengineer)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Maintains a performance-scored population and uses layered traversal to select implementations for mutation, retaining branches for further search.

- **AI CUDA Engineer · Robust revision — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14279v1)] [[Blog](https://sakana.ai/ai-cuda-engineer/)] [[Project](https://github.com/SakanaAI/robust-kbench)] [[Artifacts](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[Notes](docs/catalog.en.md#ai-cuda-engineer)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Samples parents and combinations from evaluated kernel archives, feeding correctness and performance checks back into evolutionary search.

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14265v1)] [[Code](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[Notes](docs/catalog.en.md#eok)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Uses ideas distilled from library history as priors, jointly selecting and varying optimization ideas and code populations through performance evaluation.

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *ICLR 2026 (Oral) · 2025-07*. [[Paper](https://arxiv.org/abs/2507.19457v2)] [[Project](https://github.com/gepa-ai/gepa)] [[Artifacts](https://github.com/gepa-ai/gepa-artifact)] [[Notes](docs/catalog.en.md#gepa-kernels)]<br>
  [`Harness Evolution`](docs/mechanisms.en.md#harness) — Reflects on compilation, profiling and execution feedback, retaining and combining useful prompts to update instructions used by the kernel-generation agent.

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. *Project · Blog 2025-06*. [[Code](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[Blog](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[Project](https://github.com/algorithmicsuperintelligence/openevolve)] [[Notes](docs/catalog.en.md#openevolve-metal)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Maintains candidate archives and island populations from numerical and performance evaluation, sampling parents and inspirations for further Metal-code mutation.

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.02534v2)] [[Code](https://github.com/zhang677/PCL-lite)] [[Blog](https://zhang677.github.io/blog_md/aspl.html)] [[Notes](docs/catalog.en.md#aspl-agent)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) — Filters and stratifies verified solutions into demonstrations for subsequent unsolved or newly introduced operator tasks.

**Related applications in other categories:** [InfraRSI](docs/catalog.en.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.en.md#researchboost-agent) · [Hyperloom](docs/catalog.en.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.en.md#cake-compiler) · [Arbor](docs/catalog.en.md#arbor) · [AlphaEvolve · Infra](docs/catalog.en.md#alphaevolve) · [GEAK v4](docs/catalog.en.md#geak) · [kern](docs/catalog.en.md#kern)

<a id="compilers"></a>

### Compiler Optimization

Feedback-driven changes to compilers, IRs, optimization passes and graph transformations; using a compiler alone does not qualify.

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.12629v1)] [[Artifacts](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[Notes](docs/catalog.en.md#cake-compiler)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Harness Evolution`](docs/mechanisms.en.md#harness) — Evolves IR, lowering and static checks from new kernel requirements and failure reports, validating changes on a corpus before subsequent kernel-family search.

<a id="systems"></a><a id="inference"></a>

### Inference Systems

System-level improvements to inference engines and runtimes, including request scheduling, cache management, execution paths and deployment updates.

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *arXiv · 2026-12*. [[Paper](https://arxiv.org/abs/2612.05815v1)] [[Code](https://github.com/open-agent-infra/RSInfer)] [[Notes](docs/catalog.en.md#rsinfer)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Agents modify isolated engine units transactionally, promoting identified system versions after cold verification as baselines for further optimization.

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.04646v1)] [[Project](https://github.com/nehzux/SEIS)] [[Artifacts](https://github.com/smth-fun/self-evolving-inference-system)] [[Notes](docs/catalog.en.md#seis)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Memory`](docs/mechanisms.en.md#memory) — Later sessions inherit accepted engine code, progress reports and evaluation results; parallel chains can exchange discoveries.

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *Project · Blog 2026-09*. [[Code](https://github.com/AMD-AGI/Hyperloom)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[Notes](docs/catalog.en.md#hyperloom)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Sessions replay validated recipes and write back configuration, patches, measurements and failure lessons for later sessions.

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.12563v2)] [[Notes](docs/catalog.en.md#arbor)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Writes accepted and failed outcomes into an optimization tree and knowledge ledger; search policies re-rank and expand targets from accumulated evidence.

- **GEAK v4**. *Project*. [[Code](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[Notes](docs/catalog.en.md#geak)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Updates workflow memory, insights and learned cards after independent acceptance, then reuses them in later rounds or runs with on-device validation.

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *Project*. [[Code](https://github.com/InferMatrixLab/InferRSI)] [[Write-up](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[Notes](docs/catalog.en.md#inferrsi)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) — Freezes quality and performance protocols, uses round evidence to guide engine edits, and admits reviewed findings to a library for later campaigns.

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *Project*. [[Code](https://github.com/pegainfer-project/kern)] [[Write-up](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[Notes](docs/catalog.en.md#kern)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Harness Evolution`](docs/mechanisms.en.md#harness) — Promotes accepted manifests and kernels into subsequent serving rounds, using run evidence to revise dispatch briefs, profiling and regression gates.

**Related applications in other categories:** [ModelBlaster](docs/catalog.en.md#modelblaster)

<a id="training"></a>

### Training Systems

Training execution, parallel communication, memory management and joint configuration/code optimization. Training optimizer weights is classified by the optimizer's Infra target.

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.11558v1)] [[Code](https://github.com/TokenRhythm/InfraRSI)] [[Notes](docs/catalog.en.md#infrarsi)]<br>
  [`Memory`](docs/mechanisms.en.md#memory) [`Search & Evolution`](docs/mechanisms.en.md#search) [`Model Guidance`](docs/mechanisms.en.md#model-guidance) — Uses runtime, OOM and verification feedback to revise priors and time/memory models, retaining cross-hardware experience for later search.

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. *Project · 2026-10*. [[Code](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[Blog](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[Write-up](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[Notes](docs/catalog.en.md#researchboost-agent)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Profiles and edits hotspots from the current best implementation, retains candidates under a frozen judge, and carries outcomes, measurements and logs into subsequent optimization.

**Related applications in other categories:** [AlphaEvolve · Infra](docs/catalog.en.md#alphaevolve)

<a id="scheduling"></a>

### Resource Scheduling

Datacenter job scheduling, placement and compute allocation. An optimizer's own search-budget allocation is not cluster resource scheduling.

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[Paper](https://arxiv.org/abs/2506.13131v1)] [[Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[Notes](docs/catalog.en.md#alphaevolve)]<br>
  [`Search & Evolution`](docs/mechanisms.en.md#search) — Evaluated programs enter a population and seed later evolution; this entry is limited to the paper's infrastructure applications.

<a id="evaluation"></a>

## Evaluation and Analysis

Evaluation, diagnostic and integration resources that directly study or support Infra improvement loops; they do not necessarily learn or evolve themselves.

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.24395v2)] [[Project](https://rsibench-infra.github.io/)] [[Notes](docs/catalog.en.md#rsibench-infra)]<br>
  [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Evaluates agent changes across engine, kernel and instruction levels through independent deployment, quality constraints and end-to-end timing.

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. *ICML 2026 · 2026-05*. [[Paper](https://arxiv.org/abs/2605.26720v1)] [[Code](https://github.com/yuxuan-z19/cudanalyst)] [[Notes](docs/catalog.en.md#cudanalyst)]<br>
  [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Freezes kernel states and intervenes on debugger, analyzer and profiler feedback to analyze how it changes subsequent plans.

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2607.20468v1)] [[Code](https://github.com/aisa-group/InferenceBench)] [[Notes](docs/catalog.en.md#inferencebench)]<br>
  [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Gives agents a fixed budget to optimize prefill, decode, concurrency or a combined objective, retaining trajectories and checking quality and integrity.

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[Paper](https://arxiv.org/abs/2601.00227v1)] [[Code](https://github.com/flashinfer-ai/flashinfer-bench)] [[Notes](docs/catalog.en.md#flashinfer-bench)]<br>
  [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation) — Unifies workloads, candidate implementations and evaluation records, with substitution back into inference engines to connect generation, evaluation and deployment.
<!-- END CATALOG -->

<a id="contributing"></a>

## Contributing

Suggestions, corrections and well-supported additions are welcome. Submit a resource issue or follow [CONTRIBUTING.md](CONTRIBUTING.md). Projects without papers are eligible with public code, a technical blog and verifiable visibility.

Annotations and source locations: [English](docs/catalog.en.md) · [中文](docs/catalog.md). Original works: [BibTeX](references.bib).

Original curation and scripts are [MIT licensed](LICENSE). Linked works retain their own licenses.
