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

Papers, projects and benchmarks on **recursive self-improvement for AI infrastructure**. The focus is on kernels and inference systems, with coverage of compilers, training systems and resource scheduling.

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

<!-- BEGIN UPDATED -->
Updated 2026-12-04
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## Contents

- [Papers and Projects](#resources): [Kernel Optimization](#kernels) · [Compiler Optimization](#compilers) · [Inference Systems](#inference) · [Training Systems](#training) · [Resource Scheduling](#scheduling)
- [Mechanisms](docs/mechanisms.en.md): [`Memory`](docs/mechanisms.en.md#memory) · [`Search & Evolution`](docs/mechanisms.en.md#search) · [`Model Guidance`](docs/mechanisms.en.md#model-guidance) · [`Harness Evolution`](docs/mechanisms.en.md#harness) · [`Parameter Learning`](docs/mechanisms.en.md#parameter-learning) · [`Evaluation Feedback`](docs/mechanisms.en.md#evaluation)
- [Evaluation and Analysis](#evaluation)
- [Scope](docs/taxonomy.en.md)
- [Contributing](#contributing)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

## Papers and Projects

<a id="kernels"></a>

### Kernel Optimization

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.19230v2)] [[Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[Notes](docs/catalog.en.md#compoundingkernel)]<br>
  `Search & Evolution` — Retains correct implementations and lineage to select parents for further exploration.

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04998v1)] [[Code](https://github.com/OpenBMB/ForgeKernel)] [[Notes](docs/catalog.en.md#forgekernel)]<br>
  `Search & Evolution` `Memory` — Evolves from validated kernels while accumulating verified hardware-optimization knowledge.

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.03517v1)] [[Artifacts](https://github.com/Snowflake-AI-Research/flash-cuda)] [[Notes](docs/catalog.en.md#kernelseek)]<br>
  `Search & Evolution` — Derives testable optimization questions from implementation lineage to guide parallel kernel evolution.

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04104v1)] [[Code](https://github.com/ucb-bar/ModelBlaster)] [[Notes](docs/catalog.en.md#modelblaster)]<br>
  `Memory` — Accumulates and reuses performance knowledge for cross-backend kernel and whole-model optimization.

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.18083v1)] [[Code](https://github.com/areal-project/AReaL-RSI)] [[Notes](docs/catalog.en.md#areal-rsi-kernels)]<br>
  `Harness Evolution` `Memory` — Revises researcher roles, knowledge and skills across campaigns in GPU kernel experiments.

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.27588v1)] [[Notes](docs/catalog.en.md#ascendevolve)]<br>
  `Search & Evolution` `Memory` — Combines hardware knowledge and execution experience in two-stage NPU kernel evolution.

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.31034v1)] [[Project](https://gitcode.com/cann/cannbot-skills)] [[Artifacts](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[Notes](docs/catalog.en.md#cannbot-cake)]<br>
  `Memory` `Harness Evolution` — Records experience in CAKE Book and updates routing and skills through CI evidence and human review.

- **EAT — Evolving Agent Teams**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.36848v1)] [[Code](https://github.com/caoshiyi/EAT)] [[Notes](docs/catalog.en.md#evolving-agent-teams)]<br>
  `Harness Evolution` `Memory` — Adapts team roles from kernel-optimization outcomes and passes experience and implementations to later teams.

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.38329v1)] [[Artifacts](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[Notes](docs/catalog.en.md#rngd-kernel-loop)]<br>
  `Memory` `Search & Evolution` — Builds accelerator knowledge from compilation, microbenchmarks and checked documentation while retaining useful search branches.

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35140v1)] [[Code](https://github.com/areal-project/AReaL-TIK)] [[Notes](docs/catalog.en.md#areal-tik)]<br>
  `Search & Evolution` — Reuses implementation lineage and verification evidence to co-optimize numerically consistent rollout and update kernels.

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.33074v2)] [[Code](https://github.com/kcxain/KernelZero)] [[Notes](docs/catalog.en.md#kernelzero)]<br>
  `Parameter Learning` `Optimizer Training` — Alternates training of task proposers and kernel coders so the curriculum evolves with coding capability.

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35568v1)] [[Notes](docs/catalog.en.md#sage)]<br>
  `Memory` — Updates retrieval utility from experience adoption and execution gains within bounded skill memory.

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.25570v1)] [[Notes](docs/catalog.en.md#kope)]<br>
  `Memory` — Organizes execution experience as a graph for retrieval under a fixed context budget.

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.26661v3)] [[Notes](docs/catalog.en.md#agenticcann)]<br>
  `Search & Evolution` — Uses compilation, correctness and performance feedback to evolve Ascend C algorithms and implementations.

- **Atrex-Kernel-Agent (AKA) — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.14541v1)] [[Code](https://github.com/alibaba/atrex-kernel-agent)] [[Project](https://github.com/alibaba/atrex-bench)] [[Notes](docs/catalog.en.md#atrex-aka)]<br>
  `Search & Evolution` `Memory` — Accumulates diagnostic and acceptance memory, selectively restarting stalled search while retaining the baseline.

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.16497v3)] [[Code](https://github.com/GAIR-NLP/daVinci-kernel)] [[Notes](docs/catalog.en.md#davinci-kernel)]<br>
  `Parameter Learning` `Memory` `Optimizer Training` — Turns verified trajectories into skills while training skill-selection, generation and summarization agents.

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2607.20501v1)] [[Notes](docs/catalog.en.md#mkevolve)]<br>
  `Search & Evolution` — Reuses verified subprograms in beam search over decomposition, restructuring and fusion.

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *Project · 2026-05*. [[Code](https://github.com/TongmingLAIC/AKO4X)] [[Write-up](https://tongminglaic.github.io/AKO/)] [[Project](https://github.com/TongmingLAIC/AKO4ALL)] [[Notes](docs/catalog.en.md#ako4x)]<br>
  `Search & Evolution` `Harness Evolution` — Carries accepted candidates across rounds, with optional harness co-evolution.

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.29734v2)] [[Notes](docs/catalog.en.md#htam)]<br>
  `Memory` — Updates a hierarchical experience graph to coordinate global directions and local optimization strategies.

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.30359v2)] [[Notes](docs/catalog.en.md#kernel-foundry-experts)]<br>
  `Search & Evolution` `Memory` — Combines multi-island evolution with retrieval of diagnostic experience to improve later kernel candidates.

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.21331v1)] [[Code](https://github.com/RightNow-AI/autokernel)] [[Notes](docs/catalog.en.md#autokernel)]<br>
  `Search & Evolution` — Allocates optimization effort by model hotspots and iterates kernels through validation and rollback.

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[Paper](https://arxiv.org/abs/2603.24517v2)] [[Notes](docs/catalog.en.md#avo)]<br>
  `Search & Evolution` — Mutates and verifies kernels along implementation lineages, redirecting exploration when search stalls.

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10846v1)] [[Project](https://evokernel.zhuo.li/)] [[Notes](docs/catalog.en.md#evokernel)]<br>
  `Memory` — Learns stage-specific retrieval values for drafting and refinement, sharing experience across kernel tasks.

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.28342v2)] [[Artifacts](https://github.com/sgl-project/sglang/pull/20778)] [[Notes](docs/catalog.en.md#kernel-smith)]<br>
  `Search & Evolution` — Retains candidates in a quality-diversity archive, using compilation and performance feedback for later search.

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *Project · Blog 2026-03*. [[Code](https://github.com/meta-pytorch/KernelAgent)] [[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[Notes](docs/catalog.en.md#kernelagent)]<br>
  `Memory` — Shares hardware diagnoses and failure reflections to guide later kernel optimization.

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10085v2)] [[Code](https://github.com/0satan0/KernelMem)] [[Notes](docs/catalog.en.md#kernelclaw)]<br>
  `Memory` — Updates memory from task-local repair and optimization trajectories to reduce repeated failures.

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.12440v2)] [[Code](https://github.com/isl-org/kernelfoundry)] [[Notes](docs/catalog.en.md#kernelfoundry-isl)]<br>
  `Search & Evolution` `Harness Evolution` — Evolves a MAP-Elites candidate archive alongside the generator’s prompt components.

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.19128v2)] [[Code](https://github.com/caoshiyi/K-Search)] [[Notes](docs/catalog.en.md#k-search)]<br>
  `Model Guidance` `Search & Evolution` — Updates search priorities from execution feedback to coordinate algorithm planning and local kernel refinement.

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.14293v1)] [[Code](https://github.com/NVlabs/KernelBlaster)] [[Notes](docs/catalog.en.md#kernelblaster)]<br>
  `Memory` — Updates a persistent CUDA knowledge base to reuse optimization experience across tasks and hardware.

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[Paper](https://arxiv.org/abs/2512.23236v4)] [[Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[Notes](docs/catalog.en.md#kernelevolve)]<br>
  `Memory` `Search & Evolution` — Retains search state and diagnostics, with reported skill accumulation for heterogeneous kernel optimization.

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[Paper](https://arxiv.org/abs/2511.15915v2)] [[Code](https://github.com/zhang677/AccelOpt)] [[Project](https://ppl.stanford.edu/accelopt.html)] [[Notes](docs/catalog.en.md#accelopt)]<br>
  `Memory` — Distils strategies from slow–fast kernel pairs into memory for later tasks.

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2510.03760v1)] [[Notes](docs/catalog.en.md#evoengineer)]<br>
  `Search & Evolution` — Maintains a performance-scored population and selects branches for further mutation through layered traversal.

- **AI CUDA Engineer — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14279v1)] [[Blog](https://sakana.ai/ai-cuda-engineer/)] [[Project](https://github.com/SakanaAI/robust-kbench)] [[Artifacts](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[Notes](docs/catalog.en.md#ai-cuda-engineer)]<br>
  `Search & Evolution` — Selects and combines archived parents to search for correct, faster CUDA implementations.

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14265v1)] [[Code](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[Notes](docs/catalog.en.md#eok)]<br>
  `Search & Evolution` — Distils priors from library history to co-evolve optimization ideas and RISC-V kernel code.

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *ICLR 2026 (Oral) · 2025-07*. [[Paper](https://arxiv.org/abs/2507.19457v2)] [[Project](https://github.com/gepa-ai/gepa)] [[Artifacts](https://github.com/gepa-ai/gepa-artifact)] [[Notes](docs/catalog.en.md#gepa-kernels)]<br>
  `Harness Evolution` — Evolves kernel-generator prompts from compilation and execution feedback.

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[Paper](https://arxiv.org/abs/2506.13131v1)] [[Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[Notes](docs/catalog.en.md#alphaevolve)]<br>
  `Search & Evolution` — Evolves programs for GEMM tiling, attention-code optimization and datacenter scheduling.

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. *Project · Blog 2025-06*. [[Code](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[Blog](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[Project](https://github.com/algorithmicsuperintelligence/openevolve)] [[Notes](docs/catalog.en.md#openevolve-metal)]<br>
  `Search & Evolution` — Evolves Metal attention implementations using candidate archives and numerical/performance feedback.

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.02534v2)] [[Code](https://github.com/zhang677/PCL-lite)] [[Blog](https://zhang677.github.io/blog_md/aspl.html)] [[Notes](docs/catalog.en.md#aspl-agent)]<br>
  `Memory` — Selects verified kernel implementations as demonstrations for unsolved and newly introduced tasks.

**Related applications:** [InfraRSI](docs/catalog.en.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.en.md#researchboost-agent) · [Hyperloom](docs/catalog.en.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.en.md#cake-compiler) · [Arbor](docs/catalog.en.md#arbor) · [GEAK v4](docs/catalog.en.md#geak) · [kern](docs/catalog.en.md#kern)

<a id="compilers"></a>

### Compiler Optimization

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.12629v1)] [[Artifacts](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[Notes](docs/catalog.en.md#cake-compiler)]<br>
  `Search & Evolution` `Harness Evolution` — Evolves IR, compiler support and verification rules from kernel requirements and failure feedback.

<a id="systems"></a><a id="inference"></a>

### Inference Systems

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *arXiv · 2026-12*. [[Paper](https://arxiv.org/abs/2612.05815v1)] [[Code](https://github.com/open-agent-infra/RSInfer)] [[Notes](docs/catalog.en.md#rsinfer)]<br>
  `Search & Evolution` `Evaluation Feedback` — Supports iterative engine improvement through transactional updates, rollback and cold-start verification.

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.04646v1)] [[Project](https://github.com/nehzux/SEIS)] [[Artifacts](https://github.com/smth-fun/self-evolving-inference-system)] [[Notes](docs/catalog.en.md#seis)]<br>
  `Search & Evolution` `Memory` — Carries accepted engine code and experiment records across sessions to improve a complete serving system.

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *Project · Blog 2026-09*. [[Code](https://github.com/AMD-AGI/Hyperloom)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[Notes](docs/catalog.en.md#hyperloom)]<br>
  `Memory` `Search & Evolution` — Replays and updates serving configurations, patches and experiment recipes across sessions.

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.12563v2)] [[Notes](docs/catalog.en.md#arbor)]<br>
  `Memory` `Search & Evolution` — Records system-optimization outcomes in a search tree and knowledge ledger to guide and compare search policies.

- **GEAK v4**. *Project*. [[Code](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[Notes](docs/catalog.en.md#geak)]<br>
  `Memory` `Search & Evolution` — Optimizes serving bottlenecks against model-level measurements and reuses validated workflow experience.

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *Project*. [[Code](https://github.com/InferMatrixLab/InferRSI)] [[Write-up](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[Notes](docs/catalog.en.md#inferrsi)]<br>
  `Memory` `Search & Evolution` — Optimizes engines under a fixed quality protocol and reuses reviewed findings in later runs.

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *Project*. [[Code](https://github.com/pegainfer-project/kern)] [[Write-up](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[Notes](docs/catalog.en.md#kern)]<br>
  `Search & Evolution` `Harness Evolution` — Evolves manifests and kernels under serving workloads while revising the optimization workflow.

**Related applications:** [ModelBlaster](docs/catalog.en.md#modelblaster)

<a id="training"></a>

### Training Systems

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.11558v1)] [[Code](https://github.com/TokenRhythm/InfraRSI)] [[Notes](docs/catalog.en.md#infrarsi)]<br>
  `Memory` `Search & Evolution` `Model Guidance` — Co-optimizes training configuration and code using online performance models and cross-hardware experience.

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. *Project · 2026-10*. [[Code](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[Blog](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[Write-up](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[Notes](docs/catalog.en.md#researchboost-agent)]<br>
  `Search & Evolution` `Evaluation Feedback` — Continues profiling and optimization from the best training implementation under a frozen judge.

<a id="scheduling"></a>

### Resource Scheduling

**Related applications:** [AlphaEvolve · Infra](docs/catalog.en.md#alphaevolve)

<a id="evaluation"></a>

## Evaluation and Analysis

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.24395v2)] [[Project](https://rsibench-infra.github.io/)] [[Notes](docs/catalog.en.md#rsibench-infra)]<br>
  `Evaluation Feedback` — Evaluates agent changes to training and inference stacks through independent deployment and end-to-end checks.

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. *ICML 2026 · 2026-05*. [[Paper](https://arxiv.org/abs/2605.26720v1)] [[Code](https://github.com/yuxuan-z19/cudanalyst)] [[Notes](docs/catalog.en.md#cudanalyst)]<br>
  `Evaluation Feedback` — Controls tool-feedback inputs to analyze their effect on kernel-optimization planning.

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2607.20468v1)] [[Code](https://github.com/aisa-group/InferenceBench)] [[Notes](docs/catalog.en.md#inferencebench)]<br>
  `Evaluation Feedback` — Benchmarks agent optimization of real inference services under fixed budgets and quality constraints.

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[Paper](https://arxiv.org/abs/2601.00227v1)] [[Code](https://github.com/flashinfer-ai/flashinfer-bench)] [[Notes](docs/catalog.en.md#flashinfer-bench)]<br>
  `Evaluation Feedback` — Connects kernel generation, evaluation and engine integration through real serving traces.
<!-- END CATALOG -->

<a id="contributing"></a>

## Contributing

Additions and corrections are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
