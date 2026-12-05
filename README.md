<h1 align="center">RSI for Infra: Awesome Papers, Projects &amp; Benchmarks</h1>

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
      <img src="assets/infra-rsi-map.svg" width="960" alt="An agent optimizes kernels, compilers, inference, training and resource scheduling. Benchmark feedback updates retained state for the next iteration.">
    </picture>
  </a>
</p>

A curated collection of papers and projects on **recursive self-improvement (RSI) for AI infrastructure**. It covers kernel and compiler optimization, inference and training systems, and resource scheduling, alongside benchmarks for evaluating these methods. These methods use execution feedback and reuse verified implementations, experience or learned strategies to guide subsequent improvements.

<!-- BEGIN UPDATED -->
Updated 2026-12-05
<!-- END UPDATED -->

<!-- BEGIN CONTENTS -->
## Contents

- [Kernel Optimization](#kernels)
- [Compiler Optimization](#compilers)
- [Inference Systems](#inference)
- [Training Systems](#training)
- [Resource Scheduling](#scheduling)
- [Benchmarks](#evaluation)

<a id="memory"></a><a id="learning"></a><a id="evolution"></a>
<!-- END CONTENTS -->

<!-- BEGIN CATALOG -->
<a id="resources"></a><a id="papers"></a><a id="projects"></a>

<a id="kernels"></a>

## Kernel Optimization

- **CompoundingKernel: Self-Improving from Zero to First**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.19230v2)] [[Artifacts](https://huggingface.co/spaces/QianQu/CompoundingKernel-Explorer)] [[Notes](docs/catalog.en.md#compoundingkernel)]<br>
  `Search & Evolution` — Maintains a per-problem archive of correct kernels, lineage and search history. A controller selects parents and exploration directions from this archive, using external correctness checks and reliable timing to retain useful descendants for continued optimization.

- **ForgeKernel: Self-Evolving Kernels Catching and Surpassing Experts and Agents**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04998v1)] [[Code](https://github.com/OpenBMB/ForgeKernel)] [[Notes](docs/catalog.en.md#forgekernel)]<br>
  `Search & Evolution` `Memory` — Evolves validated Attention and MoE kernels through architectural replanning within runs and reference promotion across runs. Independently verified hardware knowledge accumulates alongside the implementations to guide later generations.

- **KernelSeek — Ask, Don't Equip: Question-Driven Coding Agents for Deep Kernel Optimization**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.03517v1)] [[Artifacts](https://github.com/Snowflake-AI-Research/flash-cuda)] [[Notes](docs/catalog.en.md#kernelseek)]<br>
  `Search & Evolution` — Uses short, testable optimization questions to direct a coding agent at decision points. Its evolutionary variant derives new questions from implementation lineage and evaluation history, driving parallel FlashAttention mutations on Hopper and Blackwell.

- **ModelBlaster: Closing the Performance Gap through Learning-Augmented Agents Across Models, Kernels and Hardware Backends**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.04104v1)] [[Code](https://github.com/ucb-bar/ModelBlaster)] [[Notes](docs/catalog.en.md#modelblaster)]<br>
  `Memory` — Updates persistent performance knowledge through actor–critic textual feedback on states, transformations and measured outcomes. The agent reuses this experience across kernels, subgraphs and whole models, with evaluations spanning CUDA, OpenCL and RVV backends.

- **AReaL-RSI: Adaptive Scaling and Coordination of Recursive Self-Improvement**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.18083v1)] [[Code](https://github.com/areal-project/AReaL-RSI)] [[Notes](docs/catalog.en.md#areal-rsi-kernels)]<br>
  `Harness Evolution` `Memory` — Coordinates kernel researchers through a leader and conditional memory that preserves findings’ provenance and applicability. Evidence reviews revise roles, knowledge and skills between campaigns, with parallel-coordination comparisons on seven KernelBench tasks.

- **AscendEvolve — Beyond Experience: Knowledge-Guided Evolution for NPU Kernel Generation**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.27588v1)] [[Notes](docs/catalog.en.md#ascendevolve)]<br>
  `Search & Evolution` `Memory` — Grounds two-stage NPU kernel evolution in version-checked platform knowledge and accumulated execution experience. Task-specific retrieval guides strategy generation, repairs and candidate recombination, helping search explore hardware mechanisms absent from its own prior trials.

- **CANNBot-CAKE: Collaborative Agentic Kernel Evolution for Ascend NPU**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.31034v1)] [[Project](https://gitcode.com/cann/cannbot-skills)] [[Artifacts](https://github.com/hicann/cannbot/tree/master/plugins-community/collaborative-agent-kernel-evolution)] [[Notes](docs/catalog.en.md#cannbot-cake)]<br>
  `Memory` `Harness Evolution` — Combines adaptive DSL routing with separate Ascend kernel-generation and evolution modes. Versioned execution experience enters CAKE Book, and CI evidence drives proposed routing, skill and repair updates that are reviewed before reuse.

- **EAT — Evolving Agent Teams**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.36848v1)] [[Code](https://github.com/caoshiyi/EAT)] [[Notes](docs/catalog.en.md#evolving-agent-teams)]<br>
  `Harness Evolution` `Memory` — A supervisor diagnoses kernel-search plateaus and restructures agent roles, coordination and knowledge organization. A persistent learning document, evolution history and kernel artifacts ground each new team in earlier discoveries, helping it continue beyond local optima.

- **Organon : From Evolutionary Search to Recursive Self-Improving Agents for Scientific Discovery**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.33046v1)] [[Code](https://github.com/cheikh025/Organon)] [[Notes](docs/catalog.en.md#organon)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` — Revises the agent's selection, variation, diagnostics and coordination during kernel search, preserving candidate populations, lineages and execution history across runtime replacements. Four KernelBench experiments and revision traces examine this adaptation within an ongoing task.

- **RNGD Kernel Loop — A Case Study of a Multi-Agent Kernel-Optimization Loop That Learns a New AI Accelerator**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.38329v1)] [[Artifacts](https://github.com/bgchun-fs/multi-agent-kernel-gen-loop)] [[Notes](docs/catalog.en.md#rngd-kernel-loop)]<br>
  `Memory` `Search & Evolution` — Builds RNGD Rust-DSL knowledge from checked documentation, microbenchmarks and compiler errors. Design Trees retain whole-kernel alternatives and accepted changes, with repeated device comparisons guiding three Gemma decode-kernel optimizations over a 12-day run.

- **Skill∞: Recursive Self-Improvement for Agent Skill Optimization**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.35434v1)] [[Artifacts](https://github.com/taowangcheng/Skill-Infinity)] [[Notes](docs/catalog.en.md#skill-infinity)]<br>
  `Memory` `Harness Evolution` — Encodes kernel optimization as an editable skill and uses the same agent-led procedure to improve both task skills and the meta-skill. Execution traces, independent reviews and adaptive budget allocation guide revisions reused in subsequent optimization.

- **AReaL-TIK: Stateful Agentic Optimization of Unified RL Kernels through an Optimization IR**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35140v1)] [[Code](https://github.com/areal-project/AReaL-TIK)] [[Notes](docs/catalog.en.md#areal-tik)]<br>
  `Search & Evolution` — Links implementations, modifications and verification evidence in an optimization IR for coupled RL rollout/update kernels. Retained intermediates support further search, while bitwise-agreement and latency requirements govern promotion, with validation extending to end-to-end PPO/GRPO training.

- **Dream-RSI: Recursive Self-Improvement through Evolving Worlds**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.14858v2)] [[Artifacts](https://github.com/kudoej/dream-rsi)] [[Notes](docs/catalog.en.md#dream-rsi)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` — Reuses kernel discovery trees as replay environments to improve branching, concurrency and stopping policies before redeploying them online. Four KernelBench experiments compare both achieved kernel performance and the number of generations required for discovery.

- **KernelZero: Co-Evolving Proposer and Coder for Continuously Improved GPU Kernel Generation**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.33074v2)] [[Code](https://github.com/kcxain/KernelZero)] [[Notes](docs/catalog.en.md#kernelzero)]<br>
  `Parameter Learning` `Optimizer Training` — Alternately trains a Torch-module Proposer and a CUDA/Triton Coder, generating new tasks from the Coder’s current weaknesses. Correctness-aware GRPO introduces performance optimization once correctness is reliable, forming a capability-aligned, evolving curriculum.

- **SAGE — From Experience to Expertise: Adoption-Aware Memory Learning for Data-Scarce NPU Kernel Synthesis**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.35568v1)] [[Notes](docs/catalog.en.md#sage)]<br>
  `Memory` — Assigns memory credit according to whether retrieved experience is actually adopted and improves execution. Repeatedly useful rules are abstracted into bounded resident memory, reducing retrieval overhead and carrying guidance across data-scarce NPU synthesis tasks.

- **KOPE — Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.25570v1)] [[Notes](docs/catalog.en.md#kope)]<br>
  `Memory` — Retrieves decisions, execution outcomes and branching experience from a graph under a fixed context budget. This guides later kernel-optimization steps and tasks, while cross-hardware experiments expose trade-offs between broader task coverage and target-platform speed.

- **AgenticCANN: Automated Ascend C Operator Generation via Knowledge-Augmented Agentic Evolution**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.26661v3)] [[Notes](docs/catalog.en.md#agenticcann)]<br>
  `Search & Evolution` — Uses a curated six-level knowledge hierarchy to establish feasible Ascend C implementations, then adapts algorithmic and implementation mutations to each search phase. Compilation, numerical accuracy and timing feedback select candidates for continued performance refinement.

- **Atrex-Kernel-Agent (AKA) — Are LLM-Generated GPU Kernels Production-Ready? A Trace-Driven Benchmark and Optimization Agent**. *arXiv · 2026-07*. [[Paper](https://arxiv.org/abs/2607.14541v1)] [[Code](https://github.com/alibaba/atrex-kernel-agent)] [[Project](https://github.com/alibaba/atrex-bench)] [[Notes](docs/catalog.en.md#atrex-aka)]<br>
  `Search & Evolution` `Memory` — Optimizes production-trace kernels using profiling, retained implementations and iteration memory, selectively dropping memory when search stalls. Atrex-Bench weights 30 operators and 440 shapes by serving-time importance and supplies roofline ceilings to assess remaining performance gaps.

- **daVinci-kernel: Co-Evolving Skill Selection, Summarization, and Utilization via RL for GPU Kernel Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.16497v3)] [[Code](https://github.com/GAIR-NLP/daVinci-kernel)] [[Notes](docs/catalog.en.md#davinci-kernel)]<br>
  `Parameter Learning` `Memory` `Optimizer Training` — Jointly trains skill selection, CUDA/Triton generation and summarization agents sharing one backbone. Successful trajectories become reusable skills only after execution confirms repeatable speedups, coupling model improvement with a dynamically evolving optimization library.

- **Kernel Forge: An Agent Harness for LLM-based Generation and Optimization of CUDA Kernels**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2607.24762v1)] [[Code](https://github.com/TheJoshBrod/KernelForge)] [[Notes](docs/catalog.en.md#kernel-forge)]<br>
  `Search & Evolution` — Captures real operator variants from unmodified PyTorch models, retains validated implementations and lineages in MCTS, and exports guarded kernel replacements. Reporting distinguishes generated kernels, backend wrappers and fallback execution instead of treating every replacement as generated-code acceleration.

- **MKEvolve: A Modular Multi-Agent Framework for Kernel Code Generation**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2607.20501v1)] [[Notes](docs/catalog.en.md#mkevolve)]<br>
  `Search & Evolution` — Co-evolves complex PyTorch modules’ decomposition and the kernels implementing each submodule. Splitting, fusion and performance-scored beam search reuse independently verified subkernels, making composed implementations swappable and tracing correctness or performance changes to individual parts.

- **AKO4X: Campaign-based kernel optimization with optional harness co-evolution**. *Project · 2026-05*. [[Code](https://github.com/TongmingLAIC/AKO4X)] [[Write-up](https://tongminglaic.github.io/AKO/)] [[Project](https://github.com/TongmingLAIC/AKO4ALL)] [[Notes](docs/catalog.en.md#ako4x)]<br>
  `Search & Evolution` `Harness Evolution` — Runs multi-round single-kernel campaigns, inheriting accepted variants as later search starting points. An optional harness co-evolution mode reviews outcomes to update knowledge, templates and tools.

- **HTAM: Hierarchical Transition-Attended Memory for Operator Optimization**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.29734v2)] [[Notes](docs/catalog.en.md#htam)]<br>
  `Memory` — Uses a two-level experience graph to connect coarse optimization directions, detailed local strategies and transitions between kernel states. Execution feedback updates the graph, guiding coarse-to-fine action selection and concrete CUDA edits from the current optimization history.

- **Kernel Foundry: A Diagnosis-driven Evolutionary Kernel Optimizer with Multi-Experts**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.30359v2)] [[Notes](docs/catalog.en.md#kernel-foundry-experts)]<br>
  `Search & Evolution` `Memory` — Combines expert-guided retrieval and diagnosis with multi-island kernel evolution. A centralized experience library captures reusable optimization lessons for later candidates, while structured execution feedback and anti-cheating checks guide search toward genuine kernel-level improvements.

- **SkillEvolver: Skill Learning as a Meta-Skill**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.10500v1)] [[Code](https://github.com/THU-AICosmos/skillevolver)] [[Notes](docs/catalog.en.md#skillevolver)]<br>
  `Memory` `Harness Evolution` — Authors, deploys and revises kernel-optimization skills using failures from agents that actually consume them. Fresh-agent audits check overfitting and silent skill bypass, while kernel experiments measure improvements through correctness-weighted speed rather than workflow accuracy.

- **Ave: Guiding Agentic GPU Optimization Using Data-Flow Invariants**. *arXiv · 2026-04*. [[Paper](https://arxiv.org/abs/2604.18616v2)] [[Notes](docs/catalog.en.md#ave)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Uses data-flow invariants to constrain low-level kernel transformations and return concrete compile-time counterexamples. Planning, selection and lowering agents combine these diagnostics with execution timings to revise optimization plans through benchmark-local in-context learning.

- **AutoKernel: Autonomous GPU Kernel Optimization via Iterative Agent-Driven Search**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.21331v1)] [[Code](https://github.com/RightNow-AI/autokernel)] [[Notes](docs/catalog.en.md#autokernel)]<br>
  `Search & Evolution` — Profiles model hotspots and ranks optimization work by runtime contribution, then retains validated Triton/CUDA edits through measure–keep/revert cycles. Five-stage correctness checks cover shapes, numerical stability, determinism and edge cases before candidate speedups are recorded.

- **AVO: Agentic Variation Operators for Autonomous Evolutionary Search**. *NeurIPS 2026 · 2026-03*. [[Paper](https://arxiv.org/abs/2603.24517v2)] [[Notes](docs/catalog.en.md#avo)]<br>
  `Search & Evolution` — Uses implementation lineage and execution feedback to mutate, repair and verify high-performance kernels. Long-horizon supervision redirects stalled searches, while preliminary cross-lineage sharing lets promising implementations inform other branches.

- **EvoKernel — Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10846v1)] [[Project](https://evokernel.zhuo.li/)] [[Notes](docs/catalog.en.md#evokernel)]<br>
  `Memory` — Learns different memory-retrieval values for cold-start drafting and performance refinement, updating Q-values from execution feedback. Experience shared across Ascend C operator tasks helps select phase-appropriate examples and strategies for later synthesis.

- **Kernel-Smith: A Unified Recipe for Evolutionary Kernel Optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.28342v2)] [[Artifacts](https://github.com/sgl-project/sglang/pull/20778)] [[Notes](docs/catalog.en.md#kernel-smith)]<br>
  `Search & Evolution` — Combines quality-diversity kernel search with compilation, correctness and performance feedback. A separate SFT/RL recipe learns from high-gain, correctness-preserving revisions to strengthen local edits within the evolutionary loop, with NVIDIA Triton and MetaX Maca evaluations.

- **KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**. *Project · Blog 2026-03*. [[Code](https://github.com/meta-pytorch/KernelAgent)] [[Blog](https://pytorch.org/blog/kernelagent-hardware-guided-gpu-kernel-optimization-via-multi-agent-orchestration/)] [[Notes](docs/catalog.en.md#kernelagent)]<br>
  `Memory` — Coordinates Triton optimization agents through hardware profiling and structured reflections on edits, performance and failures. Reflections are shared across rounds within a task, letting subsequent agents revise optimization directions using accumulated diagnostics.

- **KernelClaw: A Multi-Agent Framework for GPU Kernel Optimization with Dual-Memory Mechanisms**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.10085v2)] [[Code](https://github.com/0satan0/KernelMem)] [[Notes](docs/catalog.en.md#kernelclaw)]<br>
  `Memory` — Combines static expert knowledge with dynamic memory of repairs, optimizations and failures. Planning agents consult the task-local trajectory across rounds to avoid repeating ineffective changes, coordinating correctness repair with GPU-kernel performance tuning.

- **KernelFoundry: Hardware-aware evolutionary GPU kernel optimization**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.12440v2)] [[Code](https://github.com/isl-org/kernelfoundry)] [[Notes](docs/catalog.en.md#kernelfoundry-isl)]<br>
  `Search & Evolution` `Harness Evolution` — Combines MAP-Elites diversity search, prompt evolution from search trajectories and template-parameter tuning. Intel SYCL and NVIDIA CUDA experiments adapt candidates to inputs and hardware while preserving diverse implementations.

- **CUDA Agent: Large-Scale Agentic RL for High-Performance CUDA Kernel Generation**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.24286v1)] [[Project](https://cuda-agent.github.io/)] [[Artifacts](https://github.com/BytedTsinghua-SIA/CUDA-Agent)] [[Notes](docs/catalog.en.md#cuda-agent)]<br>
  `Parameter Learning` `Search & Evolution` `Optimizer Training` — Learns CUDA optimization through staged agentic RL in a skill-guided environment for compilation, correctness checks and profiling. Rewards distinguish improvements over eager and torch.compile baselines, with synthesized tasks, the skill and development environment released as artifacts.

- **Dr. Kernel: Reinforcement Learning Done Right for Triton Kernel Generations**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.05885v2)] [[Code](https://github.com/hkust-nlp/KernelGYM)] [[Notes](docs/catalog.en.md#dr-kernel)]<br>
  `Parameter Learning` `Evaluation Feedback` `Optimizer Training` — Trains multi-turn Triton optimization policies in KernelGYM, using TRLOO for turn-level credit assignment and profiling-based rewards and rejection sampling to discourage low-impact optimization. Ablations separate verification reliability, training stability and the ability to improve through serial refinement.

- **K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.19128v2)] [[Code](https://github.com/caoshiyi/K-Search)] [[Notes](docs/catalog.en.md#k-search)]<br>
  `Model Guidance` `Search & Evolution` — Couples high-level algorithm planning with local kernel refinement, updating a task-local search tree and frontier priorities from execution feedback. Retaining non-monotonic paths supports structural exploration of complex GQA, MLA and MoE kernels.

- **KernelBlaster: Continual Cross-Task CUDA Optimization via Memory-Augmented In-Context Reinforcement Learning**. *arXiv · 2026-02*. [[Paper](https://arxiv.org/abs/2602.14293v1)] [[Code](https://github.com/NVlabs/KernelBlaster)] [[Notes](docs/catalog.en.md#kernelblaster)]<br>
  `Memory` — Accumulates CUDA performance states, code transformations and measured outcomes in a persistent knowledge base. Later tasks retrieve these records to update optimization strategies in context, enabling experience reuse across kernels and GPU generations.

- **KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta**. *ISCA 2026 · 2025-12*. [[Paper](https://arxiv.org/abs/2512.23236v4)] [[Blog](https://engineering.fb.com/2026/04/02/developer-tools/kernelevolve-how-metas-ranking-engineer-agent-optimizes-ai-infrastructure/)] [[Notes](docs/catalog.en.md#kernelevolve)]<br>
  `Memory` `Search & Evolution` — Optimizes recommendation-model kernels across heterogeneous accelerators using persistent search nodes and diagnostic reports. Its reported workflow writes successful strategies into reusable skills for later sessions, and evaluation includes production recommendation-model cases.

- **AccelOpt: A Self-Improving LLM Agentic System for AI Accelerator Kernel Optimization**. *MLSys 2026 · 2025-11*. [[Paper](https://arxiv.org/abs/2511.15915v2)] [[Code](https://github.com/zhang677/AccelOpt)] [[Project](https://ppl.stanford.edu/accelopt.html)] [[Notes](docs/catalog.en.md#accelopt)]<br>
  `Memory` — Compares executed slow–fast kernel pairs to distil reusable optimization strategies into persistent memory. Later tasks retrieve this experience to guide new candidates, with cumulative-memory effects evaluated on NKIBench for AWS Trainium.

- **CudaForge: An Agent Framework with Hardware Feedback for CUDA Kernel Optimization**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2511.01884v2)] [[Code](https://github.com/OptimAI-Lab/CudaForge)] [[Notes](docs/catalog.en.md#cudaforge)]<br>
  `Search & Evolution` `Evaluation Feedback` — Separates CUDA generation from diagnosis with Coder and Judge agents. Correctness checks precede Nsight Compute profiling, whose metrics become focused bottleneck feedback. Later rounds retain the previous kernel and latest guidance, selecting the fastest correct candidate.

- **EvoEngineer: Mastering Automated CUDA Kernel Code Evolution with Large Language Models**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2510.03760v1)] [[Notes](docs/catalog.en.md#evoengineer)]<br>
  `Search & Evolution` — Starts from supplied C++/CUDA implementations, maintaining a performance-scored population and selecting mutation branches through layered traversal. Experiments on 91 deep-learning operators compare correctness, speedup and token cost under controlled per-task search budgets.

- **STARK: Strategic Team of Agents for Refining Kernels**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2510.16996v1)] [[Notes](docs/catalog.en.md#stark)]<br>
  `Memory` `Search & Evolution` — Coordinates planning, coding and debugging agents around a persistent kernel-search tree. Span-grounded instructions and role-specific histories guide edits, while root throttling and failed-branch pruning use execution feedback to direct exploration beyond the latest candidate.

- **TritonRL: Training LLMs to Think and Code Triton Without Cheating**. *arXiv · 2025-10*. [[Paper](https://arxiv.org/abs/2510.17891v2)] [[Notes](docs/catalog.en.md#tritonrl)]<br>
  `Parameter Learning` `Evaluation Feedback` `Optimizer Training` — Separates rewards for kernel planning and implementation, updating Triton policies with speedup and correctness feedback respectively. Layered verification checks actual kernel invocation and computation bypasses, aligning training with valid execution and runtime efficiency beyond unit-test passing alone.

- **AI CUDA Engineer — Towards Robust Agentic CUDA Kernel Benchmarking, Verification, and Optimization**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14279v1)] [[Blog](https://sakana.ai/ai-cuda-engineer/)] [[Project](https://github.com/SakanaAI/robust-kbench)] [[Artifacts](https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive)] [[Notes](docs/catalog.en.md#ai-cuda-engineer)]<br>
  `Search & Evolution` — Translates PyTorch operators into CUDA, then evolves evaluated parent implementations through mutation and combination. Automated verification and robust-kbench test correctness across varied conditions, addressing benchmark loopholes that had produced invalid speedups in earlier evaluation.

- **EoK — Evolution of Kernels: Automated RISC-V Kernel Optimization with Large Language Models**. *arXiv · 2025-09*. [[Paper](https://arxiv.org/abs/2509.14265v1)] [[Code](https://github.com/Optima-CityU/Evolution_of_Kernels)] [[Notes](docs/catalog.en.md#eok)]<br>
  `Search & Evolution` — Extracts reusable optimization ideas from library-development history, then co-evolves ideas and RISC-V kernel populations through performance feedback. Retrieved RISC-V context guides parallel code exploration, addressing optimization on platforms with limited reference implementations.

- **CUDA-L1: Improving CUDA Optimization via Contrastive Reinforcement Learning**. *arXiv · 2025-07*. [[Paper](https://arxiv.org/abs/2507.14111v13)] [[Artifacts](https://github.com/ornith-ai/CUDA-L1)] [[Notes](docs/catalog.en.md#cuda-l1)]<br>
  `Memory` `Parameter Learning` `Optimizer Training` — Uses kernel execution scores both for policy updates and for selecting exemplars in future prompts. Comparative reasoning over successful and unsuccessful variants couples self-generated data with gradient learning, while reported evaluation follows the revised timing protocol.

- **GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning**. *ICLR 2026 (Oral) · 2025-07*. [[Paper](https://arxiv.org/abs/2507.19457v2)] [[Project](https://github.com/gepa-ai/gepa)] [[Artifacts](https://github.com/gepa-ai/gepa-artifact)] [[Notes](docs/catalog.en.md#gepa-kernels)]<br>
  `Harness Evolution` — Evolves kernel-generator prompts through reflection, selection and combination using compilation and execution feedback. Kernel experiments target AMD NPU vector utilization and NVIDIA CUDA performance.

- **Kevin: Multi-Turn RL for Generating CUDA Kernels**. *arXiv · 2025-07*. [[Paper](https://arxiv.org/abs/2507.11948v1)] [[Blog](https://cognition.com/blog/kevin-32b)] [[Artifacts](https://huggingface.co/cognition-ai/Kevin-32B)] [[Notes](docs/catalog.en.md#kevin)]<br>
  `Parameter Learning` `Search & Evolution` `Optimizer Training` — Trains reusable CUDA refinement policies from multi-turn trajectories, retaining kernels, reasoning summaries and execution feedback. Discounted future scores credit early revisions, and comparisons test whether training improves serial self-refinement beyond gains from independent parallel sampling.

- **AlphaEvolve: A coding agent for scientific and algorithmic discovery**. *arXiv · 2025-06*. [[Paper](https://arxiv.org/abs/2506.13131v1)] [[Blog](https://deepmind.google/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)] [[Notes](docs/catalog.en.md#alphaevolve)]<br>
  `Search & Evolution` — Evolves a database of evaluated programs by selecting parents and feeding execution results into further mutations. Infrastructure applications include Gemini GEMM tiling, compiler-generated attention code and Borg scheduling, with real-workload and production-deployment results.

- **OpenEvolve: Evolutionary Metal attention-kernel discovery**. *Project · Blog 2025-06*. [[Code](https://github.com/algorithmicsuperintelligence/openevolve/tree/main/examples/mlx_metal_kernel_opt)] [[Blog](https://huggingface.co/blog/codelion/openevolve-gpu-kernel-discovery)] [[Project](https://github.com/algorithmicsuperintelligence/openevolve)] [[Notes](docs/catalog.en.md#openevolve-metal)]<br>
  `Search & Evolution` — Evolves Metal attention kernels through candidate archives and island populations, using numerical and performance feedback to choose parents. After evaluation fixes, the documented 25-iteration example’s best kernel remains 3.2% slower than the MLX baseline.

- **ASPL Agent (V1) — Adaptive Self-improvement LLM Agentic System for ML Library Development**. *ICML 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.02534v2)] [[Code](https://github.com/zhang677/PCL-lite)] [[Blog](https://zhang677.github.io/blog_md/aspl.html)] [[Notes](docs/catalog.en.md#aspl-agent)]<br>
  `Memory` — Builds architecture-specific ML operator libraries by selecting, deduplicating and stratifying verified implementations into demonstrations for unsolved or new tasks, using functional correctness to screen reusable experience.

**Related applications:** [HyperInfraRSI](docs/catalog.en.md#hyperinfrarsi) · [ARSI · Infra](docs/catalog.en.md#arsi-infra) · [InfraRSI](docs/catalog.en.md#infrarsi) · [ResearchBoost-Agent](docs/catalog.en.md#researchboost-agent) · [Hyperloom](docs/catalog.en.md#hyperloom) · [CAKE · Compiler–Agent](docs/catalog.en.md#cake-compiler) · [Arbor](docs/catalog.en.md#arbor) · [GEAK v4](docs/catalog.en.md#geak) · [kern](docs/catalog.en.md#kern)

<a id="compilers"></a>

## Compiler Optimization

- **Conjugate Compilation: Self-Improving Agentic Co-Compilation for Speculative Decoding**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.25012v1)] [[Notes](docs/catalog.en.md#conjugate-compilation)]<br>
  `Search & Evolution` `Evaluation Feedback` — Searches cross-model compilation plans for shared draft–target execution, retaining plans and rewards in MCTS. Compiler diagnostics, kernel-level gates and paired full-round timings guide subsequent proposals, preventing isolated kernel improvements from determining which joint plans survive.

- **CAKE: Compiler-Agent Co-Design for Frontier Kernel Evolution**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.12629v1)] [[Artifacts](https://github.com/flashinfer-ai/flashinfer/pull/4262)] [[Notes](docs/catalog.en.md#cake-compiler)]<br>
  `Search & Evolution` `Harness Evolution` — Co-evolves GPU kernels with a typed IR, lowering support and static verification rules. New kernel ports expose missing abstractions and failures, prompting compiler changes that pass corpus regression checks before supporting subsequent kernel searches.

- **REASONING COMPILER: LLM-Guided Optimizations for Efficient Model Serving**. *NeurIPS 2025 · 2025-06*. [[Paper](https://arxiv.org/abs/2506.01374v5)] [[Code](https://github.com/Anna-Bele/REASONING_COMPILER)] [[Notes](docs/catalog.en.md#reasoning-compiler)]<br>
  `Search & Evolution` — Proposes TVM schedules from current programs and ancestor transformation histories, reusing prefixes through cost-model-guided MCTS. Selected candidates undergo hardware measurement, with results retained in tuning state and the database for subsequent search and stopping decisions.

<a id="systems"></a><a id="inference"></a>

## Inference Systems

- **RSInfer: Re-architecting LLM Serving Engines for Fast, Safe, and Accountable Self-Improvement**. *arXiv · 2026-12*. [[Paper](https://arxiv.org/abs/2612.05815v1)] [[Code](https://github.com/open-agent-infra/RSInfer)] [[Notes](docs/catalog.en.md#rsinfer)]<br>
  `Search & Evolution` `Evaluation Feedback` — Separates mutable serving logic from persistent GPU state to support transactional multi-rank updates and rollback. Cold-start checks validate candidates, and accepted engine versions seed later optimization rounds without rebuilding all runtime state.

- **ARSI: Infra Optimization**. *Project · 2026-11*. [[Code](https://github.com/ARSI-LAB/ARSI)] [[Write-up](https://github.com/ARSI-LAB/ARSI/blob/25905ecc6af69b17549a7cf0f6956fc380d621fd/README.md#experiment-results)] [[Notes](docs/catalog.en.md#arsi-infra)]<br>
  `Memory` `Search & Evolution` `Harness Evolution` — Connects vLLM parameter search and Triton-Ascend operator refinement to a common experiment loop. Runtime events update versioned memory and revise proposer prompts and resources, so later candidates use newly consolidated execution experience and optimization guidance.

- **Harness²: Recursive Agent Harnessing for an Open World**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.14224v1)] [[Code](https://github.com/google-research/harness2)] [[Notes](docs/catalog.en.md#harness2)]<br>
  `Harness Evolution` `Memory` `General RSI Reference` — Contrasts and composes execution-harness edits with Propose–Probe–Compose, then retains reusable components and lessons in a continual improvement library. Task-level and harnessing-level recursion support later task adaptation; a mechanism reference for inference-time orchestration.

- **SEIS: Self-Evolving Inference Systems**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.04646v1)] [[Project](https://github.com/nehzux/SEIS)] [[Artifacts](https://github.com/smth-fun/self-evolving-inference-system)] [[Notes](docs/catalog.en.md#seis)]<br>
  `Search & Evolution` `Memory` — Carries accepted mini-sglang engine code, progress reports and evaluations into later sessions, with parallel chains sharing discoveries. Inherited-session experiments compare against independent attempts, enforcing numerical and downstream-quality checks on whole-engine improvements.

- **SwarmRSI: Recursive Self-Improvement through Evolving Scientific Agent Swarm**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.20431v1)] [[Code](https://github.com/EvoScientist/SwarmRSI)] [[Notes](docs/catalog.en.md#swarmrsi)]<br>
  `Search & Evolution` `Memory` `Harness Evolution` `General RSI Reference` — Retains hypotheses, code and experimental feedback in a shared research graph, separates hypothesis/program mutation and recombines useful peer components through rebase/crossover. Inherited-state evaluation studies reuse on scientific tasks; a reference for multi-agent runtime coordination.

- **Hyperloom: A Multi-Agent Harness for Autonomous Inference Optimization on AMD GPUs**. *Project · Blog 2026-09*. [[Code](https://github.com/AMD-AGI/Hyperloom)] [[Blog](https://rocm.blogs.amd.com/software-tools-optimization/hyperloom-optimization/README.html)] [[Notes](docs/catalog.en.md#hyperloom)]<br>
  `Memory` `Search & Evolution` — Replays validated AMD inference-serving recipes across sessions, writing back configurations, patches, measurements and failure experience. End-to-end checks retest recipes across operating points before reuse.

- **RRSI: Regularized Recursive Self-Improvement of Agent Harnesses**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.24972v3)] [[Code](https://github.com/google-research/rrsi)] [[Notes](docs/catalog.en.md#rrsi)]<br>
  `Harness Evolution` `Memory` `General RSI Reference` — Regularizes recursive agent-harness updates with annealed edit budgets, historical counterevidence, a critic and a pruner. Held-out and out-of-distribution evaluation tests transfer while controlling execution cost; a mechanism reference for inference-time orchestration.

- **LLM4LLM: Bridging Kernel Benchmarks and Real Deployment via Closed-Loop Agentic Optimization**. *arXiv · 2026-08*. [[Paper](https://arxiv.org/abs/2608.21836v1)] [[Code](https://github.com/hzeng2000/LLM4LLM)] [[Notes](docs/catalog.en.md#llm4llm)]<br>
  `Memory` `Search & Evolution` `Evaluation Feedback` — Extracts phase-aware hotspots from real inference scripts and continues search through compact experience summaries and context restarts. Candidate kernels must be reintegrated into the model, with actual-path engagement, in-model correctness and end-to-end latency determining acceptance.

- **Arbor: How Search Policy Shapes Agent Behavior in System Optimization**. *arXiv · 2026-06*. [[Paper](https://arxiv.org/abs/2606.12563v2)] [[Notes](docs/catalog.en.md#arbor)]<br>
  `Memory` `Search & Evolution` — Organizes configuration, framework and kernel changes in an optimization tree and knowledge ledger, including failed attempts. Accumulated evidence reorders later search, with controlled comparisons holding the agent, tools and evaluator fixed to isolate search-policy effects.

- **Autopoiesis: A Self-Evolving System Paradigm for LLM Serving Under Runtime Dynamics**. *arXiv · 2026-04*. [[Paper](https://arxiv.org/abs/2604.07144v1)] [[Notes](docs/catalog.en.md#autopoiesis)]<br>
  `Search & Evolution` — Treats serving policies as evolving code, revising scheduling and rescheduling functions asynchronously from recent runtime traces. Previous policy populations warm-start each cycle, and replay-selected improvements are hot-swapped into the serving data plane as workload conditions change.

- **GEAK v4**. *Project*. [[Code](https://github.com/AMD-AGI/GEAK/tree/v4.0.0)] [[Blog](https://www.amd.com/en/developer/resources/technical-articles/2026/geak-v4.html)] [[Notes](docs/catalog.en.md#geak)]<br>
  `Memory` `Search & Evolution` — Profiles whole-model serving to prioritize bottlenecks, then invokes kernel optimization according to their impact on end-to-end throughput. Accepted runs update workflow memory, insights and experience cards that guide later rounds and subsequent runs.

- **InferRSI: Evidence-driven inference optimization with reusable knowledge**. *Project*. [[Code](https://github.com/InferMatrixLab/InferRSI)] [[Write-up](https://github.com/InferMatrixLab/infermatrix.github.io/blob/main/INFERRSI.md)] [[Notes](docs/catalog.en.md#inferrsi)]<br>
  `Memory` `Search & Evolution` — Optimizes inference engines and multimodal execution paths under frozen quality and performance protocols. Accepted changes and reviewed knowledge-base findings guide later runs, with paired knowledge-on/off campaigns and fresh-process checks testing reuse and final candidate performance.

- **kern: Manifest-Based Inference Execution and Agent-Driven Optimization**. *Project*. [[Code](https://github.com/pegainfer-project/kern)] [[Write-up](https://github.com/pegainfer-project/kern/blob/master/docs/vllm-rsi-example.md)] [[Notes](docs/catalog.en.md#kern)]<br>
  `Search & Evolution` `Harness Evolution` — Uses a manifest to control model execution and kernel dispatch, carrying accepted changes across serving rounds. Measured outcomes revise optimization briefs and regression gates, with a GB300 Qwen3.8-27B case exposing differences between forward speed and serving tail latency.

**Related applications:** [ModelBlaster](docs/catalog.en.md#modelblaster)

<a id="training"></a>

## Training Systems

- **HyperInfraRSI: Evidence-Guided Optimization of Distributed Model Training**. *arXiv · 2026-12*. [[Paper](https://arxiv.org/abs/2612.05885v1)] [[Notes](docs/catalog.en.md#hyperinfrarsi)]<br>
  `Memory` `Harness Evolution` `Evaluation Feedback` — Retains training code and configuration gains only after fixed-work complete-update timing, numerical checks and dispatch verification. Versioned procedures and executable checks carry experience forward, with frozen-suite comparisons testing whether repository revisions improve later model bring-up.

- **InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**. *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.11558v1)] [[Code](https://github.com/TokenRhythm/InfraRSI)] [[Notes](docs/catalog.en.md#infrarsi)]<br>
  `Memory` `Search & Evolution` `Model Guidance` — Jointly searches distributed-training configurations, kernels and communication choices. Runtime, OOM and verification feedback revise online priors and time/memory models, while a cross-hardware experience bank guides subsequent trials under a frozen workload contract.

- **Evo²: Evolving the Evolver through Weight-Harness Co-Evolution**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.13025v1)] [[Notes](docs/catalog.en.md#evo2)]<br>
  `Harness Evolution` `Parameter Learning` `General RSI Reference` — Evolves harnesses with a shared Proposer/Reflector policy and trains the evolver through EvoTIDE SFT/RL on edit trajectories. Updated weights drive further search, with coding/memory transfer evaluation; a reference for model–harness co-evolution.

- **ResearchBoost-Agent: Training-Code Acceleration under Frozen Evaluation**. *Project · 2026-10*. [[Code](https://github.com/DAGroup-PKU/ResearchBoost-Agent)] [[Blog](https://ydove0324.github.io/hx_resume/blog/researchboost/)] [[Write-up](https://github.com/DAGroup-PKU/ResearchBoost-Agent/blob/main/docs/goal-mode.md)] [[Notes](docs/catalog.en.md#researchboost-agent)]<br>
  `Search & Evolution` `Evaluation Feedback` — Iteratively profiles and rewrites training hotspots from the best retained implementation, using a frozen judge to select improvements. Numerical checks, final reevaluation and accumulated measurements guide further changes while preserving the specified training semantics.

<a id="scheduling"></a>

## Resource Scheduling

**Related applications:** [AlphaEvolve · Infra](docs/catalog.en.md#alphaevolve)

<a id="evaluation"></a>

## Benchmarks

- **OpenRSI-AI-Infra-Bench**. *OpenRSI Foundation · 2026-11*. [[Code](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench)] [[Write-up](https://github.com/OpenRSI-Foundation/OpenRSI-AI-Infra-Bench/blob/main/docs/how-it-works.md)] [[Project](https://openrsi.foundation/OpenRSI-AI-Infra-Bench/)] [[Notes](docs/catalog.en.md#openrsi-ai-infra-bench)]<br>
  `Evaluation Feedback` — Benchmarks SGLang-Omni throughput optimization across eight TTS/ASR tasks with fixed weights. Clean-image judges enforce quality, latency and streaming gates against a frozen baseline, while agents reuse verified runtime changes across rounds.

- **RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?** *arXiv · 2026-11*. [[Paper](https://arxiv.org/abs/2611.24395v2)] [[Project](https://rsibench-infra.github.io/)] [[Notes](docs/catalog.en.md#rsibench-infra)]<br>
  `Evaluation Feedback` — Benchmarks agent changes to training and inference stacks at engine, kernel and instruction levels. Independent deployment, quality constraints and end-to-end timing test whether edits improve production-scale workloads across model families and accelerators.

- **MetaKernelBench: Measuring GPU Kernel Knowledge Transfer Beyond Code**. *arXiv · 2026-10*. [[Paper](https://arxiv.org/abs/2610.05014v1)] [[Code](https://github.com/YIGE24/MetaKernelBench)] [[Project](https://yige24.github.io/MetaKernelBench)] [[Notes](docs/catalog.en.md#metakernelbench)]<br>
  `Evaluation Feedback` — Measures experience transfer between CuTe DSL and TIRx variants of the same problem, passing only distilled natural-language skills while withholding source implementations. Matched-budget solo comparisons reveal both gains and negative transfer from retained optimization knowledge.

- **KernelBench-M — Measuring the Checker: Mutation Analysis for GPU-Kernel Benchmark Oracles**. *arXiv · 2026-09*. [[Paper](https://arxiv.org/abs/2609.22220v1)] [[Artifacts](https://huggingface.co/datasets/Elfsong/KernelBench-M)] [[Notes](docs/catalog.en.md#kernelbench-m)]<br>
  `Evaluation Feedback` — Injects faults into verified CUDA implementations and builds a detection matrix using independent, validity-gated kill witnesses. Measures oracle blind spots and selects tests evaluated on held-out mutants; precision faults escape the original checker more often than ordinary arithmetic faults.

- **OpenRSI Index: Infra Optimization Tasks**. *OpenRSI Foundation · 2026-09*. [[Code](https://github.com/OpenRSI-Foundation/OpenRSI-Index)] [[Write-up](https://github.com/OpenRSI-Foundation/OpenRSI-Index/blob/main/RSI-Harness/README.md)] [[Notes](docs/catalog.en.md#openrsi-index-infra)]<br>
  `Evaluation Feedback` — Provides executable GEMM, fused cross-entropy and sparse-prefill tasks for agent-driven kernel optimization. RSI-Harness links candidate submissions, independent verifier feedback and round logs, enabling repeated optimization under task-specific correctness, workload and timing constraints.

- **AgentKernelArena: Generalization-Aware Benchmarking of GPU Kernel Optimization Agents**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.16819v1)] [[Code](https://github.com/AMD-AGI/AgentKernelArena)] [[Notes](docs/catalog.en.md#agentkernelarena)]<br>
  `Evaluation Feedback` — Evaluates complete kernel-agent workflows through independent performance feedback and unseen-input checks, rather than scoring isolated model calls alone. Current releases also provide external-RL rewards and fixed-configuration model tasks, with protocol versions kept distinct from the paper artifact.

- **CUDAnalyst — Towards Feedback-to-Plan Decisions for Self-Evolving LLM Agents in CUDA Kernel Generation**. *ICML 2026 · 2026-05*. [[Paper](https://arxiv.org/abs/2605.26720v1)] [[Code](https://github.com/yuxuan-z19/cudanalyst)] [[Notes](docs/catalog.en.md#cudanalyst)]<br>
  `Evaluation Feedback` — Freezes CUDA kernel states, varying debugger, analyzer and profiler feedback while observing summaries and next-step plans. These controlled interventions attribute planning decisions to specific tool signals.

- **InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2607.20468v1)] [[Code](https://github.com/aisa-group/InferenceBench)] [[Notes](docs/catalog.en.md#inferencebench)]<br>
  `Evaluation Feedback` — Gives agents fixed time budgets to optimize runnable LLM serving across prefill, decode and concurrency objectives. Quality and integrity checks accompany end-to-end evaluation, while equal-budget simple-search baselines expose differences in exploration, deployment and measurement.

- **KernelBenchX: A Comprehensive Benchmark for Evaluating LLM-Generated GPU Kernels**. *arXiv · 2026-05*. [[Paper](https://arxiv.org/abs/2605.04956v2)] [[Code](https://github.com/BonnieW05/KernelBenchX)] [[Notes](docs/catalog.en.md#kernelbenchx)]<br>
  `Evaluation Feedback` — Breaks Triton evaluation down by operator category and call, execution and performance stages, using GPU-matched timing baselines. Round-by-round GEAK analysis distinguishes repairs from speed gains and exposes cases where improved correctness accompanies worse performance.

- **SOL-ExecBench: Speed-of-Light Benchmarking for Real-World GPU Kernels Against Hardware Limits**. *arXiv · 2026-03*. [[Paper](https://arxiv.org/abs/2603.19173v1)] [[Code](https://github.com/NVIDIA/SOL-ExecBench)] [[Project](https://research.nvidia.com/benchmarks/sol-execbench)] [[Notes](docs/catalog.en.md#sol-execbench)]<br>
  `Evaluation Feedback` — Scores kernel improvements against the gap between a software baseline and analytical hardware SOL bounds. Real-model workloads, isolated execution, cache controls and reward-hacking checks give optimization agents a fixed target beyond beating a potentially weak baseline.

- **FlashInfer-Bench: Building the Virtuous Cycle for AI-driven LLM Systems**. *arXiv · 2026-01*. [[Paper](https://arxiv.org/abs/2601.00227v1)] [[Code](https://github.com/flashinfer-ai/flashinfer-bench)] [[Notes](docs/catalog.en.md#flashinfer-bench)]<br>
  `Evaluation Feedback` — Defines a trace format for workloads, implementations and evaluation results, then benchmarks generated kernels against real serving traces. Dynamic substitution places selected kernels back into inference engines, connecting generation with deployment.

- **KernelBench: Can LLMs Write Efficient GPU Kernels?** *ICML 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.10517v1)] [[Code](https://github.com/ScalingIntelligence/KernelBench)] [[Notes](docs/catalog.en.md#kernelbench)]<br>
  `Evaluation Feedback` — Provides PyTorch tasks, compile/execute checks and performance feedback for kernel optimization loops, with fast_p jointly measuring correctness and speed. The paper compares feedback-driven serial refinement with parallel sampling, while maintained releases remain distinct from original results.

- **TritonBench: Benchmarking Large Language Model Capabilities for Generating Triton Operators**. *Findings of ACL 2025 · 2025-02*. [[Paper](https://arxiv.org/abs/2502.14752v1)] [[Code](https://github.com/thunlp/TritonBench)] [[Notes](docs/catalog.en.md#tritonbench)]<br>
  `Evaluation Feedback` — Provides real Triton operators and PyTorch-aligned tasks with separate call, execution and efficiency evaluation. Released tests and timing scripts support feedback-driven kernel refinement, preventing code similarity or functional passing from standing in for measured optimization.
<!-- END CATALOG -->

<a id="contributing"></a>

## Resources and Contributing

- [Annotated Catalog](docs/catalog.en.md): evidence, experimental limits and source locations.
- [Mechanism Index](docs/mechanisms.en.md): work organized by improvement mechanism.
- [BibTeX](references.bib): references for paper-backed entries.
- [Scope and Contributing](CONTRIBUTING.md#scope): inclusion rules, classification and submissions.
