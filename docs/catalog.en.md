# Awesome Infra RSI · Annotated catalog

> Generated from data/resources.json. After editing metadata, run python scripts/catalog.py build.

[Home](../README.md) · [中文](catalog.md) · [BibTeX](../references.bib)

**15 paper-backed methods · 3 projects · 3 evaluation/integration works** · Updated 2026-12-04

Performance claims are author-reported; 0 entries independently reproduced by this catalog.

Each entry identifies updated state, reuse scope, findings and limits. Primary sources include section locators and reviewed versions; this is not a full peer review, code audit or independent reproduction.

[Memory, Experience and World Models](#memory) · [Kernel Program Evolution](#evolution) · [Inference Systems](#systems) · [Training and Compute Resources](#training) · [Benchmarks and Integration](#evaluation)

<a id="memory"></a>
## Memory, Experience and World Models

<a id="kope"></a>
### KOPE

**Beyond Scaling: Self-Evolving LLM Agents for Hardware Kernel Optimization via an Experience-Driven Workflow and Experience Graph Memory**

2026-08 · Paper · arXiv · arXiv v1
Experience memory / Retrieval policy · Across tasks / Across hardware

- **Infra target**: Kernel optimization on Ascend and other accelerators
- **Feedback and update**: Records decisions, execution outcomes and branches in an experience graph, retrieving them under a fixed context budget for later steps and tasks.
- **Evidence and findings**: Provides memory and context-management ablations and separates cross-hardware coverage from performance.
- **Limitations**: Source-hardware memory can improve coverage while hurting target performance; inspect fixed-intersection timing and full-suite coverage together. An official code link was not confirmed.
- **Platforms in scope**: Ascend 910C, K3 accelerator
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2608.25570v1)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2608.25570v1) — Experience Graph Memory; Experimental Setup; Ablations; Appendix A cross-hardware transfer

Sources reviewed: 2026-12-04.

<a id="evokernel"></a>
### EvoKernel

**Towards Cold-Start Drafting and Continual Refining: A Value-Driven Memory Approach with Application to NPU Kernel Synthesis**

2026-03 · Paper · arXiv · arXiv v1
Experience memory / Retrieval policy · Across tasks / Within task

- **Infra target**: NPU kernel synthesis, primarily in Ascend C
- **Feedback and update**: Learns stage-specific memory values for drafting and refinement, updates retrieval Q-values from feedback and shares experience across operators.
- **Evidence and findings**: Includes retrieval-policy and multi-task-memory ablations, with experiments on additional backends.
- **Limitations**: Correctness and speedup over initial drafts are distinct outcomes; an unrelated same-name Triton repository is not treated as this paper's implementation.
- **Platforms in scope**: Ascend NPU, NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2603.10846v1) · [Project](https://evokernel.zhuo.li/)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2603.10846v1) — §3.2–3.5 value-driven memory and verification; §4.3–4.5 generalization and ablations

Sources reviewed: 2026-12-04.

<a id="kernelagent"></a>
### KernelAgent

**KernelAgent: Hardware-Guided GPU Kernel Optimization via Multi-Agent Orchestration**

2026-03 · Project · PyTorch technical blog
Experience memory · Within task

- **Infra target**: Triton inference kernels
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

2026-03 · Paper · arXiv · arXiv v2
Experience memory · Within task

- **Infra target**: GPU kernel optimization and repair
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

<a id="k-search"></a>
### K-Search

**K-Search: LLM Kernel Generation via Co-Evolving Intrinsic World Model**

2026-02 · Paper · arXiv · arXiv v2
World model / Search state · Within task

- **Infra target**: Complex GQA, MLA and MoE kernels
- **Feedback and update**: Co-evolves an intrinsic world model with execution feedback, separating algorithm planning from implementation and preserving non-monotonic search paths.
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

2026-02 · Paper · arXiv · arXiv v1
Experience memory · Across tasks / Across hardware

- **Infra target**: CUDA optimization across GPU generations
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

2025-12 · Paper · ISCA 2026 · arXiv v4
Experience memory / Search state · Within task / Across sessions

- **Infra target**: Training and inference kernels for recommendation models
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

2025-11 · Paper · MLSys 2026 · arXiv v2
Experience memory · Across tasks

- **Infra target**: AI accelerator kernels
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

<a id="aspl-agent"></a>
### ASPL Agent (V1)

**Adaptive Self-improvement LLM Agentic System for ML Library Development**

2025-02 · Paper · ICML 2025 · arXiv v2
Experience memory · Across tasks

- **Infra target**: Architecture-specific ML libraries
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

<a id="evolution"></a>
## Kernel Program Evolution

<a id="compoundingkernel"></a>
### CompoundingKernel

**CompoundingKernel: Self-Improving from Zero to First**

2026-11 · Paper · arXiv · arXiv v2
Program evolution / Search state · Within task

- **Infra target**: GPU kernel implementations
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

2026-11 · Paper · arXiv · arXiv v1
Program evolution / Experience memory · Across runs / Across tasks

- **Infra target**: Hardware kernels including attention and MoE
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

<a id="avo"></a>
### AVO

**AVO: Agentic Variation Operators for Autonomous Evolutionary Search**

2026-03 · Paper · NeurIPS 2026 · arXiv v2
Program evolution / Search state · Within task

- **Infra target**: High-performance attention and related kernels
- **Feedback and update**: Agents use implementation lineage and execution feedback to mutate, repair and verify kernels; long-horizon supervision redirects stalled search.
- **Evidence and findings**: Version 2 includes continuous evolution, matched-budget component ablations and preliminary cross-lineage sharing.
- **Limitations**: The domain knowledge base is fixed during the reported run; do not describe it as co-evolving knowledge or established long-term cross-task learning.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Official implementation link not confirmed

[Paper](https://arxiv.org/abs/2603.24517v2)

**Source locations**

- [arXiv v2](https://arxiv.org/html/2603.24517v2) — §3.3 Continuous Evolution; Appendices E/F/G

Sources reviewed: 2026-12-04.

<a id="systems"></a>
## Inference Systems

<a id="seis"></a>
### SEIS

**SEIS: Self-Evolving Inference Systems**

2026-10 · Paper · arXiv · arXiv v1
Program evolution / Experience memory · Across sessions

- **Infra target**: The complete mini-sglang inference engine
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
Experience memory / Program evolution · Across sessions

- **Infra target**: Serving configuration, framework source and kernels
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

2026-06 · Paper · arXiv · arXiv v2
Experience memory / Search state · Within task

- **Infra target**: System optimization across framework, configuration and kernels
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
Experience memory / Search state · Within task / Across runs

- **Infra target**: GPU kernels and whole-model inference serving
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

<a id="training"></a>
## Training and Compute Resources

<a id="infrarsi"></a>
### InfraRSI

**InfraRSI: Harnessing Recursive Self-Improvement for Training Infrastructure**

2026-11 · Paper · arXiv · arXiv v1
Experience memory / Search state · Within task / Across hardware

- **Infra target**: Distributed training execution, kernels and launch configuration
- **Feedback and update**: Uses runtime, OOM and verification feedback to revise priors and time/memory models, retaining cross-hardware experience for later search.
- **Evidence and findings**: Co-optimizes configuration and code, records failed-trial cost and separates within-run prior updates from cross-environment experience.
- **Limitations**: The original experiments concern training, not serving; pin public implementation and paper evaluation separately.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2611.11558v1) · [Code](https://github.com/TokenRhythm/InfraRSI)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2611.11558v1) — Five-stage workflow; online prior revision; cross-hardware experience bank

Sources reviewed: 2026-12-04.

<a id="alphaevolve"></a>
### AlphaEvolve · Infra

**AlphaEvolve: A coding agent for scientific and algorithmic discovery**

2025-06 · Paper · arXiv · arXiv v1
Program evolution · Deployed in the AI compute stack

- **Infra target**: Datacenter scheduling, training kernels and compiler-generated code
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
## Benchmarks and Integration

<a id="rsibench-infra"></a>
### RSIBench-Infra

**RSIBench-Infra: Can Agents Optimize Training and Inference Infrastructure at Production Scale?**

2026-11 · Benchmark · arXiv · arXiv v2
Evaluation · Evaluation and integration

- **Infra target**: Production-scale training and inference stacks
- **Feedback and update**: Evaluates agent changes across engine, kernel and instruction levels through independent deployment, quality constraints and end-to-end timing.
- **Evidence and findings**: Covers multiple model families, modalities and accelerators, directly evaluating the infrastructure-improvement component.
- **Limitations**: Task-level speedup does not establish cross-task learning; separate training, inference and task coverage.
- **Platforms in scope**: NVIDIA GPU, Ascend NPU
- **Implementation availability**: Public project page or artifacts; full implementation not confirmed

[Paper](https://arxiv.org/abs/2611.24395v2) · [Project](https://rsibench-infra.github.io/)

**Source locations**

- [arXiv v2](https://arxiv.org/abs/2611.24395v2) — Benchmark tasks; OCI submission protocol; independent evaluation

Sources reviewed: 2026-12-04.

<a id="inferencebench"></a>
### InferenceBench

**InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents**

2026-05 · Benchmark · arXiv · arXiv v1
Evaluation · Evaluation and integration

- **Infra target**: A deployable LLM inference server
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

2026-01 · Benchmark · arXiv · arXiv v1
Evaluation · Evaluation and integration

- **Infra target**: Kernels and engine integration under real serving traces
- **Feedback and update**: Unifies workloads, candidate implementations and evaluation records, with substitution back into inference engines to connect generation, evaluation and deployment.
- **Evidence and findings**: Provides interfaces and real workloads for the AI-to-inference-kernel improvement loop, rather than merely a kernel library.
- **Limitations**: It is an evaluation and integration environment; continual learning depends on the attached agent and its update protocol.
- **Platforms in scope**: NVIDIA GPU
- **Implementation availability**: Public repository

[Paper](https://arxiv.org/abs/2601.00227v1) · [Code](https://github.com/flashinfer-ai/flashinfer-bench)

**Source locations**

- [arXiv v1](https://arxiv.org/html/2601.00227v1) — FlashInfer Trace; benchmarking; dynamic substitution / apply

Sources reviewed: 2026-12-04.
